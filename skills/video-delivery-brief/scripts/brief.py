"""Build an offline video delivery checklist from a brief, not from media."""
import argparse
import csv
import io
import json
import re
import sys
import unicodedata
from decimal import Decimal, InvalidOperation

FIELDS = ("filename", "width", "height", "min_duration", "max_duration",
          "max_size_mb", "fps", "audio", "caption_required", "video_codec")
VIDEO = (".mp4", ".mov", ".m4v", ".webm", ".mkv", ".avi", ".mpg", ".mpeg")


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"repeated JSON key: {key}")
        result[key] = value
    return result


def check_keys(obj, fields, place):
    if not isinstance(obj, dict):
        raise ValueError(f"{place}: expected an object")
    extras = obj.keys() - set(fields)
    if extras:
        raise ValueError(f"{place}: unexpected field(s): {', '.join(sorted(extras))}")


def path_key(name):
    if (not isinstance(name, str) or not name or name != name.strip()
            or name[0] in "=+-@" or re.search(r"[:\\\x00-\x1f\x7f]", name)
            or any(part in ("", ".", "..") for part in name.split("/"))):
        raise ValueError("use plain relative filenames without traversal or formulas")
    return unicodedata.normalize("NFC", name).lower()


def cell(field, value):
    if value is None:
        return ""
    if field in ("audio", "caption_required"):
        if type(value) is not bool:
            raise ValueError(f"{field} must be true, false or null")
        return str(value).lower()
    if field == "video_codec":
        if not isinstance(value, str) or not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9 ._-]{0,39}", value):
            raise ValueError("invalid video_codec")
        return value
    if type(value) not in (int, Decimal, float):
        raise ValueError(f"{field} must be numeric")
    n = Decimal(str(value))
    if not n.is_finite() or n < 0 or (n == 0 and field != "min_duration"):
        raise ValueError(f"invalid {field}")
    if field in ("width", "height") and (n != n.to_integral_value() or n > 2**53 - 1):
        raise ValueError(f"{field} must be a positive pixel count")
    if n.adjusted() > 15 or n.as_tuple().exponent < -12:
        raise ValueError(f"{field} outside supported precision")
    return str(int(n)) if n == n.to_integral_value() else format(n, "f")


def render(brief):
    check_keys(brief, ("defaults", "deliverables", "inventory"), "brief")
    defaults = brief.get("defaults", {})
    check_keys(defaults, FIELDS[1:], "defaults")
    for field, value in defaults.items():
        cell(field, value)
    items = brief.get("deliverables")
    if not isinstance(items, list) or not 1 <= len(items) <= 250:
        raise ValueError("expected 1 to 250 deliverables")
    output = io.StringIO(newline="")
    writer = csv.writer(output)
    writer.writerow(FIELDS)
    expected = {}
    captions = {}
    stems = set()
    for i, item in enumerate(items, 1):
        check_keys(item, FIELDS, f"deliverable {i}")
        name = item.get("filename")
        key = path_key(name)
        if not key.endswith(VIDEO):
            raise ValueError(f"deliverable {i}: expected a video, not a sidecar")
        if key in expected:
            raise ValueError(f"deliverable {i}: duplicate output path")
        expected[key] = name
        spec = {**defaults, **item}
        values = [cell(k, spec.get(k)) for k in FIELDS[1:]]
        lo, hi = spec.get("min_duration"), spec.get("max_duration")
        if lo is not None and hi is not None and lo > hi:
            raise ValueError(f"deliverable {i}: reversed duration bounds")
        stem = key.rsplit(".", 1)[0]
        if stem in captions or (spec.get("caption_required") and stem in stems):
            raise ValueError(f"deliverable {i}: ambiguous caption stem")
        stems.add(stem)
        if spec.get("caption_required"):
            captions[stem] = name
        writer.writerow([name, *values])
    if len(expected) + len(captions) > 250:
        raise ValueError("over 250 files including required captions; split the batch")
    content = output.getvalue()
    if len(content.encode("utf-8")) > 1_000_000:
        raise ValueError("CSV exceeds 1 MB; split the batch")
    result = {"csv": content, "expected_videos": len(expected), "inventory_check": None}
    if "inventory" in brief:
        names = brief["inventory"]
        if not isinstance(names, list) or len(names) > 250:
            raise ValueError("inventory must be an array of at most 250 paths")
        found = {path_key(name): name for name in names}
        if len(found) != len(names):
            raise ValueError("duplicate inventory path")
        result["inventory_check"] = {
            "missing_videos": [n for k, n in expected.items() if k not in found],
            "unexpected_videos": [n for k, n in found.items() if k.endswith(VIDEO) and k not in expected],
            "missing_caption_for": [name for stem, name in captions.items()
                                    if stem + ".srt" not in found and stem + ".vtt" not in found],
        }
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="return CSV plus optional filename comparison as JSON")
    args = parser.parse_args()
    try:
        data = json.load(sys.stdin.buffer, object_pairs_hook=unique_object, parse_float=Decimal)
        result = render(data)
        if args.json:
            print(json.dumps(result, allow_nan=False))
        else:
            sys.stdout.buffer.write(result["csv"].encode("utf-8"))
    except (ValueError, InvalidOperation, RecursionError) as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())

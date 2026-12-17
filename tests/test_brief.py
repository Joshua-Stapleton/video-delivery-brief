import csv
import io
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1] / "skills" / "video-delivery-brief"


def run(data):
    source = data if isinstance(data, str) else json.dumps(data)
    return subprocess.run([sys.executable, "-B", str(ROOT / "scripts/brief.py"), "--json"],
                          input=source, text=True, capture_output=True, timeout=5)


class BriefTests(unittest.TestCase):
    def check(self, data):
        result = run(data)
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def reject(self, data):
        result = run(data)
        self.assertEqual(result.returncode, 2, result.stdout)
        self.assertEqual(result.stdout, "")
        self.assertTrue(json.loads(result.stderr)["error"])

    def test_equal_counts_can_hide_different_cuts(self):
        result = self.check((ROOT / "examples/brief.json").read_text())
        self.assertEqual(result["expected_videos"], 3)
        self.assertEqual(result["inventory_check"], {
            "missing_videos": ["square.mp4"], "unexpected_videos": ["draft.mp4"],
            "missing_caption_for": ["cutdown.mp4"]})
        rows = list(csv.DictReader(io.StringIO(result["csv"])))
        self.assertEqual([r["height"] for r in rows], ["1920", "1920", "1080"])
        self.assertEqual([r["audio"] for r in rows], ["true", "true", ""])

    def test_csv_quoting_and_unspecified_inventory(self):
        name = 'master, "EN".mov'
        result = self.check({"deliverables": [{"filename": name, "audio": False, "fps": 23.976}]})
        self.assertIsNone(result["inventory_check"])
        row, = csv.DictReader(io.StringIO(result["csv"]))
        self.assertEqual((row["filename"], row["audio"], row["fps"]), (name, "false", "23.976"))

    def test_sidecars_respect_the_folder(self):
        result = self.check({"defaults": {"caption_required": True},
                             "deliverables": [{"filename": "a/x.mp4"}, {"filename": "b/x.mp4"}],
                             "inventory": ["a/X.mp4", "A/x.VTT", "b/x.mp4"]})
        self.assertEqual(result["inventory_check"]["missing_caption_for"], ["b/x.mp4"])
        self.assertFalse(result["inventory_check"]["missing_videos"])

    def test_rejects_ambiguous_or_injected_names(self):
        for name in ("../x.mp4", "/x.mp4", "=1.mov", "x\n.mp4", "x.srt", "C:\\x.mp4"):
            with self.subTest(name=name):
                self.reject({"deliverables": [{"filename": name}]})
        self.reject({"deliverables": [{"filename": "x.mp4"}, {"filename": "X.mp4"}]})
        self.reject({"deliverables": [{"filename": "x.mp4", "caption_required": True},
                                      {"filename": "x.mov"}]})

    def test_rejects_lossy_inputs_before_output(self):
        for spec in ({"duration": 3}, {"width": 0}, {"fps": "30"}, {"audio": "maybe"},
                     {"min_duration": 5, "max_duration": 2}, {"height": True}, {"fps": float("nan")}):
            with self.subTest(spec=spec):
                self.reject({"deliverables": [{"filename": "clip.mp4", **spec}]})
        self.reject('{"deliverables":[{"filename":"a.mp4","filename":"b.mp4"}]}')
        self.reject({"defaults": {"caption_required": True},
                     "deliverables": [{"filename": f"{i}.mp4"} for i in range(126)]})

    def test_twenty_four_exports(self):
        cuts = [f"spot-{i:02}.mp4" for i in range(1, 25)]
        result = self.check({"deliverables": [{"filename": name} for name in cuts],
                             "inventory": cuts[:-1]})
        self.assertEqual(result["inventory_check"]["missing_videos"], ["spot-24.mp4"])

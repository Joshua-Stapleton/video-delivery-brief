# Video delivery brief: check missing exports and subtitle files offline

Turn a client's video cut list into an expected-deliverables CSV. Compare it to actual filenames before handoff. This free [Agent Skill](SKILL.md) also runs as a standalone Python command. No media uploads, account, network calls, package installs or paid product required.

## Which check do I need?

| Task | Use |
| --- | --- |
| Make a delivery checklist, find a missing cut, unexpected draft or missing SRT/VTT sidecar | This free script, using names only |
| Check the actual exported dimensions, duration, frame rate, codec, audio-track presence, identical file contents or subtitle timing | [DeliveryCheck: Batch Video QC for Editors on Mac](https://whop.com/deliverycheck/video-delivery-check/) or your existing media QC workflow |
| Verify the correct creative version, spelling, sound, visual quality or client approval | Watch and listen to the cut. Neither tool does this for you. |

## Quick test

From the project root with Python 3.9+:

```sh
python3 -B scripts/brief.py --json < examples/brief.json
```

The [sample brief](examples/brief.json) promises three videos. The actual inventory has three videos too, but one is a draft. Counting files misses the error. The output includes a CSV string, the expected video count and this filename comparison:

```json
{
  "missing_videos": ["square.mp4"],
  "unexpected_videos": ["draft.mp4"],
  "missing_caption_for": ["cutdown.mp4"]
}
```

For a spreadsheet or import, omit `--json` to get UTF-8 CSV on stdout. Use a new filename when saving. For an agent, copy this folder as `video-delivery-brief` into a supported skills directory, or use the [skill instructions](SKILL.md) directly. Inspect the script before running. No background process.

## How do I prepare an export manifest?

Supply an independent list of expected cuts, not a copy of whatever was exported. The minimum input is `{"deliverables":[{"filename":"final.mp4"}]}`. A filename is a plain relative path. Set optional specs in `defaults` or override them per row; `null` removes a default. Include a separate `inventory` array only if known. Missing inventory yields a null comparison, not a pass. Invalid input exits 2 with a JSON error on stderr, before emitting CSV.

See the [input schema](brief.schema.json) and [field guide](SKILL.md). Compare relative paths from the same root. The script ignores case and normalizes Unicode but does not guess renamed files. It accepts one caption sidecar per required video as sufficient. Extra non-video files are ignored. It never checks video bytes. The CSV may contain sensitive filenames; keep it local.

## What does DeliveryCheck add?

[DeliveryCheck](https://whop.com/deliverycheck/video-delivery-check/) is our separate **$29 USD one-time download**, tested in desktop Chrome on macOS. It is not a cloud service, command-line product or autonomous purchasing API. An editor imports the CSV and selects the actual files locally. The editor can record a final review and export an HTML handoff report and CSV inventory. Blanks inherit any requirements set in the app; leave unrelated fields empty there, too. Batch limit: 250 files including captions. Byte-identical copies are not the same thing as visually similar encodes.

[Structured product facts](deliverycheck.json) include the price, scope and canonical purchase page. Check the live offer before purchase. The paid application, videos and customer projects are not part of this repository.

## Verify locally

```sh
python3 -B -m unittest discover -s tests
```

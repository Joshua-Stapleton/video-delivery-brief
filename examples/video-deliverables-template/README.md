# Video deliverables template: 24 exports and their subtitles

[Download the free CSV](https://raw.githubusercontent.com/Joshua-Stapleton/video-delivery-brief/main/examples/video-deliverables-template/expected-deliverables.csv) · [Preview the checklist](expected-deliverables.csv) · [See the actual report (PDF)](sample-report.pdf)

Four cuts, three shapes and two language versions make 24 videos. Each needs its own subtitle file. If the folder contains 48 files, can you send it?

**[Try the files before reading the answer](https://github.com/Joshua-Stapleton/video-delivery-brief/releases/tag/video-qc-fixture-1).** Download `video-delivery-qa-test.zip` under Assets (19 MB). Check only the files inside `exports/` against the CSV. The ZIP also includes five replacement files and instructions to build the clean comparison folder.

For an agent that only needs filenames, use [the JSON inventory](example.json) or [ready-to-run MCP arguments](request.json). Neither requires the ZIP. The files are synthetic and the videos are silent by design.

## Use the template on a real job

1. Start from the approved cut list, not the export folder. Change the names and technical requirements in the CSV. You can use and adapt the template for your own work, including client projects.
2. Use one row per **video**. For example, `wide-en-A-v3.mp4` calls for 1920 x 1080, 25 fps, H.264. In this example `caption_required=true` means a matching `wide-en-A-v3.srt` or `.vtt`. The language label is part of the filename, not a language check.
3. Remove any requirements that do not apply. Here the duration and audio columns are blank. If importing into DeliveryCheck, blank cells inherit active defaults; clear those too. Save as UTF-8, comma separated.
4. Compare the expected list with the export folder. On Mac, select the files in Finder, copy, then paste into a **local plain-text** document. Check you have one name per line. For subfolders, keep the relative paths, not just the basenames. Keep real lists local.

This is a fictional campaign, not a platform specification. No footage, login or purchase is needed to use the checklist.

## What slipped through?

| File | What we found | What to do |
| --- | --- | --- |
| wide-en-B | v2 video and subtitles instead of v3 | Request the v3 pair. Renaming v2 won't fix it. |
| wide-en-C | Identical video bytes to wide-en-A | Check whether both copies were intentional. |
| wide-en-D | 1080 x 1920 instead of 1920 x 1080 | Export the landscape version. |
| wide-fr-A | Last subtitle ends at 2 seconds on a 1-second test clip | Check the last cue against the picture. |

**Correction note:** Please replace the English wide B pair with v3, confirm whether A and C should be identical, re-export D in landscape, and fix the final French wide A cue. Then recheck the full folder.

## Reproduce the name check for free

From the repository root, with Python 3.9 or newer:

```sh
python3 -B skills/video-delivery-brief/scripts/brief.py --json < examples/video-deliverables-template/example.json
```

[Example input](example.json) includes the independent expected list and inventory. The script flags the missing B v3 video and its required sidecar, plus the extra v2 video. It does not list extra subtitles. For an agent using [Video Handoff Review](../handoff/mcp.md), the [synthetic tool arguments](request.json) include the prior names explicitly. The live service identified both old files as extras. Neither name check inspects video contents.

## Check the actual exports

You can check dimensions in your editor, compare file hashes locally and review subtitles against playback. Reused subtitles can be legitimate duplicates. Check sound, picture, dialogue, spelling and the approved creative version yourself.

For this test we imported the exact CSV into [DeliveryCheck for Mac](https://whop.com/deliverycheck/video-delivery-check/?utm_source=github&utm_medium=referral&utm_campaign=video_qc_dec26&utm_content=matrix24), our optional $29 one-time download. It runs offline in desktop Chrome on macOS. See the [exported report](sample-report.pdf), printed from the app's HTML output. Pages 1-3 show the findings. Human review is unfinished. The separate corrected 48-file test had no automatic flags. These are test patterns, not a customer result or proof of delivery.

[Tell us about a missed check](https://github.com/Joshua-Stapleton/video-delivery-brief/issues/new?template=handoff.md). Use invented names and no client information: the issue is public.

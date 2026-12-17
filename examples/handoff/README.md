# Can I send this video batch to the client?

**Hold the delivery.** One cut is missing. A second one has the right filename but the wrong format, no audio track and overlapping captions. Two files have different names but identical bytes.

This is a synthetic test, not a customer story. The [brief and inventory](sample-brief.json) call for four vertical cuts at 1080 x 1920, 30 fps with audio. Three cuts need captions.

## What you can establish from names alone

| Promised | Video | Captions |
| --- | --- | --- |
| teaser.mp4 | Present | teaser.srt |
| alt.mp4 | Present | alt.srt |
| teaser-copy.mp4 | Present | Not required |
| closing.mp4 | **Missing** | **Missing** |

From the repository root, run the free checker with Python 3.9+:

```sh
python3 -B skills/video-delivery-brief/scripts/brief.py --json < examples/handoff/sample-brief.json
```

Compare the [actual JSON result and CSV](name-check.json). If missing names are the only problem you need to solve, stop here.

## What changed after looking at the files?

We imported the same CSV into the separate DeliveryCheck download and selected its bundled test clips in desktop Chrome on macOS, offline. The [media findings](media-check-summary.json) are a human-readable summary in JSON, not an API response. The app exported an HTML handoff report.

| File | What the name check missed | Editor's next step |
| --- | --- | --- |
| alt.mp4 | 1280 x 720, 24 fps, no audio track | Re-export vertical at 30 fps with the approved audio. |
| alt.srt | Overlapping cues, a cue past the end of the video and a reversed time range | Correct cue timing and watch the result. |
| teaser.mp4 and teaser-copy.mp4 | Byte-identical | Confirm whether the second file should be a different cut. Do not delete either automatically. |

**Correction note:** Please supply closing.mp4 and its caption file, resend the vertical alt cut with audio and corrected captions, and confirm whether the two teaser exports should match. We still need to watch and listen before approval.

## Choose the right check

**What if every filename matches?** [Try the same two names with four different contents](same-names.md). Use the sample CSV as a checklist even if you never install anything.

You can do the media checks with your existing tools. [DeliveryCheck for Mac](https://whop.com/deliverycheck/video-delivery-check/) is our optional $29 one-time download for batch checks and a handoff report. It is a human-operated browser app, not an agent API. No automatic fixes, visual similarity checks or quality guarantees. Do not upload footage or use an agent to pay for the example.

**Did the picture edit change?** See the [worked subtitle timeline example](recut.md). The existing tools do not retime captions.

## Did we miss a delivery failure?

[Describe a synthetic example](https://github.com/Joshua-Stapleton/video-delivery-brief/issues/new?template=handoff.md). Which file passed your last check, what should have stopped it, and how did you find out? No client data or media.

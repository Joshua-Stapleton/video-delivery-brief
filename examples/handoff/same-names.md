# The right filenames, the wrong video

The brief calls for one vertical video at 1080 x 1920, 30 fps, with audio and matching subtitles. The delivery contains `spot-v3.mp4` and `spot-v3.srt`. Both names match. Are the files ready to send?

[Example CSV](spot-v3.csv) | [Actual requirements format](../../skills/video-delivery-brief/brief.schema.json)

## Four deliveries, identical names

We ran the standalone filename checker on this inventory. We then tested four combinations of synthetic video and subtitle files offline with the same brief in the October 1 DeliveryCheck 1.0 download, in desktop Chrome on macOS.

| Video contents | Subtitle contents | Filename mismatches | Media error flags |
| --- | --- | ---: | ---: |
| As specified | Intact | 0 | 0 |
| Landscape, silent, 24 fps | Intact | 0 | 4 |
| As specified | Timing defects | 0 | 5 |
| Landscape, silent, 24 fps | Timing defects | 0 | 9 |

The video flags were width, height, frame rate and missing audio. For captions, cue overlap, reversed timing and cues beyond the video can each raise flags. Several flags can refer to the same cue. These are counts from a synthetic test, not nine distinct edits, an accuracy estimate or a comparison of AI models. No flags does not mean the work is approved.

## Reuse the brief

1. Keep the expected filenames and specifications separate from the inventory. Replace the fictional path in the CSV with the agreed path locally. Use only requirements the editor confirmed. Blank cells are not verified values.
2. For one file, compare the dimensions, frame rate and audio in your editor. Open the subtitles, watch the transitions, listen and check the final cue. No purchase is needed.
3. For a batch, the separate [DeliveryCheck desktop download](https://whop.com/deliverycheck/video-delivery-check/?utm_source=github&utm_medium=referral&utm_campaign=video_qc_dec26&utm_content=same_names) from this publisher accepts the same CSV. Import it, select the files locally and export a handoff report. Blank fields inherit any active defaults. It is a $29 one-time purchase for desktop Chrome on Mac, not a cloud service or automatic approval.

To reproduce the table with the bundled demo, use copies of the `teaser` and `alt` MP4 and SRT files. In each run name the selected pair `spot-v3.mp4` and `spot-v3.srt`. The landscape clip and the timing defects both come from `alt`. Keep the originals intact.

[What passed a name check but failed later?](https://github.com/Joshua-Stapleton/video-delivery-brief/issues/new?template=handoff.md) Describe a fictional example, the batch size, how often this happens and the time spent fixing it. This is public: no real names, media or identifying information.

# Video delivery checks in ChatGPT

[Open Video Handoff Review](https://chatgpt.com/plugins/plugin_asdk_app_6b24eaad93288191a12bf378c8cf8e28) and select **Connect**. Choose the plugin in ChatGPT and try one of these examples. No account with the publisher or separate purchase is needed.

The plugin sends redacted inputs to a remote service. Use fictional aliases, measurements and timings. Never send media, client paths, private briefs or subtitle text. [Privacy](https://video-handoff-review.joshua-stapleton-ai.workers.dev/privacy) · [Recorded tool walkthrough](https://video-handoff-review.joshua-stapleton-ai.workers.dev/walkthrough)

## Missing subtitles or an unverified duration?

```text
Check this delivery. Need a.mov (8000 ms), a.en.srt and a.fr.srt. Got a.mov and a.en.srt. Duration unmeasured. What's missing?
```

Expect one video, **one missing file** (`a.fr.srt`) and **one unverified requirement** (8000 ms). The English filename matches. There is no evidence about the spoken language or actual duration.

Check for a `check_video_delivery` call, not just an answer. If the result skips duration or treats subtitle files as separate videos, try the [exact tool arguments](starter-calls.json) for this case. Each required subtitle belongs to its video; each file actually received gets its own row. A missing measurement is not a pass.

## Right count, wrong version

> Use Video Handoff Review. Expected spot-v3.mp4 with spot-v3.srt and intro.mov. Got spot-v2.mp4, spot-v2.srt and intro.mov. Both v2 files are earlier versions. What needs replacing?

Three expected, three received, but only intro.mov matches. Both v3 files are missing. The v2 pair is extra, not a substitute.

## Right filename, wrong export

```text
Check final.mp4: expected 1920x1080 at 25 fps with audio. Got final.mp4 at 1280x720, 25 fps, no audio. What failed?
```

The frame rate matches. Width, height and audio presence fail. The tool compares measurements you provide; it cannot measure a file itself. If you haven't checked the file, leave the measurement unknown. [Compare four same-name exports](same-names.md) for manual and local file inspection options.

## Subtitle timing after a recut

```text
Retime subtitles in ms at 1x: kept 0-2000 at 0, 4000-8000 at 2000. End 6000. Cues 5000-6000, 1500-2500 and 2100-3000.
```

Look for `remap_subtitle_cues`. The three output decisions should be:

| Original cue (ms) | Draft result | Why |
| --- | --- | --- |
| 5000-6000 | 3000-4000 | Retained material moved two seconds earlier |
| 1500-2500 | Hold | Crosses the cut |
| 2100-3000 | Hold | Entirely inside the deleted section |

The result is a timing proposal, not an edited caption file. Watch the joins and check dialogue sync. [See the two-track recut example](recut.md).

## Did the check help?

If a result surprised you, [report a handoff issue](https://github.com/Joshua-Stapleton/video-delivery-brief/issues/new?template=handoff.md) or [describe a timing problem](https://github.com/Joshua-Stapleton/video-delivery-brief/issues/new?template=recut.md). These are public. Use made-up details only. Say what you expected, what happened and whether you needed another tool to finish.

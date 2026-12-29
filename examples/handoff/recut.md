# Do the subtitles still fit the new cut?

An SRT can have valid timestamps and still belong to an older version of a film. A subtitle ending before the video ends is not evidence of sync. Neither the filename checker nor the current DeliveryCheck download retimes subtitles.

[Try a two-second deletion in ChatGPT](chatgpt.md#subtitle-timing-after-a-recut) using only numeric intervals. The separate Video Handoff Review plugin returns draft times and flags cues needing review. It does not rewrite your SRT.

## A worked example with two language tracks

A film loses three seconds between 00:10 and 00:13. The rest plays at the same speed. The original twelve-second mark is gone. The original fourteen-second mark now occurs at eleven seconds.

| Track | Original time | Proposed time | Reason |
| --- | --- | --- | --- |
| A | 00:08 to 00:10 | 00:08 to 00:10 | Ends exactly at the join |
| A | 00:11 to 00:12 | Hold | All dialogue in that interval was cut |
| A | 00:14 to 00:17 | 00:11 to 00:14 | Same material after the join |
| B | 00:09 to 00:11 | Hold | Crosses the first cut |
| B | 00:13 to 00:16 | 00:10 to 00:13 | Starts at the retained boundary |

The third line of one language does not necessarily correspond to the third line of another. Review by source interval within each track, not by row number. Do not apply a global offset across a mid-film edit.

## Check the actual files

These are fictional inputs and partial drafts from a research prototype, not a download or feature for sale. The edit list assumes one flattened master at 25 fps. Source timecode starts at 10:00:00:00 and the record timeline at 01:00:00:00. Each SRT starts from its own zero.

1. Compare the [two cuts in the CMX 3600 EDL](recut/recut.edl) to [track A](recut/track-a.srt) and [track B](recut/track-b.srt).
2. Check the [review CSV](recut/review.csv) for all five original rows. A removed line and a line crossing a cut require different decisions. Neither silently goes into the draft.
3. Compare [draft A](recut/track-01.partial.srt) and [draft B](recut/track-02.partial.srt) to the originals. The [manifest](recut/manifest.json) records the time map, counts and SHA-256 hashes.

Would you have this EDL after a revision, or only two movie files? [Tell us what you could export and what the last revision cost in time](https://github.com/Joshua-Stapleton/video-delivery-brief/issues/new?template=recut.md). No actual files or identifying details, please.

## Before sending a revised cut

- Confirm each approved track was made against the same previous master. Confirm the old and new timelines use the same clock. Do not reuse this example for speed changes, alternate takes, dissolves or ambiguous edit lists.
- Get a list of retained intervals and their new positions from the editor. Keep originals. Flag partial lines, removed dialogue, and new material. A new shot may need captions even when no existing line overlaps it.
- Watch each join and check sync, line breaks, reading speed, language and translation in context. A mechanical timing check cannot approve dialogue.

[What broke on your last recut?](https://github.com/Joshua-Stapleton/video-delivery-brief/issues/new?template=recut.md) This is a workflow study, not an order or an offer to process your files. Use only fictional details.

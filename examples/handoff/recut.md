# Do the subtitles still fit the new cut?

An SRT can have valid timestamps and still belong to an older version of a film. A subtitle ending before the video ends is not evidence of sync. Neither the filename checker nor the current DeliveryCheck download retimes subtitles.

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

## Before sending a revised cut

- Confirm each approved track was made against the same previous master. Confirm the old and new timelines use the same clock. Do not reuse this example for speed changes, alternate takes, dissolves or ambiguous edit lists.
- Get a list of retained intervals and their new positions from the editor. Keep originals. Flag partial lines, removed dialogue, and new material. A new shot may need captions even when no existing line overlaps it.
- Watch each join and check sync, line breaks, reading speed, language and translation in context. A mechanical timing check cannot approve dialogue.

[What broke on your last recut?](https://github.com/Joshua-Stapleton/video-delivery-brief/issues/new?template=recut.md) This is a workflow study, not an order or an offer to process your files. Use only fictional details.

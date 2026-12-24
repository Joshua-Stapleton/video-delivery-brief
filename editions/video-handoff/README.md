# Video Handoff Review

**Four files promised, four delivered. Is it safe to send?** Check the names against the brief and get a correction note for the editor. Use fictional aliases, not media or client details.

## Run a first check

With [Video Handoff Review](https://claude.ai/plugins/id/1368eb43-c841-4fbe-a3aa-2e4d49fec192%40anthropic-plugin-directory) enabled, paste this in Claude:

```text
Use Video Handoff Review. Expected: ad.mp4, ad.srt. Received: ad.mp4.
```

The video name matches, but the subtitle file is missing. Only two lists are needed. To invoke the skill directly in Claude Code:

```text
/video-handoff-review:review-video-handoff Expected: ad.mp4, ad.srt. Received: ad.mp4.
```

## Check a revision

For a revision, you can also identify the previous version:

```text
Use Video Handoff Review. Check these filenames and draft a correction note.
Agreed: spot-v03.mp4 + spot-v03.srt; square.mp4 + square.srt
Previous: spot-v02.mp4 + spot-v02.srt
Received: spot-v02.mp4, spot-v02.srt, square.mp4, square.srt
```

**Expected result:** Hold the delivery. The square pair matches by name, but both v03 files are missing and both v02 files are extra. Ask for the current spot and its captions.

For your own review, replace the three lists above. Start with what was promised, not a copy of the export folder. Omit the previous list if you don't know it. The check needs no separate purchase.

## What if all the names match?

Open the export in your editor. Check the orientation, frame rate and audio track, then watch the captions through the final cue. [See four deliveries with identical filenames](https://github.com/Joshua-Stapleton/video-delivery-brief/blob/main/examples/handoff/same-names.md) and reuse the sample CSV to check a batch. The example separates manual checks from optional file inspection.

## Scope and data

Use up to 20 agreed videos per check. Use aliases in place of personal names or confidential titles; supply no media or personal data. Your text is processed in your Claude conversation under your Claude settings. This text-only plugin uses no scripts, hooks, external tools, separate storage, tracking or outside services. It does not contact the editor. It cannot inspect footage, determine which file is newest without a version map, verify caption language, or certify the delivery.

## Troubleshooting

For a direct Claude Code install from this repository: `/plugin install video-handoff-review --marketplace Joshua-Stapleton/video-delivery-brief`. If you already installed the directory version, you do not need a second copy.

If a cut is marked missing, compare the folder, spelling, capitalization and version marker on both sides. If a caption cannot be paired, supply its exact expected path including any language suffix. For a longer list split the review by delivery folder. No separate account, executable or setup is required for the review.

[Privacy policy](https://github.com/Joshua-Stapleton/video-delivery-brief/blob/main/editions/video-handoff/PRIVACY.md) | [Private security reports](https://github.com/Joshua-Stapleton/video-delivery-brief/security/advisories/new)

## Feedback

Use the [issue tracker](https://github.com/Joshua-Stapleton/video-delivery-brief/issues) with a fictional example. Do not include client files, briefs, names or personal details.

# Video Handoff Review

**Four files promised, four delivered. Is it safe to send?** Check the names against the brief and get a correction note for the editor. Use fictional aliases, not media or client details.

## Run a first check

With Video Handoff Review enabled, paste this in Claude:

> Use Video Handoff Review. Expected: ad.mp4, ad.srt. Received: ad.mp4.

The video name matches, but the subtitle file is missing. Only two lists are needed.

## Run the same check in Claude Code

If you already have Video Handoff Review enabled, skip installation. Otherwise, in Claude Code 2.1.275 or later:

/plugin install video-handoff-review --marketplace Joshua-Stapleton/video-delivery-brief

In a new session, run the skill directly:

/video-handoff-review:review-video-handoff Expected: ad.mp4, ad.srt. Received: ad.mp4.

The missing file is ad.srt. For another delivery, replace both lists with fictional aliases. No upload, terminal access or Python setup is needed by this skill.

## Check folders

> Use Video Handoff Review. Expected: square/ad.mp4. Received: wide/ad.mp4.

The filename matches but the folder does not. Check which export was delivered.

## Check a revision

For a revision, you can also identify the previous version:

> Use Video Handoff Review. Draft a correction note.
>
> Agreed: spot-v03.mp4 + spot-v03.srt; square.mp4 + square.srt
>
> Previous: spot-v02.mp4 + spot-v02.srt
>
> Received: spot-v02.mp4, spot-v02.srt, square.mp4, square.srt

**Expected result:** Hold the delivery. The square pair matches by name, but both v03 files are missing and both v02 files are extra. Ask for the current spot and its captions.

For your own review, replace the three lists above. Start with what was promised, not a copy of the export folder. Omit the previous list if you don't know it. The check needs no separate purchase.

## What if all the names match?

Open the export in your editor. Check the orientation, frame rate and audio track, then watch the captions through the final cue. A landscape export can have the right filename for a vertical cut.

## Scope and data

Use up to 20 agreed videos per check. Use aliases in place of personal names or confidential titles; supply no media or personal data. Your text is processed in your Claude conversation under your Claude settings. This text-only plugin uses no scripts, hooks, external tools, separate storage, tracking or outside services. It does not contact the editor. It cannot inspect footage, determine which file is newest without a version map, verify caption language, or certify the delivery.

## Troubleshooting

If Claude answers without using the skill, check that Video Handoff Review is enabled and select review-video-handoff from the skills menu. Start with the two lists above.

If a cut is marked missing, compare the folder, spelling, capitalization and version marker on both sides. If a caption cannot be paired, supply its exact expected path including any language suffix. For a longer list split the review by delivery folder. No separate account, executable or setup is required for the review.

## Privacy and feedback

See the privacy policy included with this plugin. For support, use Issues on the publisher's video-delivery-brief GitHub repository with a fictional example. For security concerns, use its private vulnerability reporting option. Do not include client files, briefs, names or personal details.

# Video Handoff Review

Spot a stale version when the file count looks right. Paste a short agreed delivery list and the actual filenames as text. Add caption requirements and a prior revision list if known. The plugin returns a review table and a correction note you can give to the editor.

For Claude Code: `/plugin install video-handoff-review --marketplace Joshua-Stapleton/video-delivery-brief`.

## Try an example

> We agreed on spot-v03.mp4 and square.mp4, both with English .srt files. The previous spot was spot-v02.mp4. The folder contains spot-v02.mp4, spot-v02.srt, square.mp4 and square.srt. Can I hand this over?

The counts match. The request for spot-v03 is still open: neither that video nor its sidecar is present. The old spot and its caption are unexpected. The square pair matches by name only. Ask for the new pair and confirm the contents before sending.

## Scope and data

Use up to 20 agreed videos per check. Use aliases in place of personal names or confidential titles; supply no media or personal data. Your text is processed in your Claude conversation under your Claude settings. This text-only plugin uses no scripts, hooks, external tools, separate storage, tracking or outside services. It does not contact the editor. It cannot inspect footage, determine which file is newest without a version map, verify caption language, or certify the delivery.

## Feedback

Use the [issue tracker](https://github.com/Joshua-Stapleton/video-delivery-brief/issues) with a fictional example. Do not include client files, briefs, names or personal details.

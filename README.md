# Video delivery brief: check missing exports and subtitle files offline

Turn a client's video cut list into an expected-deliverables CSV. Compare it to actual filenames before handoff. This free [Agent Skill](skills/video-delivery-brief/SKILL.md) also runs as a standalone Python command. The checker needs no media, account, network calls, packages or paid product.

**[Free video deliverables template](examples/video-deliverables-template/)** · [CSV for 24 exports](examples/video-deliverables-template/expected-deliverables.csv) · [Sample report (PDF)](examples/video-deliverables-template/sample-report.pdf)

Four cuts, three shapes, two languages. All 48 files were present by count, but one video and its captions were the old version. [See what the names missed](examples/video-deliverables-template/#what-slipped-through) or [start with four exports](examples/handoff/README.md). Both tests use synthetic files.

## Check video delivery or subtitle timing in ChatGPT

[Connect Video Handoff Review in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6b24eaad93288191a12bf378c8cf8e28) to compare two export lists or remap subtitle times after a recut. This is a separate, remote tool. Use fictional filenames and timing numbers only, not client data, footage or dialogue.

> Use Video Handoff Review. I need a.mov, a.en.srt and a.fr.srt. I have a.mov and a.en.srt. The target is 8000 ms, but I haven't measured the export. What's missing and what's unverified?

The French subtitle file is missing. Duration is unverified, not a match. [Try a wrong-size export or a subtitle recut](examples/handoff/chatgpt.md) with expected answers. For a fully offline check, use the Python example below.

## Connect a remote MCP client

[Set up Video Handoff Review in Claude Code or Codex](examples/handoff/mcp.md) to check export names and measurements or remap subtitles. Includes a first call and removal instructions. This remote server is separate from the offline skill below.

## Use with an agent

For an offline copy, use the author's [versioned ZIP](https://github.com/Joshua-Stapleton/video-delivery-brief/releases/tag/v1.0.1) and check its SHA-256 on the release page. Inspect the [Python script](skills/video-delivery-brief/scripts/brief.py) and [skill instructions](skills/video-delivery-brief/SKILL.md) before running. The original does not request ratings or telemetry. Third-party repackaging can change instructions or omit files.

Pick one installation method. **Codex CLI**, using the plugin catalog in this repository:

```sh
codex plugin marketplace add Joshua-Stapleton/video-delivery-brief --ref v1.0.1
codex plugin add video-delivery-brief@deliverycheck-tools
```

**Claude Code**, using the same GitHub repository:

```text
/plugin install video-delivery-brief --marketplace Joshua-Stapleton/video-delivery-brief
```

**Gemini CLI**: the [Gemini extension](https://github.com/Joshua-Stapleton/video-delivery-brief/releases/tag/v1.0.2) bundles the same free skill. No MCP servers, hooks, settings or new credentials. Check the files before granting trust. The agent host can process your prompts; use fictional filenames or run the standalone script if the brief is private.

```sh
gemini extensions install https://github.com/Joshua-Stapleton/video-delivery-brief --ref v1.0.2
gemini skills list
```

**Other clients**: with the optional [Skills CLI](https://skills.sh/docs/cli), list the available skill or add it to the current project:

```sh
npx skills add Joshua-Stapleton/video-delivery-brief --list
npx skills add Joshua-Stapleton/video-delivery-brief --skill video-delivery-brief
```

Or copy the [video-delivery-brief folder](skills/video-delivery-brief) into your client's skills directory. The CLI requires network access to install. Running the checker does not.

Example prompt: "We promised launch.mp4, cutdown.mp4 and square.mp4. Launch and cutdown need subtitles. I have launch.mp4, launch.srt, cutdown.mp4 and draft.mp4. Make a CSV and tell me what's missing. Don't open the videos."

**Prefer a short review in chat?** [Video Handoff Review in the Claude Directory](https://claude.ai/plugins/id/1368eb43-c841-4fbe-a3aa-2e4d49fec192%40anthropic-plugin-directory) compares up to 20 agreed names with a pasted inventory and drafts a correction note. Use redacted names. This [text-only edition](editions/video-handoff) does not run the Python checker or handle media.

With the plugin enabled in Claude Code, try `/video-handoff-review:review-video-handoff Expected: ad.mp4, ad.srt. Received: ad.mp4.` The missing file is ad.srt. In chat, [use the two-list examples](editions/video-handoff/README.md). If the names match, [compare four deliveries with identical filenames](examples/handoff/same-names.md) before approving the files.

## Which check do I need?

| Task | Use |
| --- | --- |
| Make a delivery checklist, find a missing cut, unexpected draft or missing SRT/VTT sidecar | This free script, using names only |
| Compare supplied measurements or remap subtitle cues after a cut | [Video Handoff Review for ChatGPT](examples/handoff/chatgpt.md), using redacted inputs only |
| Check the actual exported dimensions, duration, frame rate, codec, audio-track presence, identical file contents or subtitle timing | [DeliveryCheck: Batch Video QC for Editors on Mac](https://whop.com/deliverycheck/video-delivery-check/) or your existing media QC workflow |
| Verify the correct creative version, spelling, sound, visual quality or client approval | Watch and listen to the cut. None of these checks replaces playback. |

## Quick test

From the project root with Python 3.9+:

```sh
python3 -B skills/video-delivery-brief/scripts/brief.py --json < skills/video-delivery-brief/examples/brief.json
```

The [sample brief](skills/video-delivery-brief/examples/brief.json) promises three videos. The actual inventory has three videos too, but one is a draft. Counting files misses the error. The output includes a CSV string, the expected video count and this filename comparison:

```json
{
  "missing_videos": ["square.mp4"],
  "unexpected_videos": ["draft.mp4"],
  "missing_caption_for": ["cutdown.mp4"]
}
```

For a spreadsheet or import, omit `--json` to get UTF-8 CSV on stdout. Use a new filename when saving.

## How do I prepare an export manifest?

Supply an independent list of expected cuts, not a copy of whatever was exported. The minimum input is `{"deliverables":[{"filename":"final.mp4"}]}`. A filename is a plain relative path. Set optional specs in `defaults` or override them per row; `null` removes a default. Include a separate `inventory` array only if known. Missing inventory yields a null comparison, not a pass. Invalid input exits 2 with a JSON error on stderr, before emitting CSV.

See the [input schema](skills/video-delivery-brief/brief.schema.json) and [field guide](skills/video-delivery-brief/SKILL.md). Compare relative paths from the same root. The script ignores case and normalizes Unicode but does not guess renamed files. It accepts one caption sidecar per required video as sufficient. Extra non-video files are ignored. It never checks video bytes. The CSV may contain sensitive filenames; keep it local.

## What does DeliveryCheck add?

[DeliveryCheck](https://whop.com/deliverycheck/video-delivery-check/) is our separate **$29 USD one-time download**, tested in desktop Chrome on macOS. It is not a cloud service, command-line product or autonomous purchasing API. An editor imports the CSV and selects the actual files locally. The editor can record a final review and export an HTML handoff report and CSV inventory. Blanks inherit any requirements set in the app; leave unrelated fields empty there, too. Batch limit: 250 files including captions. Byte-identical copies are not the same thing as visually similar encodes.

[Structured product facts](deliverycheck.json) include the price, scope and canonical purchase page. Check the live offer before purchase. The paid application, videos and customer projects are not part of this repository.

Source terms: the [free skill](skills/video-delivery-brief/LICENSE.txt) is available for local use, including work projects. This is not a license to redistribute the commercial application.

## Related workflow

[Check subtitles after a late edit](examples/handoff/recut.md): compare a two-cut EDL, two SRT tracks, partial drafts and a CSV of every revision decision. These are sample files, not a retiming feature.

## Verify locally

```sh
python3 -B -m unittest discover -s tests
```

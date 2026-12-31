# Video delivery and subtitle timing with MCP

[Open Video Handoff Review in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6b24eaad93288191a12bf378c8cf8e28) or configure one of the clients below. There is no separate service account, API key or fee. Your agent provider may charge for its own service.

**Remote, read-only.** Use fictional aliases, measurements and cue times only. Never send footage, dialogue, private names, links, credentials or client paths. [Privacy](https://video-handoff-review.joshua-stapleton-ai.workers.dev/privacy) · [Terms](https://video-handoff-review.joshua-stapleton-ai.workers.dev/terms) · [Registry record](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.Joshua-Stapleton%2Fvideo-handoff-review/versions/latest)

## Connect once

Choose **one**. These commands change your client's MCP configuration. Review the destination first. If you just want the [offline Python checker](../../README.md#quick-test), skip this step.

**Claude Code**, local to your current project:

```sh
claude mcp add --transport http --scope local video-handoff https://video-handoff-review.joshua-stapleton-ai.workers.dev/mcp
claude mcp list
```

Look for `Connected`. Remove it with `claude mcp remove --scope local video-handoff`. This is separate from the text-only Claude directory plugin.

**Codex CLI**, in your user configuration:

```sh
codex mcp add video-handoff --url https://video-handoff-review.joshua-stapleton-ai.workers.dev/mcp
codex mcp list
```

An enabled server can show `Unsupported` in the **Auth** column because it has no login. In a new session, check that both tools appear before relying on the connection. Remove with `codex mcp remove video-handoff`.

**Other clients:** add a remote Streamable HTTP server at `https://video-handoff-review.joshua-stapleton-ai.workers.dev/mcp`. The server expects MCP POST requests, not a browser GET. Browser-only clients may not support this connection.

## First check

> Use check_video_delivery. I promised ad.mp4 and ad.srt. I received ad.mp4 only. What's missing?

Look for an actual tool call, not just the right answer. Video matched by name, required caption missing, one row with an exception. For a direct client, use these arguments:

```json
{"promised":[{"file":"ad.mp4","captions":["ad.srt"]}],"inventory":[{"file":"ad.mp4"}]}
```

- **check_video_delivery** compares up to 40 promised video names with an inventory and optionally compares measurements you supply. It does not open files. [Larger synthetic input](../video-deliverables-template/request.json): 24 promised pairs, one stale pair, two extras.
- **remap_subtitle_cues** proposes new cue times for original-speed cuts. It holds cues crossing edits for review. It does not write files. [Try the recut example](chatgpt.md#subtitle-timing-after-a-recut).

[Three ready-to-run calls](starter-calls.json) pair with the [missing subtitle, export spec and recut examples](chatgpt.md). Pass one object at a time to your MCP client's `callTool` method. Use `file`, not `name` or `filename`, in both lists. If there are no known earlier versions, omit `prior` or send `"prior": []` (server 1.1.1 or later). Only list earlier names you can confirm. Omit `captions` for a video that requires none.

If no call appears, check the client has enabled the server, start a new session and name the tool explicitly. Use aliases like `cut-A.mp4` instead of filenames with spaces. A client or workspace policy can restrict remote tools. Do not bypass it.

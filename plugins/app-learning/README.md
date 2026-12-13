# App Learning

Learning platforms: leaning on GitHub and Google instead of running servers, shared canvases, Google Meet add-ons, Zoom apps, live class sessions, and letting a person's own Claude read their data through a connector.

Part of the `universal-app-skills` marketplace. From a terminal:

```
claude plugin install app-learning@universal-app-skills
```

Each skill below can be called as `/app-learning:<skill>`, and Claude also reaches for it on its own when the work fits.

## Skills

- `github-and-google-learning-infrastructure`: Use when a learning platform (or any free community app) leans on GitHub and Google for identity, storage, notifications, and scheduling instead of running its own: GitHub sign-in through a GitHub App, an...
- `shared-canvas-editing`: Use when many people edit one canvas, board, or document of elements at the same time (an Excalidraw whiteboard, sticky notes, votes, a shared diagram) on a broadcast channel plus a saved copy.
- `google-meet-addon`: Use when building, testing, or debugging a Google Meet add-on (Meet Add-ons SDK: side panel + main stage, activities, frame-to-frame messages) or any web app meant to run inside Meet.
- `zoom-apps`: Use when building, testing, or shipping a Zoom App (the Zoom Apps SDK: an embedded web page in a meeting's right panel, Collaborate, Guest Mode) or any web app meant to run inside a Zoom meeting, including the Zoom...
- `in-room-presenting`: Use when building, testing, or running a presentation, class, or workshop in a physical room where the audience uses their own phones (a projector page, phones joined by QR and a short code, a leader device), or when...
- `live-learning-sessions`: Use when building or running live class sessions on a shared backend (cohorts, workshops, a classroom in a video call): a run of show everyone follows, questions answered live, guests who join by link, breakout...
- `claude-connector-mcp`: Use when an app should let a person's own Claude (claude.ai, Claude Duet, Cowork, Claude Code, Claude mobile) read their data in the app through a remote MCP server, and when preparing that server for Anthropic's...

## Where these came from

Every skill here is copied as written from `.claude/skills/` in [UniversalAppTemplate](https://github.com/bhwilkoff/UniversalAppTemplate).

A few of them point at scripts in that template's `tools/` folder, so those steps only run in a project built from the template: `google-meet-addon`, `zoom-apps`. The rest of each skill, the reasoning and the patterns, works anywhere.

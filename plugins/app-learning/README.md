# App Learning

Learning platforms: leaning on GitHub and Google instead of running servers, shared canvases, Google Meet add-ons, Zoom apps, live class sessions, and letting a person's own Claude read their data through a connector.

Part of the `universal-app-skills` marketplace. From a terminal:

```
claude plugin install app-learning@universal-app-skills
```

Each skill below can be called as `/app-learning:<skill>`, and Claude also reaches for it on its own when the work fits.

## Skills

- `github-and-google-learning-infrastructure`: Use when a free or learning app leans on GitHub and Google for sign-in, storage, notices or scheduling.
- `shared-canvas-editing`: Use when many people edit one canvas, whiteboard or board at once.
- `google-meet-addon`: Use when building or debugging a Google Meet add-on or a web app that runs inside Meet.
- `zoom-apps`: Use when building, testing or shipping a Zoom App or any web app that runs inside a Zoom meeting.
- `in-room-presenting`: Use when building or running a presentation or workshop where the room joins on phones, or any touch audience page.
- `live-learning-sessions`: Use when building or running live class sessions on a shared backend, or writing their content.
- `claude-connector-mcp`: Use when a person's own Claude should read their app data through a remote MCP server, or for directory review.

## Where these came from

Every skill here is copied as written from `.claude/skills/` in [UniversalAppTemplate](https://github.com/bhwilkoff/UniversalAppTemplate).

A few of them point at scripts in that template's `tools/` folder, so those steps only run in a project built from the template: `google-meet-addon`, `zoom-apps`. The rest of each skill, the reasoning and the patterns, works anywhere.

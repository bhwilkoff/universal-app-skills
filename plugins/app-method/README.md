# App Method

The method behind every feature: the four human-shaped questions, the order of a change, decision logs, design docs that bind, the four states of every list, density, native controls first, a look drawn from the app's own why, and an AI review that never grades.

Part of the `universal-app-skills` marketplace. From a terminal:

```
claude plugin install app-method@universal-app-skills
```

Each skill below can be called as `/app-method:<skill>`, and Claude also reaches for it on its own when the work fits.

## Skills

- `learning-orientation-design`: Use before implementing any new feature or starting a new app, to test that it is human-shaped.
- `feature-shipping-discipline`: Use when shipping any feature change, end to end, from reading docs to commit and push.
- `architectural-decision-log`: Use when a project keeps a DECISIONS.md or ADR log and a choice needs recording with its why.
- `binding-design-doc-discipline`: Use when a binding design doc (DESIGN.md, a style guide) governs UI, before proposing any new view, sheet, picker or nav level.
- `universal-feature-states`: Use when designing any list, grid, search, sheet or feature whose content loads.
- `mobile-first-density-design`: Use when designing or reviewing any UI for density and hierarchy.
- `native-platform-first`: Use before building any custom UI component, animation, gesture, modal, dropdown or interaction.
- `learner-experience-design`: Use when designing what a signed-in or enrolled person sees: home, dashboard, account page, header or role view.
- `make-it-look-like-itself`: Use when an app still wears the template's look and needs its own colors, type and icon.
- `human-shaped-review`: Use when the builder asks for human-shaped feedback on their app.
- `two-agent-handoff`: Use when two AI agents with different access work on one project and hand off without silent overwrites.
- `3d-feature-debug-loop`: Use when a visual or 3D feature keeps drawing the same bug report after several fix attempts.
- `third-party-revocation-resilience`: Use when an app depends on a third party's data, images or API, before it is load-bearing or when access is revoked.
- `third-party-ip-monetization`: Use before building or charging for an app on IP or content you don't own.
- `app-fleet-stewardship`: Use when one owner keeps several template-made apps current and worked on from one place.

## Where these came from

Every skill here is copied as written from `.claude/skills/` in [UniversalAppTemplate](https://github.com/bhwilkoff/UniversalAppTemplate).

A few of them point at scripts in that template's `tools/` folder, so those steps only run in a project built from the template: `feature-shipping-discipline`, `mobile-first-density-design`, `make-it-look-like-itself`, `app-fleet-stewardship`. The rest of each skill, the reasoning and the patterns, works anywhere.

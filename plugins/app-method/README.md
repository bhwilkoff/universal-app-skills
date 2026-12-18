# App Method

The method behind every feature: the four human-shaped questions, the order of a change, decision logs, design docs that bind, the four states of every list, density, native controls first, a look drawn from the app's own why, and an AI review that never grades.

Part of the `universal-app-skills` marketplace. From a terminal:

```
claude plugin install app-method@universal-app-skills
```

Each skill below can be called as `/app-method:<skill>`, and Claude also reaches for it on its own when the work fits.

## Skills

- `learning-orientation-design`: Use before implementing any new feature, and when starting a new app.
- `feature-shipping-discipline`: Use as the end-to-end workflow for shipping any feature change.
- `architectural-decision-log`: Use when a project has a DECISIONS.md (or ADR log) capturing architecture choices.
- `binding-design-doc-discipline`: Use when a project has a binding design doc (DESIGN.md, WEB-DESIGN.md, STYLE_GUIDE.md, etc.) that governs UI/IA decisions.
- `universal-feature-states`: Use when designing any list, grid, search, sheet, or feature with content that loads.
- `mobile-first-density-design`: Use when designing or reviewing any UI
- `native-platform-first`: Use before building any custom UI component, animation, gesture, modal, dropdown, or interaction.
- `learner-experience-design`: Use when designing what a person sees once they are signed in, enrolled, or otherwise "in" (a home, dashboard, account page, header, or role-based view), and whenever an app serves learners and the people who teach them.
- `make-it-look-like-itself`: Use when an app built from this template still wears the template's look (its placeholder colors, type, and icon), when the builder says 'it looks like every other app', 'make it ours', 'give it a look', 'design the...
- `human-shaped-review`: Use when the builder asks for feedback on their app the human-shaped way: 'review my app', 'is this human-shaped?', 'give me feedback before I share it', 'check my declaration', before a cohort show-and-tell, or...
- `two-agent-handoff`: Use when TWO AI agent surfaces with different capabilities collaborate on one project
- `3d-feature-debug-loop`: Use when iterating on a complex visual / 3D feature where user feedback keeps surfacing the same kind of bug after several "fix" attempts.
- `third-party-revocation-resilience`: Use when the app depends on a third party's data, images, or API (a price guide, a metadata provider, a scraping target, a partner feed)
- `third-party-ip-monetization`: Use BEFORE building an app on IP or content you don't own (secure permission first; the licensing conversation is milestone one), and when planning to monetize an app built around IP or content you don't own
- `app-fleet-stewardship`: Use when one owner has several apps made from this template and wants them kept current and worked on from one place.

## Where these came from

Every skill here is copied as written from `.claude/skills/` in [UniversalAppTemplate](https://github.com/bhwilkoff/UniversalAppTemplate).

A few of them point at scripts in that template's `tools/` folder, so those steps only run in a project built from the template: `mobile-first-density-design`, `make-it-look-like-itself`, `app-fleet-stewardship`. The rest of each skill, the reasoning and the patterns, works anywhere.

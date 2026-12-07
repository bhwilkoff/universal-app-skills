# App TV

The living room: Apple TV focus and ten-foot type, Google TV and Fire TV, Samsung and LG web apps, Roku in BrightScript, and the detail screens that came out the same on every television.

Part of the `universal-app-skills` marketplace. From a terminal:

```
claude plugin install app-tv@universal-app-skills
```

Each skill below can be called as `/app-tv:<skill>`, and Claude also reaches for it on its own when the work fits.

## Skills

- `tvos-platform-patterns`: Use before any tvOS UI / focus / layout / animation / image-pipeline / persistence work.
- `smart-tv-platform-expansion`: Take an existing app to the living room
- `androidtv-compose-focus`: REFERENCE IMPLEMENTATION (Archive Watch) behind the generic `smart-tv-platform-expansion` skill
- `smarttv-web-app`: REFERENCE IMPLEMENTATION (Archive Watch) behind the generic `smart-tv-platform-expansion` skill
- `roku-brightscript-app`: Build a real Roku channel in BrightScript + SceneGraph and drive it autonomously over the network.
- `ten-foot-detail-design`: The reusable design of a Detail/hero page and its neighbours (Series, Search) on a ten-foot TV screen, distilled from building the same patterns twice

## Where these came from

Every skill here is copied as written from `.claude/skills/` in [UniversalAppTemplate](https://github.com/bhwilkoff/UniversalAppTemplate).

A few of them point at scripts in that template's `tools/` folder, so those steps only run in a project built from the template: `smart-tv-platform-expansion`, `androidtv-compose-focus`, `smarttv-web-app`, `roku-brightscript-app`. The rest of each skill, the reasoning and the patterns, works anywhere.

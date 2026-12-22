# App TV

The living room: Apple TV focus and ten-foot type, Google TV and Fire TV, Samsung and LG web apps, Roku in BrightScript, and the detail screens that came out the same on every television.

Part of the `universal-app-skills` marketplace. From a terminal:

```
claude plugin install app-tv@universal-app-skills
```

Each skill below can be called as `/app-tv:<skill>`, and Claude also reaches for it on its own when the work fits.

## Skills

- `tvos-platform-patterns`: Use before any tvOS UI, focus, layout, animation, image or persistence work.
- `smart-tv-platform-expansion`: Use when taking an existing app to the living room on any TV platform.
- `androidtv-compose-focus`: Use after smart-tv-platform-expansion when changing any Android TV, Google TV or Fire TV screen, focus, manifest or playback path.
- `smarttv-web-app`: Use after smart-tv-platform-expansion when changing a web-TV build for LG webOS, Samsung Tizen or VIDAA.
- `roku-brightscript-app`: Use when building or debugging a Roku channel in BrightScript and SceneGraph.
- `ten-foot-detail-design`: Use when designing a Detail, Series or Search screen for a TV.

## Where these came from

Every skill here is copied as written from `.claude/skills/` in [UniversalAppTemplate](https://github.com/bhwilkoff/UniversalAppTemplate).

A few of them point at scripts in that template's `tools/` folder, so those steps only run in a project built from the template: `smart-tv-platform-expansion`, `androidtv-compose-focus`, `smarttv-web-app`, `roku-brightscript-app`. The rest of each skill, the reasoning and the patterns, works anywhere.

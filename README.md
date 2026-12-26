# Universal App Skills

I want the lessons from every app I've shipped to be there the next time I, or anyone, sits down to build one. These are the skills I wrote while building apps from the [Universal App Template](https://github.com/bhwilkoff/UniversalAppTemplate), packaged as Claude plugins so they travel with you into Claude Code, the Claude desktop app and claude.ai, not just into projects made from the template.

There are 81 skills in seven plugins. Install the ones that match the work in front of you.

| Plugin | What it holds | Skills |
|---|---|---|
| `app-method` | The method behind every feature: the four human-shaped questions, the order of a change, decision logs, the four states of every list, a look drawn from the app's own why | 14 |
| `app-platforms` | One app on the web, iPhone and iPad, the Mac, Android and Windows, plus parity, multiplayer, camera recognition, 3D, live media, SharePlay in production, and OAuth from an installed app | 18 |
| `app-tv` | Apple TV, Google TV and Fire TV, Samsung and LG, Roku | 6 |
| `app-data` | Shared data, stable IDs, images, catalogs, archive.org, facts from Wikipedia, honest prices, finance apps | 19 |
| `app-shipping` | Device testing, every store's submission from the command line, emails whose links survive, CI, metrics, secrets, ending an app well | 15 |
| `app-learning` | Learning platforms on GitHub and Google, shared canvases, Meet add-ons, live sessions, Claude connectors | 5 |
| `app-social` | Teasers, short videos, posts made by hand, a privacy review before pictures of people go public | 4 |

Each plugin folder has its own README listing every skill.

## Install from a terminal

```
claude plugin marketplace add bhwilkoff/universal-app-skills
```

```
for p in app-method app-platforms app-tv app-data app-shipping app-learning app-social; do claude plugin install $p@universal-app-skills; done
```

A skill can be called by name, like `/app-tv:roku-brightscript-app`, and Claude also picks one up on its own when the work fits. To get new versions later:

```
claude plugin marketplace update universal-app-skills && claude plugin update app-method@universal-app-skills
```

Apps made from the template also use the `fleet` plugin, which names the skills each piece of work needs. Update each plugin you installed by name:

```
claude plugin update fleet@universal-app-skills
```

A copy made before December 2026 does not update on its own. In its `.claude/settings.json`, add `"autoUpdate": true` to the `universal-app-skills` entry under `extraKnownMarketplaces`.

## Install in the Claude app

In claude.ai or the desktop app, open Customize, then Plugins, then Add, then Add marketplace, and add `bhwilkoff/universal-app-skills` from a repository. Plugins added there follow your account into Chat, Cowork and Claude Code.

## The fleet plugin

`fleet` holds no skills. It holds what has to happen the same way in every repository on a machine: a brief when a session starts, fixed-model agents, and two guards (every agent launch names a model; devices are leased before they are touched). Its source is `fleet-plugin/` in the template, and it is copied here as written.

## The skills I did not write

The template also carries skills from other folks: the Apple framework skills from swift-ios-skills, ui-ux-pro-max, frontend-design, Killer-UI and app-store-screenshots. They are not repackaged here. Their makers publish them, and installing from the source keeps you current and keeps their licenses with their work. `groups.json` lists each one and where it lives.

```
claude plugin marketplace add dpearson2699/swift-ios-skills && claude plugin install all-ios-skills@swift-ios-skills
```

```
claude plugin marketplace add nextlevelbuilder/ui-ux-pro-max-skill && claude plugin install ui-ux-pro-max@ui-ux-pro-max-skill
```

```
claude plugin install frontend-design@claude-plugins-official
```

## Keeping this in step with the template

The template is still where I write and fix skills. This repo is built from it, never edited by hand. `groups.json` says which skill goes in which plugin, and one script copies them over as they are:

```
python3 scripts/build-from-template.py ../UniversalAppTemplate
```

A GitHub Action (`.github/workflows/sync-from-template.yml`) runs this every 15 minutes and whenever you start it by hand from the Actions tab, commits any change, and bumps the version of each plugin whose skills changed. So the way to iterate on a skill is to change it in the template (or upstream it there from an app repo); it reaches the plugins within minutes, or at once if you start the Action. An edit made here by hand is overwritten by the next sync. A new skill in the template opens an issue here asking which plugin it belongs to.

A plugin's version goes up only when one of its skills changed, which is what tells Claude Code and claude.ai there is something new. A new skill in the template needs a line in `groups.json` before the script will pick it up.

Some skills point at scripts in the template's `tools/` folder. Those steps only run inside a project built from the template. The thinking in them works anywhere.

## License

MIT, the same as the template.

# App Shipping

Seeing it work and keeping it running: real devices and shared benches, every store's submission from the command line, a reviewer's demo video, agent-drafted emails whose links survive, CI that never cries wolf, a daily pulse page, store metrics, timed loops, secrets with no bookkeeping, and ending an app well.

Part of the `universal-app-skills` marketplace. From a terminal:

```
claude plugin install app-shipping@universal-app-skills
```

Each skill below can be called as `/app-shipping:<skill>`, and Claude also reaches for it on its own when the work fits.

## Skills

- `device-observation-harness`: Use when a fix cannot be verified from the app's own logs or a simulator: Apple TV behavior, iPhone/iPad on real hardware, the Mac app's window, D-pad focus on Google TV / Fire TV, Roku channels, web TV on...
- `autonomous-fleet-testing`: Build, extend or run automation that drives REAL devices (iOS, iPadOS, tvOS, macOS, Android, Google TV, Fire TV, Roku, web TV, Windows, web) and grades the app from the screen rather than its own logs.
- `concurrent-agent-device-leases`: Use when more than one agent session drives the same physical test devices (two Claude Code sessions in different repos sharing a bench of phones and TVs), or any runner that force-stops apps and resets device state.
- `store-submission-playbook`: Use when preparing ANY store submission (App Store iOS/iPadOS/tvOS/macOS, Google Play, Amazon Appstore, Roku, Samsung Tizen, Microsoft Store): TestFlight/internal tracks, listings, screenshots, signing, review prep,...
- `review-demo-video`: Use before recording ANY screencast or demo video that a reviewer or a viewer will judge, such as a Google OAuth verification video, a Google Workspace Marketplace review screencast, an App Store or Play review...
- `connector-drafted-email-links`: Use whenever an agent writes or edits a Gmail draft through the claude.ai Gmail connector (create_draft, update_draft) and the email holds any link or web address: a reviewer reply, an invitation, a support answer, a...
- `cloud-appstore-submission`: Use when building, signing, uploading or submitting any Apple App Store build (iOS / iPadOS / tvOS / macOS), especially from a dev Mac running a beta OS.
- `apple-app-store-cli-submission`: The version / release / review half of an Apple App Store ship, from the CLI, behind the generic `cloud-appstore-submission` skill (consult that first for build, sign, upload).
- `play-cli-submission`: Use when shipping an Android build (AAB) to Google Play without the Play Console GUI, from CI (play-release.yml builds to internal; promote the SAME versionCode with play_promote.py) or the CLI (submit-play.sh).
- `product-pulse-dashboard`: Build a daily product-health dashboard that reads every channel a shipped app has
- `store-metrics-pipelines`: Read downloads, installs, active devices, ratings, reviews and crash clusters out of App Store Connect, Google Play, the Amazon Appstore and Roku, plus Google Search Console and Cloud Monitoring.
- `ci-fleet-engineering`: Use when adding, editing, or debugging ANY GitHub Actions workflow that mutates shared data, publishes an artifact, reports, or runs on a cron, and when diagnosing CI failures, cancelled runs, lock contention, lost...
- `autonomous-loop-cadence`: Use when running an autonomous /loop on a multi-platform codebase, or picking one up after compaction.
- `secrets-without-bookkeeping`: Use when an app needs any key, token, password, certificate or signing identity, when an agent is blocked on a credential, when the owner says they do not want to keep track of keys, or before claiming a CI workflow...
- `app-sunset-playbook`: Use when shutting an app down, unpublishing it from a store, winding down its backend, or archiving its repository, and when designing a new app so that it CAN end well.

## Where these came from

Every skill here is copied as written from `.claude/skills/` in [UniversalAppTemplate](https://github.com/bhwilkoff/UniversalAppTemplate).

A few of them point at scripts in that template's `tools/` folder, so those steps only run in a project built from the template: `device-observation-harness`, `autonomous-fleet-testing`, `concurrent-agent-device-leases`, `store-submission-playbook`, `review-demo-video`, `cloud-appstore-submission`, `apple-app-store-cli-submission`, `play-cli-submission`, `product-pulse-dashboard`, `store-metrics-pipelines`, `ci-fleet-engineering`, `autonomous-loop-cadence`, `secrets-without-bookkeeping`. The rest of each skill, the reasoning and the patterns, works anywhere.

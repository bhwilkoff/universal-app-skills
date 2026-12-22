# App Shipping

Seeing it work and keeping it running: real devices and shared benches, every store's submission from the command line, a reviewer's demo video, agent-drafted emails whose links survive, CI that never cries wolf, a daily pulse page, store metrics, timed loops, secrets with no bookkeeping, and ending an app well.

Part of the `universal-app-skills` marketplace. From a terminal:

```
claude plugin install app-shipping@universal-app-skills
```

Each skill below can be called as `/app-shipping:<skill>`, and Claude also reaches for it on its own when the work fits.

## Skills

- `device-observation-harness`: Use when a fix can't be verified from logs or a simulator and needs real hardware or a screen.
- `autonomous-fleet-testing`: Use when building or running automation that drives real devices and grades the app from the screen.
- `concurrent-agent-device-leases`: Use when more than one agent session shares physical test devices.
- `store-submission-playbook`: Use when preparing any store submission: Apple, Google Play, Amazon, Roku, Samsung or Microsoft.
- `review-demo-video`: Use before recording any screencast or demo video a reviewer or viewer will judge.
- `connector-drafted-email-links`: Use when writing or editing a Gmail draft through the claude.ai connector that holds any link.
- `cloud-appstore-submission`: Use when building, signing, uploading or submitting an Apple App Store build, especially from a beta-OS Mac.
- `apple-app-store-cli-submission`: Use after cloud-appstore-submission to create an App Store version, attach a build, submit or audit from the CLI.
- `play-cli-submission`: Use when shipping an Android AAB to Google Play from CI or the CLI.
- `product-pulse-dashboard`: Use when someone wants one place to see how an app is doing, or a Pulse reading is stale or zero.
- `store-metrics-pipelines`: Use when reading downloads, installs, ratings, reviews or crashes from app stores or Search Console.
- `ci-fleet-engineering`: Use when adding or debugging a GitHub Actions workflow that changes shared data, publishes, reports or runs on cron.
- `autonomous-loop-cadence`: Use when running an autonomous /loop, or resuming one after compaction.
- `secrets-without-bookkeeping`: Use when an app needs a key, token, password, certificate or signing identity, or an agent is blocked on one.
- `app-sunset-playbook`: Use when shutting down or unpublishing an app, or designing a new one so it can end well.

## Where these came from

Every skill here is copied as written from `.claude/skills/` in [UniversalAppTemplate](https://github.com/bhwilkoff/UniversalAppTemplate).

A few of them point at scripts in that template's `tools/` folder, so those steps only run in a project built from the template: `device-observation-harness`, `autonomous-fleet-testing`, `concurrent-agent-device-leases`, `store-submission-playbook`, `review-demo-video`, `cloud-appstore-submission`, `apple-app-store-cli-submission`, `play-cli-submission`, `product-pulse-dashboard`, `store-metrics-pipelines`, `ci-fleet-engineering`, `autonomous-loop-cadence`, `secrets-without-bookkeeping`. The rest of each skill, the reasoning and the patterns, works anywhere.

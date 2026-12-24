# App Platforms

One app on every platform: the web, iPhone and iPad, the Mac, Android and Windows, plus parity, values that match everywhere, multiplayer, camera recognition, 3D rendering, web parts with weight and touch, live capture, streaming from hosts you do not control, SharePlay in production, and OAuth from an installed app.

Part of the `universal-app-skills` marketplace. From a terminal:

```
claude plugin install app-platforms@universal-app-skills
```

Each skill below can be called as `/app-platforms:<skill>`, and Claude also reaches for it on its own when the work fits.

## Skills

- `web-platform-patterns`: Use before any vanilla web UI, routing, data, offline or image work.
- `tactile-web-interfaces`: Use before building a web part people grab, throw, stack, or weigh, or one with physics, 3D materials, or impact sound.
- `ios-production-gotchas`: Use first when an iOS/iPadOS SwiftUI feature is being built or misbehaves.
- `ios-share-extension`: Use when adding an iOS Share Extension that takes content from other apps.
- `macos-platform-patterns`: Use before any macOS shell, player, hero, browse, window, document or image work.
- `macos-native-app-shell`: Use after macos-platform-patterns when you need its worked example, Archive Watch's native Mac app.
- `android-production-gotchas`: Use first when building or debugging an Android app in Kotlin, Compose and Material 3.
- `windows-production-gotchas`: Use when building or debugging the Windows app (Avalonia, FluentAvalonia, .NET), even from a Mac.
- `multiplatform-expansion-method`: Use when planning to add a platform to an existing app or to set platform floors.
- `cross-platform-parity-discipline`: Use when shipping any user-facing feature in a multi-platform repo, or auditing parity.
- `cross-platform-determinism`: Use when a value must come out identical on every platform.
- `cross-platform-multiplayer`: Use when building real-time multiplayer across native and web, on the LAN or online.
- `camera-recognition-pipeline`: Use when a live camera must identify physical objects such as cards, labels, tickets, books or receipts.
- `realitykit-3d-card-rendering`: Use when building or debugging 3D card rendering in iOS RealityKit.
- `3d-feature-sim-validation`: Use when 3D or video rendering work can't be seen on the device as you iterate, so render it offline first.
- `live-capture-and-broadcast`: Use when an app captures camera, mic, app audio or a window, mixes it, streams it live or records it.
- `resilient-media-streaming`: Use when streaming video or audio from hosts you don't control, or playback keeps stalling.
- `shareplay-production-lessons`: Use with shareplay-activities when building, debugging or verifying SharePlay in a shipped app.
- `installed-app-oauth`: Use when an installed or TV app signs someone in to Google, YouTube, Twitch or similar, or sign-in breaks.

## Where these came from

Every skill here is copied as written from `.claude/skills/` in [UniversalAppTemplate](https://github.com/bhwilkoff/UniversalAppTemplate).

A few of them point at scripts in that template's `tools/` folder, so those steps only run in a project built from the template: `web-platform-patterns`, `ios-production-gotchas`, `ios-share-extension`, `android-production-gotchas`, `windows-production-gotchas`. The rest of each skill, the reasoning and the patterns, works anywhere.

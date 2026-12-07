# App Platforms

One app on every platform: the web, iPhone and iPad, the Mac, Android and Windows, plus parity, values that match everywhere, multiplayer, camera recognition, 3D rendering, live capture, streaming from hosts you do not control, SharePlay in production, and OAuth from an installed app.

Part of the `universal-app-skills` marketplace. From a terminal:

```
claude plugin install app-platforms@universal-app-skills
```

Each skill below can be called as `/app-platforms:<skill>`, and Claude also reaches for it on its own when the work fits.

## Skills

- `web-platform-patterns`: Use before any web (vanilla HTML/CSS/JS, no build step, static hosting) UI / routing / data / offline / image work.
- `ios-production-gotchas`: Use FIRST when building or debugging iOS/iPadOS SwiftUI features and a symptom matches: the production lessons from four shipped App Store apps that no framework skill covers.
- `ios-share-extension`: Use when adding an iOS Share Extension (share-sheet target) to an app
- `macos-platform-patterns`: Use before any macOS app shell / player / hero / browse / window / document / image work.
- `macos-native-app-shell`: REFERENCE IMPLEMENTATION (Archive Watch) behind the generic `macos-platform-patterns` skill
- `android-production-gotchas`: Use FIRST when building or debugging the Android (Kotlin + Compose + M3) app: production lessons from shipping Compose apps to Google Play that the framework docs don't carry.
- `windows-production-gotchas`: Use when building or debugging the Windows (Avalonia + FluentAvalonia + .NET) app
- `multiplatform-expansion-method`: Use when planning to add a platform to an existing app (iOS app going to web/Android/tvOS, etc.), sequencing a multi-platform buildout, or scoping how much of an existing codebase a new platform can reuse.
- `cross-platform-parity-discipline`: Use when shipping ANY user-facing feature in a multi-platform repo, when asked to check parity or audit features, or before a launch wave on any platform.
- `cross-platform-determinism`: Use whenever a value must come out IDENTICAL on every platform
- `cross-platform-multiplayer`: Use when building any real-time multiplayer that must span native (iOS/macOS/tvOS/Android) AND the web
- `camera-recognition-pipeline`: Use when building or debugging any feature that identifies physical objects with a live camera
- `realitykit-3d-card-rendering`: Use when building or debugging 3D card-rendering features in iOS RealityKit / RealityFoundation
- `3d-feature-sim-validation`: Use when iterating on 3D / RealityKit / video-render features where you cannot directly see the on-device output.
- `live-capture-and-broadcast`: Use when an app captures a camera, microphone, another app's audio, or a window, mixes it with media it plays, or publishes live (RTMP/RTMPS to YouTube or Twitch, or records several sources to a file).
- `resilient-media-streaming`: Use when streaming video/audio from hosts you don't control (archives, CDNs with idle-connection resets, redirect-heavy origins), when playback "stalls every minute or two" despite good bandwidth, or when porting...
- `shareplay-production-lessons`: Use with shareplay-activities whenever you build, debug, or verify SharePlay (Group Activities) in a shipped tvOS, iOS, or macOS app, especially coordinated playback.
- `installed-app-oauth`: Use when an installed app (iOS, iPadOS, macOS, tvOS, Android, or a TV) signs a person in to a third-party provider such as Google, YouTube, or Twitch, or when a sign-in button, token refresh, or redirect breaks.

## Where these came from

Every skill here is copied as written from `.claude/skills/` in [UniversalAppTemplate](https://github.com/bhwilkoff/UniversalAppTemplate).

A few of them point at scripts in that template's `tools/` folder, so those steps only run in a project built from the template: `web-platform-patterns`, `ios-production-gotchas`, `ios-share-extension`, `android-production-gotchas`, `windows-production-gotchas`. The rest of each skill, the reasoning and the patterns, works anywhere.

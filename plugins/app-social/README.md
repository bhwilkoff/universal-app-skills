# App Social

Social media made by hand: vertical teasers, short videos cut from real footage, posts a person makes and posts themselves, and a privacy review before pictures of people go public.

Part of the `universal-app-skills` marketplace. From a terminal:

```
claude plugin install app-social@universal-app-skills
```

Each skill below can be called as `/app-social:<skill>`, and Claude also reaches for it on its own when the work fits.

## Skills

- `social-video-teaser-craft`: Use when automating social posting of vertical video teasers, or shaping captions per platform.
- `short-video-editing`: Use when hand-cutting a short vertical video from real footage with ffmpeg and Pillow.
- `social-post-craft`: Use when making social posts a person will publish by hand, or a posting plan for a volunteer.
- `media-privacy-review`: Use before publishing any photo or video showing people, homes, handwriting or documents.

## Where these came from

Every skill here is copied as written from `.claude/skills/` in [UniversalAppTemplate](https://github.com/bhwilkoff/UniversalAppTemplate).

A few of them point at scripts in that template's `tools/` folder, so those steps only run in a project built from the template: `short-video-editing`, `social-post-craft`, `media-privacy-review`. The rest of each skill, the reasoning and the patterns, works anywhere.

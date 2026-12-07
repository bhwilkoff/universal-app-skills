# App Social

Social media made by hand: vertical teasers, short videos cut from real footage, posts a person makes and posts themselves, and a privacy review before pictures of people go public.

Part of the `universal-app-skills` marketplace. From a terminal:

```
claude plugin install app-social@universal-app-skills
```

Each skill below can be called as `/app-social:<skill>`, and Claude also reaches for it on its own when the work fits.

## Skills

- `social-video-teaser-craft`: Use when building an automated social-media programme that posts VIDEO
- `short-video-editing`: Use when cutting a short vertical video (a Reel, Short, TikTok or story) by hand from real footage with ffmpeg and Pillow, such as a montage of old footage under building text, a supercut of film clips, a narrated...
- `social-post-craft`: Use when making social posts that a person will post by hand (feed images, carousels, Stories, Reels captions) for a campaign, a launch, an app or a cause, or when writing the posting plan a busy volunteer works from.
- `media-privacy-review`: Use before publishing any photo or video with people, homes, handwriting or documents in it, whether that's a social post, a Reel, a public media archive, a repository made public, or a template that carries an...

## Where these came from

Every skill here is copied as written from `.claude/skills/` in [UniversalAppTemplate](https://github.com/bhwilkoff/UniversalAppTemplate).

A few of them point at scripts in that template's `tools/` folder, so those steps only run in a project built from the template: `short-video-editing`, `social-post-craft`, `media-privacy-review`. The rest of each skill, the reasoning and the patterns, works anywhere.

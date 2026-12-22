# App Data

Data and catalogs: build the data once and let every app read it, stable IDs, images on a CDN, pictures and catalogs you did not make, archive.org, checked facts from Wikipedia, feeds ranked by values, honest prices, trading without touching money, and apps that hold people's financial data.

Part of the `universal-app-skills` marketplace. From a terminal:

```
claude plugin install app-data@universal-app-skills
```

Each skill below can be called as `/app-data:<skill>`, and Claude also reaches for it on its own when the work fits.

## Skills

- `shared-data-plane-contract`: Use when several clients read the same published data, or its schema or hosting changes.
- `web-catalog-data-layer`: Use when touching the web viewer's data access (/watch/) or adding a web feature that needs catalog data.
- `web-content-extraction`: Use when an app fetches and renders third-party pages: reader mode, article extraction or link previews.
- `canonical-entity-identity`: Use when a catalog needs stable per-item IDs, IDs collide, or IDs must migrate.
- `per-ecosystem-sync-islands`: Use when syncing a person's favorites, progress, playlists or settings across devices, or adding sign-in.
- `zero-cost-hosted-backend`: Use when an app needs shared user data: accounts, profiles, shared collections, moderation or social features.
- `image-cdn-discipline`: Use when an app serves a large image catalog, picks where images live, or grids and details load slowly or blurry.
- `artwork-presentation-design`: Use when images of mixed or unknown aspect ratios share one slot: header, hero, Now Playing art, tile, avatar.
- `uniform-imagery-design`: Use when images you didn't make must read as one set in a repeated slot such as a face wall, grid or card.
- `content-corpus-derivation`: Use when an app ships a corpus derived from a messy external source: facts, cards, questions or entries.
- `wikipedia-fact-extraction`: Use when turning Wikipedia or Wikidata into checked facts, cards or questions at build time.
- `evidence-gated-catalog-curation`: Use when deciding what to show, hide, recommend or say about items in a catalog you did not author.
- `catalog-experience-design`: Use when designing how a large, mostly sparse catalog is browsed, found, played and shared.
- `internet-archive-source`: Use when an app or pipeline reads archive.org, for metadata, files, streaming or catalog building.
- `values-based-feed-ranking`: Use when building a feed, discovery tab, for-you ranking or multi-source merge.
- `provenance-honest-market-data`: Use when an app shows prices, valuations, comps or market signals, or matches listings to its catalog.
- `marketplace-adjacent-design`: Use before adding any user-to-user trading, selling, matching or classifieds feature.
- `finance-app-foundations`: Use when building an app that reads or stores people's financial data.
- `money-story-design`: Use when designing how people view, write about and share their own spending.

## Where these came from

Every skill here is copied as written from `.claude/skills/` in [UniversalAppTemplate](https://github.com/bhwilkoff/UniversalAppTemplate).

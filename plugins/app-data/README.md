# App Data

Data and catalogs: build the data once and let every app read it, stable IDs, images on a CDN, pictures and catalogs you did not make, archive.org, checked facts from Wikipedia, feeds ranked by values, honest prices, trading without touching money, and apps that hold people's financial data.

Part of the `universal-app-skills` marketplace. From a terminal:

```
claude plugin install app-data@universal-app-skills
```

Each skill below can be called as `/app-data:<skill>`, and Claude also reaches for it on its own when the work fits.

## Skills

- `shared-data-plane-contract`: Use when multiple clients consume the same content/data (a catalog, feed, corpus, or library), when designing how published data reaches the apps, when a browser client needs the shared data (CORS/Range realities),...
- `web-catalog-data-layer`: Use when touching the web viewer's data access (/watch/), adding a web feature that needs catalog data, or considering SQLite-over-HTTP for the browser.
- `web-content-extraction`: Use when an app needs to fetch and render THIRD-PARTY page content the app doesn't control
- `canonical-entity-identity`: Use when a catalog/corpus needs stable per-entity identifiers, when designing or evolving a composite ID formula, when two records collide on the current ID, when migrating IDs across bundles + databases, or when an...
- `per-ecosystem-sync-islands`: Use when adding sync of user state (favorites, progress, playlists, preferences) across devices, when adding sign-in, or when tempted to stand up a sync backend.
- `zero-cost-hosted-backend`: Use when an app needs SHARED user data
- `image-cdn-discipline`: Use when an app serves a large image catalog (hundreds to tens of thousands of images), when choosing where image bytes live, when grids scroll slowly or detail views load blurry art, or when standing up or migrating...
- `artwork-presentation-design`: Use when designing how images of MIXED, unknown, or uncontrolled aspect ratios appear in one slot (a page header, a hero band, Now Playing art, a detail figure, a tile, an avatar), on any platform.
- `uniform-imagery-design`: Use when images you did not make (archival photographs, halftone scans, cartoons, title cards, lobby cards, plaques, group photos, user uploads) must read as ONE set in a repeated slot (a face wall, a show tile, a...
- `content-corpus-derivation`: Use when the app ships a CORPUS derived from a messy external source
- `wikipedia-fact-extraction`: Use when an app turns Wikipedia or Wikidata into checked facts, cards, or questions at build time.
- `evidence-gated-catalog-curation`: Use when an app serves a catalog it did not author (public-domain media, an archive, user uploads, third-party metadata) and must decide what to show, hide, recommend, or say about each item.
- `catalog-experience-design`: Use when designing how a LARGE, UNEVENLY DESCRIBED catalog (tens of thousands of items you did not author, most of them sparse) is found, listened to or watched, made from, and shared, on any platform.
- `internet-archive-source`: Use when an app or pipeline reads archive.org (the Internet Archive): enumerating collections, fetching item metadata, picking a playable file, streaming audio or video, harvesting reviews/views/lists, or building a...
- `values-based-feed-ranking`: Use when building any algorithmic content surface
- `provenance-honest-market-data`: Use when an app displays prices, valuations, comps, or any market signal (collectibles, resale, tickets, real-estate comps, marketplace data), when the sold-data API you wanted doesn't exist or won't grant access,...
- `marketplace-adjacent-design`: Use when adding ANY user-to-user trading, selling, matching, or classifieds feature to an app
- `finance-app-foundations`: Use when building any app that reads or stores people's financial data: Apple FinanceKit (Apple Card, Apple Cash, Savings), bank or card CSV/OFX imports, transactions, balances, budgets.
- `money-story-design`: Use when designing how people look at, write about, and share their own spending: a ledger, a purchase detail, memos or notes on transactions, budgets, categories, values or tags, monthly reviews, photos attached to...

## Where these came from

Every skill here is copied as written from `.claude/skills/` in [UniversalAppTemplate](https://github.com/bhwilkoff/UniversalAppTemplate).

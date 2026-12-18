# House of Growth

Complete, self-contained export of the Dutch House of Growth website: HTML, CSS, JavaScript, content sources, generation scripts, photographs, fonts, mockups and showreels.

## Run locally

Python 3 is sufficient. There are no package dependencies.

```sh
python3 -m http.server 8766 --directory dist
```

Open http://localhost:8766/. Run a local server instead of opening the HTML directly, because the website uses root-relative paths.

## Edit and regenerate

- `content/homepage-copy.json`: homepage and contact copy.
- `content/team.json`: team profiles.
- `services.json`: service copy, strategy disclosure topics and content showreels.
- `scripts/apply-homepage-copy.py`: applies the homepage content.
- `scripts/build-services.py`: generates service pages, Team, Contact, navigation and asset version hashes.
- `dist/styles.css`, `dist/app.js`, `dist/service-visuals.css`, `dist/service-interactions.js`: presentation and interactions.
- `dist/assets/`: included photographs, fonts, generated artwork and supplied videos.

```sh
python3 scripts/apply-homepage-copy.py
python3 scripts/build-services.py
```

## Export status, 18 December 2026

The export includes the published version 40 plus the latest local client text feedback:

- Full marketing strategy copy with 12 native expandable topics.
- Revised marketing consultancy copy.
- Five Meta advertising campaign capabilities.
- Revised content creation copy, seven capabilities and two supplied showreels.
- Dark bordeaux loading background (#39131B).
- Updated Gemini, Google, ChatGPT and Claude device artwork.

The text-feedback changes were checked locally and were not yet published on ChatGPT Sites when exported. `PENDING-CHANGES.md` records remaining content questions, including the three real brandbooks and requested video edits. Generated creative references are documented in `branding-asset-sources.md`.

## Hosting elsewhere

Serve `dist/` as the website root on any static host. The generated HTML and assets are included, so no build service is required. Keep directory routes (for example `/services/branding/`) working. No GitHub Pages deployment or automatic publication is enabled by this export.

`.openai/hosting.json` preserves the original Sites project reference for continuity. It is not a credential and is not required by other hosts. The current public preview is https://house-of-growth-studio.visiblyahead.chatgpt.site/.

The pages intentionally retain `noindex, nofollow` until the final launch. Remove that only when the website is ready to be indexed.

All GitHub authentication must be provided outside this repository. No credentials or local Git configuration are included.

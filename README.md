# PixFace website

Jekyll landing page for [pixface.app](https://pixface.app/), hosted on GitHub Pages. The App Store ID is `1560982234`.

## Edit content

- `_config.yml`: production origin, homepage title/description, app link, brand colors and contact information.
- `_data/landing.yml`: feature descriptions, screenshot captions, editing steps and FAQ. Visible FAQ answers and structured data share this source.
- `_includes/head.html`: page metadata, canonical URLs and social cards.
- `_includes/structured-data.html`: homepage SoftwareApplication, WebSite and FAQPage JSON-LD.
- `_pages/`: existing privacy policy and terms, each with a unique title and description.
- `assets/store/`: compressed production images. Original downloads in `assets/store/full/` and the original portrait in `assets/screenshot/` are excluded from the public build.
- `app.md`: verified feature evidence, keyword research, source links and deployment checks. Excluded from the public build.

## Build and verify

Use a current Ruby installation and Bundler, then run:

```sh
bundle install
JEKYLL_ENV=production bundle exec jekyll build --strict_front_matter
python3 scripts/check-seo.py _site
bundle exec jekyll serve
```

The checker uses Python 3.9+ with no extra dependencies. It validates every built HTML page, unique titles/descriptions, one H1 per page, canonical/social metadata, JSON-LD, visible FAQ consistency, local assets and link fragments, the sitemap and robots file. It also checks that research notes and full-resolution originals are excluded, and every page references the same versioned stylesheet containing the landing-page styles.

The stylesheet URL includes the GitHub Pages build revision (or the build timestamp locally). Keep this version when editing the head: reusing `/main.css` without a version can combine new HTML with a returning visitor's cached old layout, especially immediately after publishing.

In this change, the production build was verified with Jekyll 3.10.0 (the GitHub Pages Jekyll version), plus its Markdown parser, using an isolated temporary bundle. The supplied system Ruby 2.6 cannot resolve the latest transitive dependencies of the unpinned `github-pages` Gemfile; use a current Ruby for a regular `bundle install`.

No client JavaScript is needed to read the page, view screenshots, follow links or expand the FAQ. The old Universal Analytics tag was retired, and its unused tag is removed. Configure a current analytics property separately if needed.

## Publish

Deploy through the existing GitHub Pages setup. Keep `CNAME` as `pixface.app`, enable **Enforce HTTPS** in the host settings, and verify the HTTP/www redirect behavior there. No production deployment or host configuration change is made by editing these files.

After deployment, submit `https://pixface.app/sitemap.xml` in Google Search Console and inspect the homepage. Structured data helps describe the page; it does not guarantee search rankings or rich results.

Based on Emil Baehr's Automatic App Landing Page template. See [LICENSE](LICENSE).

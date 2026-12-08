# PixFace landing page SEO

Research date: 2026-12-08. Production domain: https://pixface.app/ (from CNAME).

## Verified app identity

| Field | Value |
| --- | --- |
| App Store name at research date | PixFace: Photo Editor & Blur |
| App Store ID | 1560982234 |
| Bundle ID | com.orxankerimli.PixFace |
| Version at review | 2.0.0 |
| Category | Photo & Video |
| Price | Free to download; optional in-app purchases |
| Premium | Premium presets, creative assets and watermark removal |
| Primary devices promoted | iPhone and iPad; defer exact compatibility to the live listing |
| Rating markup | Omitted: US lookup has only 3 ratings |
| Android | No matching official listing verified; do not link similarly named apps |

Sources: [Apple lookup](https://itunes.apple.com/lookup?id=1560982234&country=us), [App Store](https://apps.apple.com/us/app/id1560982234), [current website](https://pixface.app/), and the repository privacy policy. The policy allows server processing for some selected photos; do not claim all editing is offline, on device or anonymous. Do not claim video support, batch processing, free watermark removal or a web editor.

## App Store description (verbatim, retrieved on the research date)

Edit photos, create standout profile pictures and hide faces with blur, pixelation or creative masks. Make every photo yours with PixFace.

Give portraits a new look, try a different background or choose which faces to cover before you share.

• Create standout profile pictures
Combine portraits, cutouts and backgrounds for a profile picture that feels like you.

• Hide faces your way
Choose which faces to cover with blur, pixelation, masks or stickers.

• Start with a preset
Pick a ready-made look, add your photo and customize the design.

• Give your photo a new background
Remove the original and replace it with a solid color, gradient or image.

• Set the mood
Explore filters and photo effects to find the look you want.

• Add the finishing touches
Bring personality to portraits and everyday photos with stickers and outlines.

FROM PHOTO TO FINISHED EDIT
1. Choose a photo or start with a preset.
2. Customize the look, background and face effects.
3. Save to Photos or share your finished image.

Download PixFace and make your next photo your own.

PIXFACE PREMIUM
Unlock premium presets and creative assets, and remove the watermark from saved and shared images. Subscription options and prices are shown in the app.

Subscriptions renew automatically unless canceled. Manage or cancel your subscription in your App Store account settings.

Terms of Use: https://pixface.app/terms
Privacy Policy: https://pixface.app/privacypolicy

## Features and asset evidence

The landing page's searchable copy is in `_data/landing.yml`. Its eight FAQ answers and FAQPage JSON-LD are rendered from that same array. Supported features: selective face blur and pixelation, creative face masks, profile picture cutouts, background replacement with colors/gradients/images, presets, filters, stickers and outlines. The existing site portrait and all three added store screenshots were visually inspected.

| Asset | Evidence / use |
| --- | --- |
| assets/pixface-icon.svg | Existing configured brand icon; preserved |
| assets/screenshot/screenshot.png | Existing full-resolution branded portrait; retained as source |
| assets/store/hero.jpg | Optimized portrait for immediate HTML rendering, 506 × 1100 |
| assets/store/full/hide-faces.png | Published store slide 2; original download |
| assets/store/hide-faces.jpg | Blur, pixelation, eye cover and scribble examples; 779 × 1386 |
| assets/store/full/profile-pictures.png | Published store slide 3; original download |
| assets/store/profile-pictures.jpg | Portrait cutouts, outline and profile layouts; 779 × 1386 |
| assets/store/full/backgrounds.png | Published store slide 5; original download |
| assets/store/backgrounds.jpg | Original vs color and gradient backgrounds; 779 × 1386 |
| assets/store/social-hide-faces.jpg | 1200 × 630 social preview focused on hiding faces in photos |

Original store screenshots are excluded from the public build. Brand treatment preserves the site's peach background, dark hero and system fonts. The store screenshots use black backgrounds, white text and yellow accents.

## Keyword research and placement

Site positioning: **hiding faces in photos** is the main idea. Use it in the page title, primary heading, social titles and opening copy. Blur is one option alongside masks, stickers and pixelation, and belongs in feature descriptions rather than the app's name or main titles. Keep the visible brand name PixFace. The App Store name and verbatim description above are historical source evidence, not the site's positioning.

These are relevance and search intent findings, not Google search-volume estimates. Astro numbers below are **US iPhone App Store** metrics and must not be represented as Google metrics.

Astro tracked keywords, checked 2026-12-08:

| Term | Popularity | Difficulty | Ranking result |
| --- | ---: | ---: | --- |
| pixelate | 32 | 21 | 1000 sentinel / not ranked in tracked results |
| censor | 34 | 23 | 1000 sentinel / not ranked in tracked results |
| profile | 38 | 51 | 1000 sentinel / not ranked in tracked results |
| photo editor | 72 | 89 | 1000 sentinel / not ranked in tracked results |

A fresh US App Store search for `blur face` did not include PixFace among the returned top 10 apps. Astro's AI suggestions mostly returned competitor brand names and unrelated words; those were discarded. No keyword tracking or store metadata was changed.

Google-side results were checked for face blur / pixelation on iPhone, profile picture makers and photo background changers. All have relevant app or tutorial results. Broad `photo editor` has much stronger competition; prioritize precise tasks and the PixFace brand. `PixFace` alone also finds unrelated Android face-swap apps, so descriptive positioning matters.

| Primary query family | Placement |
| --- | --- |
| hide faces in photos | Title, H1, hero, description, feature heading, FAQ |
| photo editor for iPhone | Supporting feature copy and structured data category |
| face blur / blur faces in photos | Feature description at #face-blur and FAQ answers |
| pixelate faces | Feature description at #face-blur and mosaic FAQ |
| profile picture maker | #profile-pictures, feature intro, FAQ |
| photo background changer | #backgrounds, description, FAQ |

Secondary terms: photo presets, photo filters and effects, face masks, stickers, portrait outlines. Use them in their matching feature headings and descriptions; avoid meta-keyword tags and repeated keyword lists.

Long-tail coverage in the landing page:

| Search task | Current destination |
| --- | --- |
| how to hide a face in a photo on iPhone | /#face-blur and FAQ |
| how to pixelate a face on iPhone | /#face-blur and FAQ |
| how to hide one face in a group photo | /#face-blur and FAQ |
| how to make a profile picture on iPhone | /#profile-pictures and FAQ |
| how to change a photo background on iPhone | /#backgrounds and FAQ |
| how to add a gradient background to a photo | /#backgrounds |
| how to add outlines to a photo cutout | /#stickers |
| how to edit a photo with presets | /#presets and /#how-it-works |

Search examples: [face blur tutorial results](https://www.tomsguide.com/phones/iphones/your-iphone-has-a-hidden-face-blurring-feature-heres-how-to-use-it-in-your-photos-app), [pixelation tutorial result](https://poof.photo/blog/pixelate-a-face-on-iphone/), [profile picture app result](https://apps.apple.com/us/app/profile-picture-maker-propic/id1508861315), [background changer app result](https://apps.apple.com/us/app/photo-background-changer/id984826712). These establish search intent, not feature claims about PixFace.

## Implementation scope

Keep the existing Jekyll / GitHub Pages architecture. Deliver a crawlable landing page with feature explanations, screenshots, editing steps and FAQ; unique legal-page metadata; canonical and social tags; SoftwareApplication, WebSite and FAQPage JSON-LD; sitemap and robots. All landing content and images work without JavaScript. Retired Universal Analytics and client-side Apple lookup requests were removed from the active layouts. No analytics replacement ID was supplied.

No separate guide articles or new language routes are introduced in this change. The eight task phrases above are covered on the landing page; a future editorial expansion can develop distinct, useful guides. Do not create near-duplicate pages for the blur/pixelate variants or publish untranslated routes. GPT Image tooling is installed but no API key is configured in this session; new generated guide artwork is outside this landing-page change.

## Deployment checks

Verified locally: Jekyll 3.10.0 production build with strict front matter passes. `scripts/check-seo.py` passes for all three pages, including unique metadata, H1s, canonicals, JSON-LD, all eight visible/schema FAQ pairs, internal assets/anchors, sitemap and robots. Headless Chrome was checked at 1440 × 1000, 390 × 844 and 320 × 720 with no horizontal overflow or broken images; all three widths have working native FAQ controls, fitting navigation and a visible initial download button. Local sitemap, robots, privacy and terms routes all return HTTP 200. Desktop and phone screenshots were visually inspected, including the fully loaded screenshot gallery. Every production screenshot is under 200 KB; the original 5.1 MB hero is served as a 160 KB JPEG.

Local source changes do not publish the site. After deploying through the existing GitHub Pages workflow:

1. Enable **Enforce HTTPS** in the repository Pages settings. Verify HTTP and www variants redirect permanently to https://pixface.app/; redirect enforcement belongs to the host, not Jekyll templates. No alternate hostname or duplicate locale route was introduced.
2. Open the homepage, /privacypolicy/, /terms/, /robots.txt and /sitemap.xml. Verify canonical URLs use https://pixface.app/.
3. Submit https://pixface.app/sitemap.xml in Google Search Console and request homepage indexing.
4. Recheck the social preview and use Search Console URL Inspection to inspect the rendered page. FAQ markup does not guarantee a Google rich result. SoftwareApplication markup has no fabricated review/rating to meet rich-result requirements.
5. If analytics are wanted, configure an actual current analytics property; do not restore the retired UA property.

## Optional App Store follow-up (not applied)

The listing already includes Photo Editor and Blur in the title. Evaluate localized subtitle/keyword opportunities for pixelate, masks, cutout and background without duplicating title/subtitle words. Do not replace the keyword field without checking each locale and current ranking data. With few ratings, ask for a review after a successful saved edit using the platform review API.

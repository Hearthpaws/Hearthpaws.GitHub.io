# HearthPaws — GitHub Pages storefront (live)

The HearthPaws storefront served at **<https://hearthpaws.github.io/>**
(repo `Hearthpaws/Hearthpaws.GitHub.io`, branch `main`, `/` root, GitHub Pages `legacy` build).
One static page — `index.html` — plus `assets/`. No build step, no CDN, no framework;
PayPal does the checkout.

> **2026-12-13 — the live store moved here.** The storefront previously served from
> `chaeminleeandrew-blip/Hearthpaws` (`https://chaeminleeandrew-blip.github.io/Hearthpaws/`);
> that URL now only redirects to this one. Canonical, `og:url`, JSON-LD and the PayPal
> `return` / `cancel_return` URLs all point at `https://hearthpaws.github.io/`.

- **Brand:** HearthPaws — "Premium comfort for the pets who wait for you."
- **Range:** 45 products / 48 SKUs, every one sourced from **CJdropshipping** (`CJ6093490`).
- **Photography:** the supplier's own shot of the SKU that ships, 760 × 760 JPEG in `assets/`.
  The hero is a frame from the supplier's Haven Bed clip (`haven-grey-kittens-01.mp4`), cropped and
  darkened into a stage — the colourway is untouched.
- **Money:** USD. Free shipping at $50+, flat **$4.95** below it. All sales final — no returns or
  refunds. No reviews are published until real ones exist ("Verified reviews — coming soon").

## Checkout

The cart posts a **PayPal Cart Upload** form to `https://www.paypal.com/cgi-bin/webscr`
(`cmd=_cart`, `business=chaeminleeandrew@gmail.com`, `currency_code=USD`,
`handling_cart` = $4.95 under $50, return `https://hearthpaws.github.io/?checkout=success` /
`…?checkout=cancel`). Each line's `item_number` is the **CJ SKU**, so a paid order maps straight
into a CJ order:

```
PayPal order → cart lines (item_number = CJ SKU) → CJ order → pay with the saved card → tracking to the buyer
```

Ships to the **US, Canada, UK, Japan, Australia, Singapore and South Korea**, chosen in the cart's
*Deliver to* select (the code travels to PayPal in `custom`). The Haven Bed is blocked for South
Korea in `NOT_IN = { KR: ["bed"] }` — the checkout button disables while that line is in the cart.

## Prices

Prices live in two places that must stay in step:

1. the **`CATALOG`** object at the top of the `<script>` block — what the cart and PayPal use;
2. the **static card markup** — what the page shows, and what the variant `<select>` updates.

Both come from the same table, so a price change is a two-line edit per SKU plus its
`<option>`. The rule in force (set 2026-12-03) is a **15–20% net margin** on every variant
(net = retail × 0.971 − $0.30 PayPal − landed cost). Today the spread is 15.6–19.4%, with
Stillwater Fountain (13.1%) and SteamGroom white (14.4%) held at the owner's request after CJ's
2026-12-07 freight rise.

## Files

| Path | What it is |
|---|---|
| `index.html` | the whole storefront — copy, sections, one `<style>` block, one IIFE |
| `assets/` | 47 supplier product photos + `hero-desktop.jpg` / `hero-mobile.jpg` |
| `.nojekyll` | serve files as-is, no Jekyll pass |
| `google-merchant-feed.txt` | Google Merchant Center feed (HearthPaws), fetched daily — **do not delete or move** |
| `desklab-feed.txt` | Google Merchant Center feed (DeskLab), fetched daily — **do not delete or move** |

## Editing

- **Source of truth:** `/workspace/work/hearthpaws-site-build/build_site.py` regenerates this
  `index.html` (`CATALOG` table → static cards + JS cart catalogue). Build with
  `python3 build_site.py`; it writes into `work/hearthpaws-main-site/` by default
  (`SITE_URL`, `OUT_DIR` env vars override the URL / output folder).
- **Cart storage:** `localStorage` key `hearthpaws-cart-v5` (bump it whenever the SKU list changes).
- **Country choice:** `hearthpaws-country-v2`.
- **Free-shipping threshold:** `var FREE_SHIP = 50;` · **flat rate:** `var SHIP_FEE = 4.95;`
- **Contact address on the page:** `chaeminleeandrew@gmail.com` (the inbox the owner actually reads).
- **Analytics:** GoatCounter (`hearthpaws.goatcounter.com`), cookie-free, no personal data.

## Page map

| Section | Anchor | What it holds |
|---|---|---|
| Notice bar + header | — | orange marquee, transparent over the hero, solid on scroll |
| Hero | `#top` | headline, "Shop Best Sellers" / "Shop by Category" |
| Welcome | — | one-stop-store intro and the three shipping facts |
| Shop By Categories | `#categories` | 4 photo cards that filter the catalogue |
| Our Best Sellers | `#shop` | 45 cards, 8 shown first, chips, "View all products" |
| 100% Quality | `#quality` | support promise + The Haven Bed add-to-cart card |
| Pets Toys & Accessories | `#toys` | 30 cards, 8 shown first |
| Grooming & Hydration | `#grooming` | 11 cards, 8 shown first |
| Marquee | — | "Trusted care for your furry companions" |
| Reviews | `#reviews` | "Verified reviews — coming soon" |
| About / FAQs | `#about` `#faqs` | honest copy, 8 answers |
| Trust badges | `#service` | shipping, service, PayPal, all sales final |
| Footer | — | customer care, policies (modals), PayPal badge |

## Related

- **Old URL (redirects here):** <https://chaeminleeandrew-blip.github.io/Hearthpaws/>
- **Shopify store:** <https://hearthpaws.myshopify.com/> — same range and prices.
- The pre-2026-12-13 README (per-product landed-cost table for the earlier 44-product build) is in
  this repo's git history, in the commit before the migration commit.
- Publishing: commit to `main` and Pages rebuilds; check with
  `gh api repos/Hearthpaws/Hearthpaws.GitHub.io/pages/builds/latest`.

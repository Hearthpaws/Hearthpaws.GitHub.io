# HearthPaws — premium pet storefront

A single-file, dependency-free English storefront for a **premium pet dropshipping store** selling into the US, Canada, the UK, Japan, South Korea and Singapore.
Open `index.html` in any browser — no build step, no CDN, no third-party script.

- Brand: **HearthPaws** — "Premium comfort for the pets who wait for you."
- Palette: cream / moss green / clay. Type: system serif display + system sans body.
- Product photography: **real supplier photos** from the live CJdropshipping listings, downloaded to
  `assets/` (760 × 760 JPEG, ~40–100 KB each) so the cards show the item that actually ships.
  Decorative art (hero, cart thumb for filters) remains hand-written inline SVG.
- Cart: slide-out drawer with quantity controls, subtotal, free-shipping meter ($50 threshold),
  localStorage persistence (`hearthpaws-cart-v2`), keyboard/Escape close, focus return.

> **Live checkout:** the drawer's "Checkout with PayPal" button posts a PayPal Cart Upload form
> (`cmd=_cart`, `business=chaeminleeandrew@gmail.com`, USD, $4.95 flat handling under $50) to
> `paypal.com/cgi-bin/webscr`, with `?checkout=success` / `?checkout=cancel` return states.
> Each cart line's `item_number` is now the **CJdropshipping SKU**, so a paid order can be pasted or
> mapped straight into a CJ order without a lookup table.
> No customer reviews are shown — the reviews section says "Verified reviews — coming soon".

---

## 1. Product lineup — one supplier, forty-four products

**Every purchasable item is a CJdropshipping product.** Orders can be fulfilled end-to-end from a
single CJ account (`CJ6093490`, `chaeminleeandrew@gmail.com`) with no second supplier.

**2026-12-03 — the whole range re-priced to a 15–20% net margin (user instruction).** Every retail price
in the table below was raised so the net margin lands inside 15.0–20.0%; the actual spread is **15.6% to
19.4%**. Nothing else changed — same 44 products / 48 SKUs, same landed costs, same shipping, returns and
checkout rules. The thirty lines added on 2026-11-29 were originally priced at the old ≤10% ceiling and
are included in this raise.

**Pricing rule in force (2026-12-03, user instruction): net margin must be 15–20% on every variant.**
Net = retail × 0.971 − 0.30 (PayPal 2.9% + $0.30) − landed cost, and Net ÷ retail must fall between 0.150
and 0.200. Each price is the whole- or half-dollar step that lands inside that band (quarter steps only
where no half-dollar step fit: Wander Bug $7.75, Rope Bone $8.25). Nothing may sell at a loss.

Landed cost = CJ item price **+ CJ shipping to a US address**, read from the live product page
("Total: $…", ship-to US, cheapest available method) on **2026-11-27** for every line below — the
whole table was re-measured that day, and several landed costs had moved since the 2026-11-22 figures
(CJ posted shipping-price adjustments on 23, 24 and 25 Nov).

| # | Product (store name) | CJ SKU | CJ item | CJ ship to US | Landed | Retail | Net after fees | Net margin |
|---|---|---|---|---|---|---|---|---|
| 1 | **The Haven Bed** — Medium 20 in (50 cm) | `CJJJCWMY01390-Grey50cm` | $5.61 | $19.60 | **$25.21** | $32 | $5.56 | 17.4% |
| 1 | **The Haven Bed** — Large 26 in (65 cm) | `CJJJCWMY01390-Grey 65cm` | $6.08 | $24.86 | **$30.94** | $39 | $6.63 | 17.0% |
| 2 | **SteamGroom 3-in-1** — Ceramic white | `CJYD207827101AZ` | $3.86 | $8.58 | **$12.44** | $16 | $2.80 | 17.5% |
| 2 | **SteamGroom 3-in-1** — Blush pink | `CJYD207827102BY` | $3.86 | $7.25 | **$11.11** | $14 | $2.18 | 15.6% |
| 3 | **Stillwater Fountain** — Circulation 2 L | `CJMY174605320TG` | $13.16 | $17.12 | **$30.28** | $38 | $6.32 | 16.6% |
| 3 | **Stillwater Fountain** — Motion-sense 2 L | `CJMY174605325YB` | $16.92 | $17.86 | **$34.78** | $44 | $7.64 | 17.4% |
| 4 | **The Pulse Tail** — Magic Tail red | `CJMY212708201AZ` | $0.95 | $5.16 | **$6.11** | $8 | $1.36 | 17.0% |
| 5 | **Trailhead Harness & Lead** — L, blue/mustard | `CJSB217533304DW` | $2.13 | $7.10 | **$9.23** | $12 | $2.12 | 17.7% |
| 6 | **Stillwater Maze Bowl** — slow feeder, green | `CJGY174846501AZ` | $1.29 | $8.80 | **$10.09** | $13 | $2.23 | 17.2% |
| 7 | **Fish Lick Mat** — teal silicone | `CJGY189089701AZ` | $7.98 | ≈$3.00 | **$10.98** | $14 | $2.31 | 16.5% |
| 8 | **Tumble Treat** — treat tumbler, 200 g | `CJYD196344901AZ` | $2.39 | $7.17 | **$9.56** | $12.50 | $2.28 | 18.2% |
| 9 | **Lure Pod** — feather teaser, pink | `CJYD235480702BY` | $3.25 | $7.37 | **$10.62** | $14 | $2.67 | 19.1% |
| 10 | **Sisal Scratch Mat** — L, natural | `CJMY107357801AZ` | $8.05 | $14.81 | **$22.86** | $29 | $5.00 | 17.2% |
| 11 | **Litter Trap Mat** — grey, 46 × 60 cm | `CJJCWMY00030-46x60cm-Foldable gray` | $4.68 | $8.93 | **$13.61** | $17.50 | $3.08 | 17.6% |
| 12 | **Carry-Out Cat Bag** — L, blue | `CJMY112580406FU` | $6.30 | $11.49 | **$17.79** | $23 | $4.24 | 18.4% |
| 13 | **TrailSip Bottle** — 800 ml, blue-grey | `CJJT171012401AZ` | $3.99 | $10.52 | **$14.51** | $19 | $3.64 | 19.2% |
| 14 | **Knit Trio** — plush set of three | `CJWJWJMR00974-Set` | $3.37 | $7.46 | **$10.83** | $14 | $2.46 | 17.6% |
| + | **Fountain Filter Refill** (cotton set) | `CJMY174605312LO` | $2.94 | $5.81 | **$8.75** | $11.50 | $2.12 | 18.4% |

| 15 | **The Cloud Nest** — Apricot, 60 cm | `CJYD321660502BY` | $8.33 | $20.40 | **$28.73** | $36 | $5.93 | 16.5% |
| 16 | **Triangle Turntable** — Grey, 24 cm | `CJMY115147002BY` | $7.09 | $13.04 | **$20.13** | $26 | $4.82 | 18.5% |
| 17 | **Lumi Bear** — White | `CJMY100604201AZ` | $9.45 | $7.43 | **$16.88** | $22 | $4.18 | 19.0% |
| 18 | **Fairy Teaser** — Blue, 48 cm | `CJMY162277804DW` | $1.09 | $5.24 | **$6.33** | $8.50 | $1.62 | 19.1% |
| 19 | **Zip Tunnel** — Blue, 50 x 25 cm | `CJGY108996001AZ` | $1.51 | $10.66 | **$12.17** | $16 | $3.07 | 19.2% |
| 20 | **Wander Bug** — Green | `CJYZ108100714NM` | $0.96 | $4.88 | **$5.84** | $7.75 | $1.39 | 17.9% |
| 21 | **Treat Roller** — Red | `CJGY108275101AZ` | $0.70 | $6.32 | **$7.02** | $9 | $1.42 | 15.8% |
| 22 | **Peanut Squeak** — 14 x 8 cm | `CJGY122999101AZ` | $1.81 | $6.40 | **$8.21** | $10.50 | $1.69 | 16.1% |
| 23 | **Frog Friend** — Green frog | `CJYD247730302BY` | $1.84 | $6.96 | **$8.80** | $11.50 | $2.07 | 18.0% |
| 24 | **Croc Squeak** — Random colourway, 34 cm | `CJWJWJYZ01974-Random` | $2.10 | $7.17 | **$9.27** | $12 | $2.08 | 17.3% |
| 25 | **Cotton String Toy** — 1 pc | `CJCT262936401AZ` | $1.93 | $6.00 | **$7.93** | $10.50 | $1.97 | 18.7% |
| 26 | **Fold &amp; Go Bowl** — Mint green | `CJJJCWGY01325-Green` | $2.81 | $8.55 | **$11.36** | $15 | $2.90 | 19.4% |
| 27 | **Crate Bowl** — Porcelain bowl | `CJJJJTCF09089-Porcelain bowl` | $2.77 | $10.68 | **$13.45** | $17 | $2.76 | 16.2% |
| 28 | **Everyday Bowl** — Black | `CJJJCWMY01573-Black` | $1.43 | $8.64 | **$10.07** | $13 | $2.25 | 17.3% |
| 29 | **Mesh Walk Set** — Blue, L | `CJJJCWGY01769-Blue-Large` | $1.67 | $6.24 | **$7.91** | $10.50 | $1.99 | 18.9% |
| 30 | **Long Line** — Blue, 4.5 m | `CJGX108884301AZ` | $3.37 | $9.88 | **$13.25** | $17 | $2.96 | 17.4% |
| 31 | **Step-In Harness** — Black 2XL | `CJJT113861318RI` | $1.82 | $9.41 | **$11.23** | $14.50 | $2.55 | 17.6% |
| 32 | **Saddle Harness** — Black L | `CJJJCWGX00374-Black-L` | $3.03 | $9.76 | **$12.79** | $16.50 | $2.93 | 17.8% |
| 33 | **Two-Tone Lead** — Yellow &amp; grey L | `CJJJCWGY01401-Yellow and grey-L` | $2.80 | $5.93 | **$8.73** | $11.50 | $2.14 | 18.6% |
| 34 | **Two-Way Comb** — Gold, 16.5 cm | `CJJJCWGY03008-Gold` | $0.80 | $5.55 | **$6.35** | $8.50 | $1.60 | 18.9% |
| 35 | **Dry Towel** — 1 pc | `CJJT235166501AZ` | $2.63 | $6.08 | **$8.71** | $11.50 | $2.16 | 18.8% |
| 36 | **Vinyl Training Ball** — Green, 10 cm | `CJJJCWGY02282-Big ball green` | $7.35 | $10.19 | **$17.54** | $22 | $3.52 | 16.0% |
| 37 | **Rope Bone** — Blue, 15 cm | `CJJJCWGY01940-Blue` | $0.72 | $5.55 | **$6.27** | $8.25 | $1.44 | 17.5% |
| 38 | **Kitten Kit** — Style A, 16 pcs | `CJYZ102700201AZ` | $2.19 | $6.24 | **$8.43** | $11 | $1.95 | 17.7% |
| 39 | **Hollow Bell** — Small | `CJGY120853201AZ` | $0.96 | $6.71 | **$7.67** | $10 | $1.74 | 17.4% |
| 40 | **Balance Bar** — Balance car, black | `CJJJCWMY01481-Balance car black` | $1.90 | $7.25 | **$9.15** | $12 | $2.20 | 18.3% |
| 41 | **Reflective Collar** — Black L | `CJPC355693407GT` | $1.50 | $6.00 | **$7.50** | $10 | $1.91 | 19.1% |
| 42 | **Trail Bowl** — Green, L 19 cm | `CJJT116602701AZ` | $0.96 | $8.64 | **$9.60** | $12.50 | $2.24 | 17.9% |
| 43 | **Knit Pup** — Grey, 20 cm | `CJJJCWGY00118-default` | $0.84 | $6.16 | **$7.00** | $9 | $1.44 | 16.0% |
| 44 | **Paw Wash Cup** — Blue, L | `CJSP370510904DW` | $3.38 | $8.33 | **$11.71** | $15 | $2.55 | 17.0% |
\* PayPal 2.9% + $0.30 per transaction. **Ad spend is not included:** each order now leaves $1.36–$7.64
of net after PayPal and the landed cost (median ≈ $2.5), so there is a real but thin budget for paid
traffic — a $2–3 cost per purchase is the ceiling, not a daily ad budget to scale. Organic traffic
(Instagram, Pinterest, word of mouth) and bundles still carry the store.

**Price history.** **2026-12-03: every price raised into the 15–20% net band** — e.g. Haven Bed $28 → $32
and $35 → $39, SteamGroom $14 → $16 and $13 → $14, Stillwater $34 → $38 and $39 → $44, Pulse Tail $7 → $8,
Knit Trio $12 → $14, filter refill $10 → $11.50; the full set is in the table above.
2026-11-29: thirty new SKUs added, each at $7–$32 and 4.2–9.4% net at the prices of that day. 2026-11-27 morning: whole range cut to $49/$59, $49/$54, $24, $15 and a $16 refill
(the "aggressive entry band"). Same day: the user set a **10% net-margin ceiling**, so every price was
recomputed down again to $28/$35, $34/$39, $14/$13, $7 and a $10 refill, and ten new products were
added at the same rule. Any Instagram, Pinterest or email copy made before this second cut still
quotes the old numbers — do not reuse it.

### Watch-outs on the new lines

- **Fish Lick Mat — the $3.00 freight is estimated from the SKU weight (104 g) and the 3-pack rate
  shown on the same listing.** The single-colour SKU sits on the same 104 g body, so freight should
  not differ, but confirm it on the first order.
- **Sisal Scratch Mat ships in the supplier's "Random" colourway (natural oat tones).** Do not promise
  a shade in replies.
- **Carry-Out Cat Bag** has 40,000 factory units; the other cat-carrier candidate
  (`CJJJCWGY02426`, black/blue/grey, $9.67–$12.04) showed **0 US inventory on every size**, which is
  why it was not used.
- **Knit Trio** was the thinnest line before the raise (4.4% on a $12 set); at $14 it now sits at 17.6%.
  The thinnest lines today are **SteamGroom blush pink (15.6%)**, **Treat Roller (15.8%)** and **Vinyl
  Training Ball / Knit Pup (16.0%)** — a $0.50 freight move on any of them drops it under the 15% floor,
  so re-check those four first.
- The **Pulse Tail still ships to US street addresses only (no PO Boxes)** — the rule carries over.

### Sourcing notes — read before changing anything

- **CJ's US warehouse does not stock this category at these price points.** Filtering
  `Ship from: United States` for *dog bed*, *pet bed*, *pet water fountain* and *orthopedic pet bed*
  returned either unrelated US stock (collars, cat trees) or Amazon-style items at $44–$170 that leave
  no margin ($96 "luxury small dog bed", $170 pet sofa). The US-warehouse pet catalog is thin.
- So every SKU above ships **from China via CJ**: processing 1–4 days, delivery 4–9 days for the
  electronics and 5–11 days for the bed, tracked (`CJPacket Sensitive` / `LuWei Ordinary US`).
  That is still one supplier, one dashboard, one card — which is what the store needed — but the site
  no longer claims US-warehouse dispatch or 3–7 day delivery.
- **`CJGY1919307` (the old SteamGroom SKU) is dead** — a SKU search returns no product. It was replaced
  with `CJYD207827101AZ`, the same style of misting/UVC comb (30 ml tank, 3.7 V 300 mAh, three mist
  speeds, UVC on long press).
- **Wipes were removed.** There was no CJ equivalent that cleared $14 retail after freight, so the
  add-on strip now carries only the fountain filter refill.
- Inventory is factory-held (`CJ: 0, Factory: 12 000+`) on every SKU. Nothing is pre-bought, so there
  is no stock risk — but also no head start: a big spike in orders depends on the factory's stock.
- Prices move. Re-check each product page before an ad push; the `landed` values in `CATALOG` are
  documentation, not used by checkout maths.

### What each product actually is (copy must match these)

**1. The Haven Bed — plush cave bed, "crystal velvet", gentleman grey**
- Deep rounded cave, long-pile faux fur outside, plush lining, PP cotton fill; the rim is high enough
  for a cat or small dog to tuck its chin over.
- Sizes 20 in (50 cm) and 26 in (65 cm) across. It is a **cat / small-to-medium dog** bed — not the
  orthopedic memory-foam bed for large breeds the first draft of this page described.
- Do **not** claim machine-washable covers, non-slip bases, foam density or "orthopedic support" —
  none are in the supplier description, which lists only "1 × pet bed".
- Watch-outs: it ships compressed and needs a day to loft; returns are dominated by size, so the size
  guidance in the FAQ matters more than the pictures.

**2. SteamGroom 3-in-1 — mist brush with UVC**
- 30 ml water tank sprays a fine mist ahead of the needles (three speeds), UVC light on a long press,
  head clicks out for cleaning, DC 5 V/1 A charging (~150 min), 3.7 V 300 mAh battery.
- Packing list is **the comb only** — no cable, no charger, no oil. Say "USB charging" only if you
  confirm a cable is included; the listing does not.
- Watch-outs: battery items run 4–8% defect rates; buy a sample and test ten charge cycles before ads.
  Keep "quiet" claims modest.

**3. Stillwater Fountain — 2 L stainless fountain**
- 304 stainless top, clear 2 L tank, ultra-quiet pump, US plug adapter; ships with one filter element
  and two cotton pads. Motion-sense version adds the proximity sensor.
- **Corded, not cordless.** No battery, no 4,000 mAh, no dry-run protection claim — those were in the
  old copy and are gone.
- Repeat purchase: the cotton filter set (`CJMY174605312LO`), sold as the add-on.

---

**4. The Pulse Tail — motion-woken rolling cat ball, "Magic Tail" red**
- A 68 g PC ball on a clear base with a soft silicone tail; it rolls and swings the tail on its own
  and wakes on touch. Three modes (**fast / slow / touch-wake**), an optional bird-chirp sound that
  can be muted, auto-rest after 5 minutes, and it wakes again every 2 hours.
- Works on hard floors and low-pile rugs — **thick carpet stops it**; say so rather than widening the
  claim.
- Built-in battery ("battery contains" on the listing). The supplier does **not** state the charging
  method, so do not write "USB rechargeable" or give a charge time until a sample confirms it.
- **Shipping restriction: US street addresses only — no PO Boxes.** The supplier's listing says the
  carrier cannot deliver this SKU to a PO Box. That restriction is on the product card and in a
  dedicated FAQ entry; keep both if the card is copied elsewhere.
- Only one live variant (Magic Tail red), so the card shows a static `Colour — Magic Tail · red` line
  instead of a one-option `<select>`; `data-add="pulse"` falls back to the first catalog variant.
- Watch-outs: a moving battery toy is the most likely thing in the range to arrive dead or noisy —
  buy a sample, run ten cycles, and keep "quiet" claims modest. Repeat the PO-Box rule in any reply
  to a customer who gives a PO Box address.

**5. Trailhead Harness & Lead — nylon step-in harness with lead**
- Padded nylon, single quick-release buckle, adjustable at chest and neck, metal D-ring between the
  shoulders, lined lead handle. Sold in **L, blue & mustard** (`CJSB217533304DW`), 220 g, box
  300 × 300 × 50 mm.
- The supplier's own listing copy is thin (no reflective claim in the description — the title says
  "reflective", the photos do not show it). **Do not claim reflective stitching** unless a sample
  shows it.

**6. Stillwater Maze Bowl — PP slow feeder**
- Fish-shaped PP bowl with raised ridges and channels, three colours, 170 g, 230 × 230 × 50 mm.
- Sold in green. Food-safe PP per the listing; no dishwasher claim on the page, so none in the store.

**7. Fish Lick Mat — silicone enrichment mat**
- Fish-shaped silicone mat with shallow wavy grooves, three colours, 104 g.
- The listing says "silicone" and nothing about a suction base or freezer use — neither claim is on
  the card.

**8. Tumble Treat — treat-dispensing tumbler**
- Nylon ends + ABS clear centre, 200 g, openings that twist wider or narrower, three sizes
  (96 × 160 × 96 / 120 × 180 × 100 / 300 × 200 × 100 mm). Sold in Large.
- 4,429 lists, 20 reviews, no disputes.

**9. Lure Pod — rechargeable feather teaser + laser**
- ABS, 240 g, 145 × 145 × 92 mm, **USB charging**, replaceable feather wand clipped to a swinging
  arm, laser dot, automatic obstacle avoidance. Two colourways; sold in cherry blossom pink.
- Battery item: buy a sample and check it holds a charge before pushing it in ads.

**10. Sisal Scratch Mat — natural sisal**
- Tight-woven natural sisal on a stitched border, sizes S/M/L/XL, **supplier default colour "Random"
  (natural oat tones)**. Sold in L (706 g).
- Doubles as a wrap: the listing shows it rolled around table and chair legs and fixed there.

**11. Litter Trap Mat — two-layer EVA**
- Honeycomb EVA top that traps litter, waterproof layer underneath, foldable, 339 g.
- Sizes 46 × 60 cm and 55 × 70 cm, black or grey; sold in **grey, 46 × 60 cm, foldable**. The listing
  also sells 2- and 3-packs — those are separate SKUs, not variants of this one.

**12. Carry-Out Cat Bag — soft carrier**
- Oxford cloth shell, nylon mesh on three sides, flat base, zip pocket, webbing handles.
- Sizes S (39 × 17 × 27 cm) and L (44 × 17 × 29 cm), 570 g, grey / light red / blue; sold in
  **blue, L**. 36 reviews.

**13. TrailSip Bottle — 800 ml bottle + trough**
- Food-grade plastic (ABS/HDPE per listing), folding trough, one-press water release with a lock
  button, silicone seal, 210 g, 9 × 9 × 24 cm. Sold in blue-grey.

**14. Knit Trio — three knitted plush squeaky toys**
- Elephant + monkey + poodle, knitted plush with a squeaker in each body, set 226 g (60–94 g each),
  box 280 × 220 × 50 mm.
- **The CJ title still says "squeaky duck"** while the options are elephant, monkey and poodle — the
  store copy was rewritten around the actual animals. Do not copy the CJ title.

### The 2026-11-29 additions — what each one is

Read off each CJ listing on 2026-11-29. Weight is the SKU weight CJ quotes; "box" is the supplier's
package size. Nothing below claims a feature the listing does not state.

- **The Cloud Nest** (`CJYD321660502BY`, 950 g) — round plush bed, 60 cm seat, six colourways (sold in
  apricot), PP-cotton fill, ships compressed. The listing says hand wash only, and the card repeats it.
  The photo is the supplier's own shot of the apricot bed (it carries their headline text on the image); the grey studio shot in the same gallery is a different colourway and was not used.
- **Triangle Turntable** (`CJMY115147002BY`, 666 g) — ABS triangle base, ball on top, feather that
  sweeps as it rolls; sounding toy. CJ labels the option "Blue" while the description says grey/green
  and the photo shows the grey unit; the card says grey to match the photo.
- **Lumi Bear** (`CJMY100604201AZ`, 245 g) — bear-shaped laser, 5 angles, 2 speeds, 15 min on / 1.5 h
  rest, 4×AA **or** USB. **Batteries are not in the box.**
- **Fairy Teaser** (`CJMY162277804DW`, 28 g) — 48 cm feather wand with a bell; four colourways.
- **Zip Tunnel** (`CJGY108996001AZ`, 132 g) — 50 × 25 cm collapsible polyester tunnel; the 132 g SKU
  still quotes $10.66 freight because CJ treats it as oversize.
- **Wander Bug** (`CJYZ108100714NM`, 29 g) — 4.5 cm plastic bug with button cells fitted; fourteen
  colour codes in the same listing, the card sells the green one photographed.
- **Hollow Bell** (`CJGY120853201AZ`, 170 g) — hollow plastic ball with a bell, no battery.
- **Balance Bar** (`CJJJCWMY01481-Balance car black`, 230 g) — weight-driven balance/turntable toy, no
  battery; twelve styles in the listing, black balance car sold.
- **Kitten Kit** (`CJYZ102700201AZ`, 140 g) — 16-piece mixed cat toy set, style A.
- **Treat Roller** (`CJGY108275101AZ`, 145 g) — rubber treat ball. The listing carries a title and no
  spec sheet, so the card promises only what a treat ball does.
- **Peanut Squeak** (`CJGY122999101AZ`, 150 g) — TPR peanut 14 × 8 cm with a squeaker.
- **Frog Friend** (`CJYD247730302BY`, 212 g) — plush frog with roped limbs and a built-in squeaker.
- **Croc Squeak** (`CJWJWJYZ01974-Random`, 200 g) — 34 cm crocodile plush; **colourway ships at
  random** (grey / brown / dark green) and the card says so.
- **Cotton String Toy** (`CJCT262936401AZ`, 100 g) — knotted regenerated-cotton toy, 1 pc.
- **Vinyl Training Ball** (`CJJJCWGY02282-Big ball green`, 420 g) — 10 cm vinyl treat ball, 4 colours.
- **Rope Bone** (`CJJJCWGY01940-Blue`, 70 g) — cotton-rope bone, about 15 cm, 5 colours.
- **Knit Pup** (`CJJJCWGY00118-default`, 135 g) — knitted cloth dog toy; the listing is a title with no
  spec sheet, so the card stays generic.
- **Fold & Go Bowl** (`CJJJCWGY01325-Green`, 314 g) — silicone double bowl in a folding frame, 39 × 23.5
  cm open, 24 × 5 cm folded, with a storage bag.
- **Crate Bowl** (`CJJJJTCF09089-Porcelain bowl`, 520 g) — pine wall/crate bracket with a lift-out
  porcelain bowl (stainless is the other option in the same listing).
- **Everyday Bowl** (`CJJJCWMY01573-Black`, 320 g) — melamine, non-slip base, dishwasher safe, 4 colours.
- **Trail Bowl** (`CJJT116602701AZ`, 320 g) — collapsible PP + TPR bowl, 19 / 15 / 12 cm sizes; the card
  sells the 19 cm.
- **Mesh Walk Set** (`CJJJCWGY01769-Blue-Large`, 140 g) — padded mesh collar + round lead with foam
  handle, bust 35–50 cm, lead 1.2 m, sized 4–10 kg.
- **Long Line** (`CJGX108884301AZ`, 470 g) — 4.5 m × 1.2 cm nylon training line, **not retractable**.
- **Step-In Harness** (`CJJT113861318RI`, 370 g) — polyester step-in harness, XS–XXL, seven colours. The
  supplier title says "reflective" but the description does not, so the card does not claim it.
- **Saddle Harness** (`CJJJCWGX00374-Black-L`, 462 g) — mesh-over-sponge saddle chest harness, safety
  buckle, XS–XL, three colours.
- **Two-Tone Lead** (`CJJJCWGY01401-Yellow and grey-L`, 120 g) — plain polyester lead, XS–XL.
- **Reflective Collar** (`CJPC355693407GT`, 100 g) — nylon collar with reflective thread, padded under
  the buckle, rust-resistant clip, S–XL. Reflective only **when light hits it** — the card says that.
- **Two-Way Comb** (`CJJJCWGY03008-Gold`, 70 g) — stainless sparse + dense comb, 16.5 cm.
- **Dry Towel** (`CJJT235166501AZ`, 129 g) — 85% polyester / 15% nylon drying towel, 1 pc.
- **Paw Wash Cup** (`CJSP370510904DW`, 300 g) — 9 × 11 cm silicone-bristle paw washer with lanyard, for
  paws up to 2 in; S and L sizes, three colours.

**Not used, and why.** `CJJJCWMY01030` (hex tilted bowl) and `CJPC35569340…` collar siblings were dropped
after the supplier photo turned out to show a different colour/style than the SKU sold; the 1,686 g
folding bowl (`CJGY117145601AZ`) and the 1,020 g double bowl (`CJJJCWMY01009`) were dropped because CJ
freight ($29.42 / $18.72) left no honest retail price. A 6-colour "double bowl rack" (`1361232385315835904`)
was also dropped: $39.20 freight on the large size.

## 2. Shipping destinations (measured 2026-11-27)

**Rule in force (user instruction, 2026-11-27):** a country is open only if CJ's freight to it is the
same or lower than CJ's freight to the US for the same SKU — so no order can land above the landed
cost the prices were built on.

**Method.** CJdropshipping live product page → *Ship to* country → the cheapest available method and
the "Shipping Cost" it shows (a DDU customs duty / clearance fee, where the quote adds one, is included).
Quoted at three weights for each candidate country — the lightest line (Pulse Tail, 68 g), a mid line
(Sisal Scratch Mat L, 777 g) and the heaviest/bulkiest (Haven Bed L, 1,402 g). US figures re-confirmed
on the same pages and match the table in §1.

| Country | 68 g — US $5.16 | 777 g — US $14.81 | 1402 g — US $24.86 | Verdict |
|---|---|---|---|---|
| **United Kingdom** | $3.79 | $12.06 | $19.36 | **open** (0.73–0.81 × US) |
| **Canada** | $4.29 | $13.17 | $20.66 | **open** (0.83–0.89 × US) |
| **Japan** | $3.81 | — | $9.47 | **open** |
| **South Korea** | $2.55 | — | $6.40 | **open — except the Haven Bed** |
| **Singapore** | $2.92 | $6.42 | $9.78 | **open** |
| Australia | $5.67 | — | $20.77 | closed — Pulse Tail is above the US quote |
| Germany | $5.73 | — | — | closed — Pulse Tail above US; quote also adds customs duty + clearance |
| France | $6.12 | — | $22.63 | closed — Pulse Tail above US; 12–20 days, customs duty + clearance added |

- **Transit seen on the quotes:** UK 4–9 days (CJPacket Ordinary), Canada 4–15 (JYSP Sensitive / Ordinary),
  Japan 4–5 (Ordinary), Singapore 5–10 (Asia Liquid / Eub), South Korea 8–12 (Eub) but **12–50 days for the
  bed** on the heavy line. US 4–9.
- **Haven Bed blocked in South Korea (user instruction, 2026-11-27).** CJ's cheapest method for the 1,402 g
  Haven Bed to KR (CJPacket Eub) quotes **12–50 days**, so the bed is not sold to South Korea even though the
  country is otherwise open. Implemented in `index.html` as `NOT_IN = { KR: ["bed"] }`: the bed card carries a
  "Ships to US, CA, UK, JP & SG · Not available in South Korea" note, the bag marks the bed line and disables
  *Checkout with PayPal* with an explanatory notice whenever *Deliver to* is South Korea, and the two shipping
  FAQ answers say the same. Every other product still ships to all six countries.
- **Middle weights are interpolated, not individually quoted.** The three measured points per country sit
  in the same narrow band below the US rate, and the site's prices carry 15–20 % net margin ($1.36–$7.64
  of net per order), so the band is the buffer. Re-quote the exact SKU in CJ before the first order to any new country; the CJ freight tables
  are visible at checkout before payment without placing an order.
- **Customs:** the UK, Canada and Japan quotes show no CJ customs fee line; Singapore quotes carry CJ's DDU
  notice (buyer pays any duty on inspection, <10 % of parcels). Nothing is collected at checkout for duty.
- **Tax registration is not handled:** selling to UK consumers (VAT on consignments ≤ £135) or EU consumers
  (IOSS) creates obligations the store does not yet meet — one reason the EU stays closed. Canada's GST/HST
  registration for non-resident sellers applies above a small threshold. The store is a US-first shop with
  five extra destinations and no tax registration in any of them yet.
- **Checkout guard:** the drawer has a *Deliver to* select listing only these six countries; the chosen
  code is sent to PayPal in the `custom` field ("Ship to CA (Canada)") so the order mail says where it goes.
  PayPal's Cart Upload cannot restrict the buyer's address by itself — the select is a prompt, not a lock.
  Country-level product rules (today: no Haven Bed to KR) are enforced in the drawer by disabling the
  checkout button and refusing to build the form while a blocked line is in the bag — a nudge, not a server
  check, so an order that arrives anyway with a KR address and a bed is a support case, not a bug in PayPal.

## 3. Where to source

| Supplier | Use it for | Notes |
|---|---|---|
| **CJdropshipping** (`CJ6093490`) | **Everything on the store** | One account, one saved card (`mastercard 2526`), tracked shipping, 1–4 day processing. Product pages show live inventory and freight to the US. |
| CJ US warehouse | — | Checked and rejected for these categories (see above). Worth re-checking quarterly — US stock would cut 5–7 days off delivery. |

Rule of thumb: forty-four hero SKUs plus one refill, and **every retail price carries a 15–20% net
margin** (today 15.6–19.4%). When CJ moves freight or item price, re-check the landed cost before
anything else: a $0.50 freight increase costs roughly 1.5–2 points of margin on a $10–$15 line, so the
four thinnest lines (SteamGroom pink, Treat Roller, Vinyl Training Ball, Knit Pup) go under the floor
first and must be re-priced upward, never left below 15%.

---

## 4. Operating the store

1. **Order watch** — a scheduled action polls `chaeminleeandrew@gmail.com` for PayPal order mail every
   15 minutes; a real order triggers a fulfilment hand-off.
2. **Fulfilling an order** — PayPal order → cart lines carry the CJ SKU in `item_number` → create the
   order in CJ (`Orders → Store Orders`, or paste the SKU into the cart) → pay with the saved card →
   the tracking number goes back to the customer's PayPal email.
3. **Payment path** — PayPal Cart Upload to `chaeminleeandrew@gmail.com`. Confirm the account can
   receive business payments (a Personal account cannot) with one small live order.
4. **Reviews** — none shown until real orders ship; publish only verified purchases (FTC).
5. **Legal & tax** — real shipping/returns pages, state sales-tax registration, a business entity, and
   only claims that can be substantiated. Delivery estimates on the page (1–4 days dispatch, 4–9 days
   in transit) must stay in line with what CJ actually does.
6. **Publish** — the store lives at `Hearthpaws/hearthpaws.github.io` (GitHub org Pages), served
   straight from `main` → <https://hearthpaws.github.io/>:
   ```
   git add -A && git commit -m "…"
   git push origin main
   ```
   One branch is enough here: for a repo named `<org>.github.io`, Pages publishes `main` /(root) on
   every push. The old address (`chaeminleeandrew-blip/Hearthpaws`) is kept only as a redirect to
   the new one — edit the store here, not there.
7. **Measure** — add analytics (GA4 or Plausible) and a Meta/TikTok pixel before the first ad. Track
   add-to-cart rate (target 8–12%) and checkout start (target 40%+ of carts).

---

## 5. Editing the page

Everything lives in `index.html`.

- **Prices / variants / names / SKUs:** the `CATALOG` object at the top of the `<script>` block. Card
  price markup is static HTML — update both when a price changes.
- **Free-shipping threshold:** `var FREE_SHIP = 50;`
- **Handling fee under $50:** `var SHIP_FEE = 4.95;`
- **Cart storage key:** `hearthpaws-cart-v3` (bump it whenever the SKU list changes, so stale carts
  holding retired items are dropped).
- **Delivery countries:** the `<select id="shipCountry">` in the drawer plus the `SHIPS_TO` map and
  `COUNTRY_KEY` (`hearthpaws-country`). Add a country there and in §2 only after CJ quotes the whole
  range at or below the US rate; the checkout sends the code to PayPal as `custom`.
- **Images:** one 760 × 760 supplier photo per product in `assets/` — `haven-bed`, `steamgroom`,
  `fountain-life`, `pulse-tail` (cards) plus `harness`, `slow-feeder`, `lick-mat`, `treat-tumbler`,
  `lure-teaser`, `scratch-board`, `litter-mat`, `carrier`, `travel-bottle`, `plush-trio`;
  `fountain-product.jpg` is the cart thumb for the fountain. The 2026-11-29 batch:
  `round-bed`, `tri-turntable`, `laser-bear`, `fairy-teaser`, `cat-tunnel`, `ladybug`, `bell-ball`,
  `balance-toy`, `cat-toy-set`, `feeder-ball`, `peanut-toy`, `frog-plush`, `croc-plush`, `knot-rope`,
  `vinyl-ball`, `knot-bone`, `knit-dog-toy`, `fold-bowl`, `crate-bowl`, `melamine-bowl`, `travel-bowl`,
  `collar-lead`, `long-line`, `stepin-harness`, `saddle-harness`, `two-tone-lead`, `reflect-collar`,
  `steel-comb`, `dry-towel`, `paw-cup`. Every one is the supplier's own shot of
  the SKU that ships (see the source URLs in the commit message). Replace, never retouch into a
  different colourway.
- **Colours / type:** CSS custom properties in `:root`.
- **Illustrations:** the hero SVG and the filters cart thumbnail are still inline SVG.

Tested in Chromium at 390 px, 768 px and 1440 px: no console errors, no horizontal overflow, cart
maths correct across variants, quantities, removal, empty state and reload persistence.

Live: <https://hearthpaws.github.io/>

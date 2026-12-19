#!/usr/bin/env python3
"""Rebuild the AEO/GEO block of the HearthPaws GitHub Pages storefront.

Generates, from the page itself (so nothing can drift from what a visitor reads):
  * the JSON-LD @graph in <head>  (Organization, WebSite, FAQPage, ItemList/Product)
  * llms.txt
  * robots.txt
  * sitemap.xml

Sources of truth: var CATALOG in index.html (names, variants, prices, images),
the visible #faqs list in index.html (FAQ text), and google-merchant-feed.txt
(buy links + the one product whose card has no photo). Nothing is invented.
"""
import csv, html, json, re, os, sys

SITE = "https://hearthpaws.github.io/"
SHOP = "https://hearthpaws.myshopify.com/"
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # repo root
TODAY = "2026-12-19"

CATS = {
    "rest":  "Bedding & Furniture",
    "play":  "Toys & Entertainment",
    "groom": "Grooming",
    "feed":  "Bowls & Feeders",
    "walk":  "Walk & Travel",
}

src = open(os.path.join(HERE, "index.html"), encoding="utf-8").read()


def guides_manifest():
    """Read guides/guides.json (written by tools/build_guides.py) if present."""
    path = os.path.join(HERE, "guides", "guides.json")
    if not os.path.exists(path):
        return []
    return json.load(open(path, encoding="utf-8")).get("guides", [])


def catalog():
    i = src.find("var CATALOG = ")
    j = src.find("{", i)
    depth = 0
    for k in range(j, len(src)):
        if src[k] == "{":
            depth += 1
        elif src[k] == "}":
            depth -= 1
            if depth == 0:
                end = k + 1
                break
    return json.loads(src[j:end])


def plain(fragment):
    txt = re.sub(r"<[^>]+>", "", fragment)
    return re.sub(r"\s+", " ", html.unescape(txt)).strip()


def faqs():
    start = src.find('<div class="faq-list">')
    end = src.find("<!-- ===================== trust", start)
    block = src[start:end]
    out = []
    for m in re.finditer(
        r'<button class="faq-q" type="button" aria-expanded="false">(.*?)<span class="sign"'
        r'.*?<div class="faq-a"><div><p>(.*?)</p></div></div>',
        block,
        re.S,
    ):
        out.append((plain(m.group(1)), plain(m.group(2))))
    return out


def feed_index():
    """product name -> {'link':..., 'image':...} from the Merchant Center feed."""
    idx = {}
    with open(os.path.join(HERE, "google-merchant-feed.txt"), encoding="utf-8") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            title = html.unescape(row["title"])
            base = title.split(" — ")[0].strip()
            slot = idx.setdefault(base, {"link": row["link"].split("?")[0], "image": row["image_link"]})
            slot.setdefault("link", row["link"].split("?")[0])
    return idx


def money(v):
    return f"{v:.2f}"


def build_products(cat, feed):
    items = []
    for pid, p in cat.items():
        name = plain(p["name"])
        img = f"{SITE}assets/{p['img']}" if p["img"] else feed.get(name, {}).get("image", "")
        variants = p["variants"]
        url = feed.get(name, {}).get("link", "")
        prices = sorted(v["price"] for v in variants)
        offer = {
            "@type": "Offer",
            "price": money(prices[0]),
            "priceCurrency": "USD",
            "availability": "https://schema.org/InStock",
            "itemCondition": "https://schema.org/NewCondition",
            "seller": {"@id": SITE + "#organization"},
        }
        if len(prices) > 1:
            offer = {
                "@type": "AggregateOffer",
                "lowPrice": money(prices[0]),
                "highPrice": money(prices[-1]),
                "offerCount": len(prices),
                "priceCurrency": "USD",
                "availability": "https://schema.org/InStock",
                "seller": {"@id": SITE + "#organization"},
            }
        if url:
            offer["url"] = url
        product = {
            "@type": "Product",
            "name": name,
            "brand": {"@type": "Brand", "name": "HearthPaws"},
            "category": CATS[p["cat"]],
            "offers": offer,
        }
        if img:
            product["image"] = img
        if len(prices) > 1:
            product["sku"] = ", ".join(v["sku"] for v in variants)
            product["description"] = " / ".join(f"{plain(v['label'])} — ${money(v['price'])}" for v in variants)
        elif variants[0].get("sku"):
            product["sku"] = variants[0]["sku"]
            product["description"] = plain(variants[0]["label"])
        items.append({"@type": "ListItem", "position": len(items) + 1, "item": product})
    return items


def jsonld(cat, product_items, faq_pairs, guides=None):
    graph = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Organization",
                "@id": SITE + "#organization",
                "name": "HearthPaws",
                "alternateName": "HearthPaws Pet Supplies",
                "url": SITE,
                "logo": {
                    "@type": "ImageObject",
                    "url": SITE + "assets/hero-desktop.jpg",
                    "width": 1920,
                    "height": 900,
                },
                "image": SITE + "assets/hero-desktop.jpg",
                "email": "chaeminleeandrew@gmail.com",
                "slogan": "Premium comfort for the pets who wait for you.",
                "description": (
                    "HearthPaws is a small online pet supplies store selling 95 products "
                    "(98 SKUs) for cats and dogs: plush beds, pet fountains and bowls, "
                    "grooming tools, walking gear and interactive toys. Orders ship tracked "
                    "from the fulfilment partner in 1-4 business days; shipping is free over "
                    "$50 and a flat $4.95 below that. Payment is PayPal Checkout. All sales "
                    "are final - no returns or refunds."
                ),
                "currenciesAccepted": "USD",
                "paymentAccepted": "PayPal",
                "areaServed": [
                    {"@type": "Country", "name": "United States"},
                    {"@type": "Country", "name": "Canada"},
                    {"@type": "Country", "name": "United Kingdom"},
                    {"@type": "Country", "name": "Japan"},
                    {"@type": "Country", "name": "Australia"},
                    {"@type": "Country", "name": "Singapore"},
                    {"@type": "Country", "name": "South Korea"},
                ],
                "contactPoint": {
                    "@type": "ContactPoint",
                    "contactType": "customer support",
                    "email": "chaeminleeandrew@gmail.com",
                    "availableLanguage": ["English", "Korean"],
                    "areaServed": "US",
                },
                "sameAs": [
                    "https://www.instagram.com/hearth_paws/",
                    "https://www.facebook.com/hearthpaws",
                    SHOP,
                ],
                "hasMerchantReturnPolicy": {
                    "@type": "MerchantReturnPolicy",
                    "applicableCountry": ["US", "CA", "GB", "JP", "AU", "SG", "KR"],
                    "returnPolicyCategory": "https://schema.org/MerchantReturnNotPermitted",
                    "description": "All sales are final. HearthPaws does not accept returns, exchanges or refunds once an order is placed.",
                },
            },
            {
                "@type": "WebSite",
                "@id": SITE + "#website",
                "name": "HearthPaws",
                "url": SITE,
                "inLanguage": "en",
                "publisher": {"@id": SITE + "#organization"},
            },
            {
                "@type": "FAQPage",
                "@id": SITE + "#faq",
                "url": SITE + "#faqs",
                "inLanguage": "en",
                "isPartOf": {"@id": SITE + "#website"},
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a},
                    }
                    for q, a in faq_pairs
                ],
            },
            {
                "@type": "ItemList",
                "@id": SITE + "#catalogue",
                "name": "HearthPaws product catalogue",
                "description": "All 95 HearthPaws products for cats and dogs, in US dollars.",
                "numberOfItems": len(product_items),
                "itemListOrder": "https://schema.org/ItemListUnordered",
                "itemListElement": product_items,
            },
        ],
    }
    if guides:
        graph["@graph"].append({
            "@type": "ItemList",
            "@id": SITE + "#guides",
            "name": "HearthPaws Pet Care Q&A Guides",
            "description": (
                "Question-led pet care guides for cat and dog owners: a direct answer "
                "first, then the detail and links to HearthPaws products that help."
            ),
            "numberOfItems": len(guides),
            "itemListOrder": "https://schema.org/ItemListOrderAscending",
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": i + 1,
                    "item": {
                        "@type": "Article",
                        "name": g["title"],
                        "url": g["url"],
                        "description": g["meta_description"],
                        "image": SITE + "assets/" + g["hero_img"],
                    },
                }
                for i, g in enumerate(guides)
            ],
        })
    return json.dumps(graph, ensure_ascii=False, separators=(",", ":"))


def llms_txt(cat, faq_pairs, feed, guides=None):
    by_cat = {}
    for pid, p in cat.items():
        by_cat.setdefault(p["cat"], []).append(p)

    lines = []
    a = lines.append
    a("# HearthPaws")
    a("")
    a("> HearthPaws is a small online pet supplies store for cats and dogs: 95 products")
    a("> (98 SKUs) covering plush beds, pet fountains, bowls and slow feeders, grooming")
    a("> tools, walking gear and interactive toys. Prices are in US dollars. Shipping is")
    a("> free on orders of $50.00 and over and a flat $4.95 below that, tracked, from a")
    a("> fulfilment partner in China that dispatches in 1-4 business days. Payment is")
    a("> PayPal Checkout. All sales are final: no returns, exchanges or refunds.")
    a("")
    a("Storefront: https://hearthpaws.github.io/")
    a("Shopify store (same range and prices): https://hearthpaws.myshopify.com/")
    a("Contact: chaeminleeandrew@gmail.com")
    a("Last updated: " + TODAY)
    a("")
    a("## Key facts")
    a("")
    a("- Brand: HearthPaws. Slogan: \"Premium comfort for the pets who wait for you.\"")
    a("- Range: 95 products, 98 SKUs, all shipped by the fulfilment partner CJdropshipping (CJ6093490).")
    a("- Made in: China. Products are sourced from the supplier's own listings; materials")
    a("  and measurements on each product card come from those listings.")
    a("- Prices: USD, every product between $7.75 and $46.00.")
    a("- Shipping cost: free at $50.00 and over; flat $4.95 below $50.00. Same rate to every country served.")
    a("- Dispatch: picked and packed in 1-4 business days; tracking emailed at dispatch.")
    a("- Delivery after dispatch: US, Canada, UK 4-9 days (The Haven Bed and The Pulse Tail")
    a("  up to 11); Japan 4-5 days; Singapore 5-10; Australia 7-15; South Korea 8-12 for")
    a("  small parcels. A general estimate of 7-15 business days covers every destination.")
    a("- Ships to: United States, Canada, United Kingdom, Japan, Australia, Singapore,")
    a("  South Korea. No other countries at this time.")
    a("- Restrictions: The Haven Bed is not sold to South Korea. The Pulse Tail cannot be")
    a("  delivered to a PO Box and needs a street address. The Shopify store publishes the")
    a("  stricter rule for itself: street addresses only, no PO boxes.")
    a("- Payment: PayPal Checkout only (PayPal balance, linked bank, or debit/credit card")
    a("  through PayPal). PayPal buyer protection applies. Card details never reach the site.")
    a("- Duties and taxes: the buyer's responsibility where a carrier collects them; nothing")
    a("  is collected at checkout.")
    a("- Returns: All sales final. No returns, exchanges or refunds once an order is placed.")
    a("- Reviews: none published yet. HearthPaws states that only verified customer reviews")
    a("  will be published, so no rating or review count exists to cite.")
    a("")
    if guides:
        a("## Pet Care Q&A Guides")
        a("")
        a("Practical, question-led guides for cat and dog owners. Each page opens with a direct")
        a("answer, then the detail, and links to the HearthPaws products that help. General")
        a("pet-care information, not veterinary advice.")
        a("")
        a(f"Guides hub: {SITE}guides/")
        a("")
        for g in guides:
            a(f"### {g['title']}")
            a(g["url"])
            a(g["meta_description"])
            a("Questions answered: " + " | ".join(g.get("all_questions", [])))
            a("")
    a("## Categories")
    a("")
    for code, label in CATS.items():
        n = len(by_cat.get(code, []))
        a(f"- {label} ({code}): {n} products")
    a("")
    a("## Products")
    a("")
    for code, label in CATS.items():
        a(f"### {label}")
        a("")
        for p in by_cat.get(code, []):
            name = plain(p["name"])
            vs = p["variants"]
            if len(vs) > 1:
                price = " / ".join(f"${money(v['price'])} ({plain(v['label'])})" for v in vs)
            else:
                price = f"${money(vs[0]['price'])}"
            link = feed.get(name, {}).get("link", "")
            opt = "" if len(vs) > 1 else f" — {plain(vs[0]['label'])}"
            tail = f" — {link}" if link else ""
            a(f"- {name}{opt} — {price}{tail}")
        a("")
    a("## Questions and answers")
    a("")
    for q, ans in faq_pairs:
        a(f"### {q}")
        a("")
        a(ans)
        a("")
    a("## Other pages")
    a("")
    a("- [Storefront](https://hearthpaws.github.io/): the whole catalogue, cart and PayPal checkout.")
    a("- [Pet Care Q&A Guides](https://hearthpaws.github.io/guides/): six practical guides for cat and dog owners.")
    a("- [Shopify store](https://hearthpaws.myshopify.com/): the same 95 products with per-product pages.")
    a("- [Sitemap](https://hearthpaws.github.io/sitemap.xml)")
    a("- [Google Merchant Center feed](https://hearthpaws.github.io/google-merchant-feed.txt)")
    a("")
    return "\n".join(lines)


def robots_txt():
    allow = [
        "GPTBot",
        "OAI-SearchBot",
        "ChatGPT-User",
        "PerplexityBot",
        "Perplexity-User",
        "ClaudeBot",
        "Claude-User",
        "Claude-SearchBot",
        "anthropic-ai",
        "Google-Extended",
        "Applebot",
        "Applebot-Extended",
        "Amazonbot",
        "Bingbot",
        "CCBot",
        "meta-externalagent",
        "DuckAssistBot",
        "YouBot",
        "cohere-ai",
        "MistralAI-User",
    ]
    out = [
        "# HearthPaws - https://hearthpaws.github.io/",
        "# Search engines and AI answer engines are welcome to read and cite this site.",
        "",
        "User-agent: *",
        "Allow: /",
        "",
    ]
    for ua in allow:
        out += [f"User-agent: {ua}", "Allow: /", ""]
    out += [
        "Sitemap: https://hearthpaws.github.io/sitemap.xml",
        "",
    ]
    return "\n".join(out)


def sitemap_xml(guides=None):
    parts = [
        "<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n",
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n',
        "  <url>\n",
        f"    <loc>{SITE}</loc>\n",
        f"    <lastmod>{TODAY}</lastmod>\n",
        "    <changefreq>weekly</changefreq>\n",
        "    <priority>1.0</priority>\n",
        "  </url>\n",
        "  <url>\n",
        f"    <loc>{SITE}llms.txt</loc>\n",
        f"    <lastmod>{TODAY}</lastmod>\n",
        "    <changefreq>weekly</changefreq>\n",
        "    <priority>0.5</priority>\n",
        "  </url>\n",
    ]
    if guides:
        parts += [
            "  <url>\n",
            f"    <loc>{SITE}guides/</loc>\n",
            f"    <lastmod>{TODAY}</lastmod>\n",
            "    <changefreq>monthly</changefreq>\n",
            "    <priority>0.8</priority>\n",
            "  </url>\n",
        ]
        for g in guides:
            parts += [
                "  <url>\n",
                f"    <loc>{g['url']}</loc>\n",
                f"    <lastmod>{TODAY}</lastmod>\n",
                "    <changefreq>monthly</changefreq>\n",
                "    <priority>0.7</priority>\n",
                "  </url>\n",
            ]
    parts.append("</urlset>\n")
    return "".join(parts)


def main():
    cat = catalog()
    feed = feed_index()
    pairs = faqs()
    guides = guides_manifest()
    products = build_products(cat, feed)
    block = jsonld(cat, products, pairs, guides)

    new_script = '<script type="application/ld+json">\n' + block + "\n</script>"
    pat = re.compile(r'<script type="application/ld\+json">.*?</script>', re.S)
    hits = pat.findall(src)
    if len(hits) != 1:
        sys.exit(f"expected 1 ld+json block, found {len(hits)}")
    updated = pat.sub(lambda m: new_script, src, count=1)

    open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(updated)
    open(os.path.join(HERE, "llms.txt"), "w", encoding="utf-8").write(llms_txt(cat, pairs, feed, guides))
    open(os.path.join(HERE, "robots.txt"), "w", encoding="utf-8").write(robots_txt())
    open(os.path.join(HERE, "sitemap.xml"), "w", encoding="utf-8").write(sitemap_xml(guides))

    print(f"products={len(products)} faqs={len(pairs)} guides={len(guides)} jsonld_bytes={len(block)}")


if __name__ == "__main__":
    main()

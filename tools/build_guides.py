#!/usr/bin/env python3
"""Build the HearthPaws Pet Care Q&A Guides (static HTML) and guides.json.

Outputs (relative to the repo root):
  guides/index.html        the hub listing all guides
  guides/<slug>.html       one static page per guide
  guides/guides.json       manifest read by tools/build_aeo.py

Content is authored below. Prices, variant labels, photos and product links
are read from var CATALOG in index.html, so a product card can never drift
from what the storefront sells. FAQPage JSON-LD is generated from the same
question/answer strings that are visible on the page (no cloaking).
"""
import html
import json
import os
import re

SITE = "https://hearthpaws.github.io/"
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GUIDES_DIR = os.path.join(HERE, "guides")
TODAY = "2026-12-19"
DATE_HUMAN = "December 19, 2026"

CATS = {
    "rest": "Bedding & Furniture",
    "play": "Toys & Entertainment",
    "groom": "Grooming",
    "feed": "Bowls & Feeders",
    "walk": "Walk & Travel",
}

LOGO_SVG = ('<svg viewBox="0 0 32 32" fill="currentColor" aria-hidden="true">'
            '<ellipse cx="16" cy="21" rx="6.4" ry="4.9"/><ellipse cx="8.6" cy="14.6" rx="2.9" ry="3.5"/>'
            '<ellipse cx="23.4" cy="14.6" rx="2.9" ry="3.5"/><ellipse cx="12.2" cy="9.4" rx="2.5" ry="3.1"/>'
            '<ellipse cx="19.8" cy="9.4" rx="2.5" ry="3.1"/></svg>')

TILE_SVG = ('<span class="tile" aria-hidden="true"><svg viewBox="0 0 100 100" fill="none" stroke="currentColor" '
            'stroke-width="2.4"><ellipse cx="50" cy="34" rx="24" ry="8"/><ellipse cx="50" cy="50" rx="24" ry="8"/>'
            '<ellipse cx="50" cy="66" rx="24" ry="8"/></svg></span>')


# --------------------------------------------------------------------------
# catalogue (same parser as tools/build_aeo.py)
# --------------------------------------------------------------------------
def load_catalog():
    src = open(os.path.join(HERE, "index.html"), encoding="utf-8").read()
    i = src.find("var CATALOG = ")
    j = src.find("{", i)
    depth = 0
    for k in range(j, len(src)):
        if src[k] == "{":
            depth += 1
        elif src[k] == "}":
            depth -= 1
            if depth == 0:
                return json.loads(src[j:k + 1])
    raise SystemExit("CATALOG not found in index.html")


def plain(fragment):
    txt = re.sub(r"<[^>]+>", "", fragment)
    return re.sub(r"\s+", " ", html.unescape(txt)).strip()


def esc(text):
    return html.escape(text, quote=True)


def esc_allow(fragment):
    """Escape text but keep a tiny whitelist of inline emphasis tags."""
    out = html.escape(fragment, quote=True)
    for tag in ("strong", "em", "b"):
        out = out.replace(f"&lt;{tag}&gt;", f"<{tag}>").replace(f"&lt;/{tag}&gt;", f"</{tag}>")
    return out


def money(v):
    return f"${v:g}" if float(v).is_integer() else f"${v:.2f}"


def product_spec(p):
    parts = []
    for v in p["variants"]:
        lab = plain(v["label"])
        parts.append(f"{lab} — {money(v['price'])}")
    return " / ".join(parts)


# --------------------------------------------------------------------------
# guide content
# --------------------------------------------------------------------------
GUIDES = [
    # ------------------------------------------------------------------ 1
    {
        "slug": "cat-drinking-water-fountain",
        "category": "Hydration",
        "breadcrumb": "Cat hydration",
        "title": "How to Get a Cat to Drink More Water (and Choose a Pet Fountain)",
        "card_title": "How to get a cat to drink more water (and choose a pet fountain)",
        "meta_title": "How to Get a Cat to Drink More Water (and Pick a Fountain) | HearthPaws",
        "meta_description": "Why cats drink so little, how much water they need a day, and how a quiet pet fountain can help — a plain-English HearthPaws pet care guide.",
        "excerpt": "Why cats drink so little, how to tempt them to drink more, and how to choose and care for a fountain a fussy cat will actually use.",
        "hero_img": "fountain-life.jpg",
        "hero_alt": "A white cat drinking from the Stillwater Fountain",
        "lede": "Cats are descended from desert hunters, and their bodies are built to get most of their water from food. That works in the wild — less so on a bowl of dry kibble in a warm flat. Here is what actually gets a cat drinking more, and how to choose a fountain without wasting money on one they ignore.",
        "quick_answer": "Cats drink little by nature, so raise their intake through food first: add wet food or warm water to meals, put several wide bowls of fresh water away from food and litter, and offer running water from a quiet fountain. Refresh bowls daily. A sudden change in thirst — much more or much less — is a reason to call a vet.",
        "sections": [
            {
                "id": "how-much-water",
                "q": "How much water should a cat drink a day?",
                "answer": "As a rough guide, a cat needs about 50–60 ml of water per kilogram of body weight a day, and that includes the water in their food. A 4 kg (9 lb) cat needs roughly 200–240 ml (7–8 fl oz) in total, but a cat on wet food gets a big share of that from their meals — so what disappears from the bowl is only part of the story.",
                "more": [
                    ("p", "Needs shift with diet, weather, activity and age, and individual cats vary. You do not need to measure every sip: a cat that eats well, has moist gums, makes normal amounts of pale urine and drinks a little several times a day is usually fine. What matters most is the trend."),
                ],
            },
            {
                "id": "why-cats-drink-little",
                "q": "Why is my cat not drinking much water?",
                "answer": "Mostly ancestry and preference. Desert cats evolved to get water from prey and to tolerate a dry environment, so a cat's thirst drive is weaker than a dog's. Dry food, deep narrow bowls, water placed next to food or the litter tray, and stale water all push that low drive even lower.",
                "more": [
                    ("p", "Other reasons a cat may drink less:"),
                    ("ul", [
                        "<strong>Whisker fatigue.</strong> A deep, narrow bowl brushes a cat's whiskers while they drink; a wide, shallow dish is easier.",
                        "<strong>Food and litter placement.</strong> Many cats dislike drinking beside their food bowl or the litter tray.",
                        "<strong>Water temperature and freshness.</strong> Some cats prefer cool water, and a bowl that sat all day tastes stale.",
                        "<strong>Stress.</strong> A new pet, a moved bowl or a busy household can put a nervous cat off drinking.",
                        "<strong>Diet.</strong> A cat on wet food may drink very little from a bowl because dinner is already 70–80% water.",
                    ]),
                    ("callout", "A sudden change is different.", "A cat that suddenly drinks a lot more — or stops drinking altogether — needs a vet check. Increased thirst can be an early sign of kidney disease, diabetes or thyroid trouble, especially in older cats."),
                ],
            },
            {
                "id": "do-cats-prefer-fountains",
                "q": "Do cats really prefer running water from a fountain?",
                "answer": "Many cats do prefer moving water. The sound and movement catch their attention, and a fountain keeps water fresher and filtered than a bowl that sits all day. It is not a guaranteed fix: some cats ignore fountains, and some take a week or two to accept one.",
                "more": [
                    ("p", "A fountain is worth trying if your cat ignores steady bowls, or if you are worried about how little they drink on dry food. The <strong>Stillwater Fountain</strong> has a 2 L tank you can see through, a 304 stainless-steel top and an ultra-quiet pump, so you hear a trickle rather than a hum. It comes with a filter element and two cotton pads. Two versions are stocked: <strong>Circulation</strong> ($38) keeps the water moving continuously, and <strong>Motion-sense</strong> ($44) only stirs the water when your pet steps up."),
                    ("p", "Prefer a round bowl? The 2.5 L circular fountain and the filtered drinking fountain are other circulating or filtered choices for cats and small dogs. Keep the tank topped up, rinse it weekly, and change the filter element every two to four weeks to keep the pump quiet and the water moving."),
                ],
            },
            {
                "id": "introduce-fountain",
                "q": "How do you introduce a pet fountain to a cat?",
                "answer": "Put the fountain where your cat already likes to drink, keep a bowl of still water beside it for a week, and let the cat approach on its own. Never hold the cat up to the water — curiosity works better than a push.",
                "steps": [
                    ("Pick the right spot", "A quiet corner away from the food bowl, litter tray, washing machine and desk. Leave a little breathing room around the fountain."),
                    ("Run it next to a water bowl", "Give your cat both options for the first week, so nobody has to go thirsty while they decide."),
                    ("Let them investigate", "Nose bumps, paw dips and chin splashes are normal. Do not lift the cat to the water; leave the room and let confidence build."),
                    ("Keep it clean and full", "Top up the tank daily, rinse the pump and basin weekly with warm water, and swap the cotton filter every two to four weeks."),
                    ("Be patient", "Some cats drink from a fountain within an hour; others take a fortnight. If your cat still refuses it after two weeks, go back to wide bowls."),
                ],
            },
            {
                "id": "water-stations",
                "q": "Where should water bowls go in a home with cats?",
                "answer": "Several water stations beat one big bowl. Put them where your cat naturally passes, away from food and litter — a quiet living-room corner, a hallway, and a spot near where they nap. In a multi-cat home, offer one station per cat plus one, and place them in different rooms or on different floors if you can.",
                "more": [
                    ("ul", [
                        "Wash the bowl with warm water and mild soap every day and refill with fresh, cool water.",
                        "Choose a wide, shallow bowl with a non-slip base — an everyday melamine bowl or a glass bowl on a raised stand both work well. Cats can see the water line better in glass.",
                        "Add a second water source upstairs or by a favourite window: many cats are lazy about crossing the house for a drink.",
                    ]),
                ],
            },
            {
                "id": "other-ways",
                "q": "What else can you do to get a cat to drink more water?",
                "answer": "The most effective lever is food: wet food, or a splash of warm water mixed into kibble, adds water the cat does not have to go looking for. After that, make the water itself more interesting — running, fresh and easy to reach.",
                "more": [
                    ("ul", [
                        "<strong>Switch part of the diet to wet food</strong> or add a spoonful of warm water to kibble at each meal.",
                        "<strong>Offer a shallow bowl of low-sodium broth</strong> — with no onion, garlic, added salt or xylitol, which are unsafe for pets. Plain water is always the safe default.",
                        "<strong>Try a fountain</strong> or a slow-dripping tap. Some cats only want the tap.",
                        "<strong>Serve food in a maze bowl or lick mat</strong> now and then — the extra licking brings in moisture, and eating slowly suits a cat that bolts its food.",
                        "<strong>Never force water</strong> with a syringe unless your vet told you to; it is easy to get water into the lungs.",
                        "<strong>Skip the milk.</strong> Most adult cats are lactose intolerant, and milk does not count as water.",
                    ]),
                ],
            },
            {
                "id": "when-to-call-vet",
                "q": "When should you call a vet about your cat's drinking?",
                "answer": "Call your vet if your cat suddenly drinks much more than usual, stops drinking for more than 24 hours, refuses food, becomes lethargic, or shows signs of dehydration — tacky gums, skin that stays tented when gently pinched, sunken eyes or very concentrated urine.",
                "more": [
                    ("p", "Increased drinking and urinating in an older cat is a common early sign of kidney disease, diabetes or an overactive thyroid, and it is worth a check-up. A cat who cannot eat for two or three days is at risk of a serious liver problem, so do not wait."),
                ],
            },
        ],
        "products": [
            {"pid": "fountain", "why": "A 2 L tank with a 304 stainless top and an ultra-quiet pump — in continuous circulation or motion-sense models."},
            {"pid": "filters", "why": "Replacement cotton filter set for the Stillwater Fountain; swap every two to four weeks to keep the pump quiet."},
            {"pid": "circular-fountain", "why": "A round 2.5 L circulating water bowl — a simple second water station for a cat or small dog."},
            {"pid": "drinking-fountain", "why": "An automatic drinking fountain that keeps water circulating through a filter for cats and small dogs."},
            {"pid": "glass-bowl-stand", "why": "A clear 480 ml glass bowl on a raised stand, 14.7 cm wide — a cat can see the water level from the side."},
            {"pid": "melamine-bowl", "why": "A wide, shallow melamine bowl with a non-slip base that suits a cat's whiskers — a good still-water bowl beside a fountain."},
        ],
        "products_sub": "These are the HearthPaws pieces that make the advice above easier to follow. Every price is in USD; free shipping over $50, $4.95 below, tracked.",
        "faqs": [
            {"q": "How often should I clean a cat fountain?",
             "a": "Rinse the basin and pump weekly with warm water and mild soap, top up the tank daily, and change the cotton filter every two to four weeks."},
            {"q": "Is the motion-sense fountain better for shy cats?",
             "a": "The motion-sense Stillwater Fountain only stirs the water when your pet steps up, so it is silent between visits; the circulation model keeps the water moving constantly. Both have the same 2 L tank and stainless top — the motion-sense one is $44 and the circulation model is $38."},
            {"q": "My cat drinks from the tap. Is that okay?",
             "a": "As long as the water is clean, yes — many cats prefer running water. A fountain gives your cat the same moving water without leaving the tap running, and you can keep the tap off between visits."},
            {"q": "Can I add juice or milk to my cat's water?",
             "a": "No. Milk, juice, broth with onion or garlic, and anything sweetened can upset a cat's stomach or be toxic. Plain water, or a splash of warm water in food, is the safe way."},
            {"q": "Does a fountain waste electricity?",
             "a": "The pump is a low-voltage one designed to run continuously, and the Stillwater uses an ultra-quiet pump. Keep the tank topped up so the pump never runs dry, and unplug it for routine washes."},
        ],
        "related": ["stop-cat-litter-tracking", "indoor-cat-entertainment-away", "anxious-pet-sleep-better"],
    },
    # ------------------------------------------------------------------ 2
    {
        "slug": "stop-cat-litter-tracking",
        "category": "Litter & Home",
        "breadcrumb": "Cat litter tracking",
        "title": "How to Stop Cat Litter from Tracking All Over the Floor",
        "card_title": "How to stop cat litter from tracking all over the floor",
        "meta_title": "How to Stop Cat Litter Tracking All Over the Floor | HearthPaws",
        "meta_description": "Why cats track litter through the house and how to stop it: the right mat at the tray exit, a better tray setup and the litter habits that make the difference.",
        "excerpt": "Why cats track litter through the house — and the tray, mat and litter habits that cut down the mess at the door.",
        "hero_img": "litter-mat.jpg",
        "hero_alt": "The grey Litter Trap Mat beside a cat litter tray",
        "lede": "You scoop, sweep and vacuum — and ten minutes later there is litter in the hallway again. Tracking is not a badly behaved cat; it is physics. The good news is that most of it can be caught in one place: right at the tray door.",
        "quick_answer": "Most tracked litter falls off in the first step or two away from the tray. Put a two-layer honeycomb trap mat right at the exit so it catches litter as the cat steps out, use a large tray with the right depth of low-dust litter, and give the cat a short, smooth path away from the box.",
        "sections": [
            {
                "id": "why-track",
                "q": "Why does my cat track litter everywhere?",
                "answer": "Litter sticks to the pads of your cat's paws and falls off as they walk away — so the trail starts at the tray exit and gets fainter from there. Fine clumping clay sticks the most; jumping out of a high-sided tray flings the worst of it across the floor.",
                "more": [
                    ("ul", [
                        "Fine, dusty clumping litter clings to paws more than pellets or larger crystals.",
                        "Long fur between the paw pads traps granules for several steps.",
                        "A tray that is too small or filled too shallowly means more litter is kicked out and walked on.",
                        "A cat that rushes out after the box drops a fresh trail every time.",
                        "Carpet picks litter up; bare floors leave a harder trail to follow, especially with static.",
                    ]),
                ],
            },
            {
                "id": "best-mat",
                "q": "What kind of mat actually stops litter tracking?",
                "answer": "A two-layer honeycomb mat works best because it gives the litter somewhere to fall. The Litter Trap Mat is a two-layer EVA mat, 46 × 60 cm: the honeycomb top opens under a paw and holds the litter, and the waterproof layer underneath keeps it off the floor. Fold it, tip the trapped litter back into the tray, rinse and put it down again.",
                "more": [
                    ("p", "Placement matters as much as the mat: put it directly where your cat's paws land on the way out, not a step or two away. A mat in the middle of the room catches nothing."),
                    ("ul", [
                        "The mat should be wider than the tray door so your cat cannot step around it.",
                        "Lay it flat and check it does not rock; a mat that slips gets avoided.",
                        "If your cat jumps over the mat, move it to the landing spot.",
                    ]),
                ],
            },
            {
                "id": "tray-setup",
                "q": "How do you set up a litter tray to reduce tracking?",
                "answer": "Use the biggest tray that fits your space, fill it with 2–3 inches (5–7 cm) of low-dust litter, and put it in a quiet corner away from food and water. One tray per cat plus one extra, scooped at least once a day, gives every cat a clean place to go and less digging that flings litter out.",
                "more": [
                    ("ul", [
                        "Size: at least one and a half times your cat's body length, so it can turn around without kicking litter over the side.",
                        "Depth: 5–7 cm of litter — too little means scratches hit the tray floor and litter flies.",
                        "Type: low-dust, unscented litter is easier on paws and floors.",
                        "Number: one per cat, plus one extra — a common reason for out-of-tray accidents is a tray that is dirty or busy.",
                        "Placement: away from food and water, in a quiet spot with more than one exit route if possible.",
                    ]),
                ],
            },
            {
                "id": "use-mat",
                "q": "How do you use a litter trap mat?",
                "answer": "Put the mat flat at the tray exit and let your cat walk straight onto it. Every day or two, fold it in half and tip the caught litter back into the tray; rinse it weekly with warm water and mild soap and let it air-dry fully before putting it back.",
                "steps": [
                    ("Put it at the exit", "Place the mat on the floor right where your cat steps out of the tray, extending well past both sides of the door."),
                    ("Check it lies flat", "A corner that curls up is a trip hazard and a reason for your cat to avoid the mat. Flatten it or swap it."),
                    ("Tip it back daily", "Fold the mat and pour the trapped litter back into the tray — it costs nothing and keeps the mat working."),
                    ("Rinse weekly", "Warm water and a little mild soap, then air-dry completely. Skip harsh detergents that could sting paws."),
                    ("Replace when worn", "When the honeycomb loses its shape or stops catching litter, it is time for a new one."),
                ],
            },
            {
                "id": "litter-type",
                "q": "What litter is best for less tracking?",
                "answer": "Pellets, larger crystal litters and paper litter stick to paws less than fine clumping clay. Cats can be fussy, though, and a sudden litter change can put them off the tray — switch gradually over about a week, mixing the new litter in with the old.",
                "more": [
                    ("p", "Whatever you choose, depth and dust matter as much as the type. A dusty litter leaves clay paw prints on every surface the cat walks on; a low-dust litter and a big tray cut both."),
                ],
            },
            {
                "id": "clean-area",
                "q": "How do I keep the area around the litter tray clean?",
                "answer": "Scoop daily, sweep or vacuum the floor around the tray every day or two, and wash the tray itself weekly with mild, unscented soap and warm water. Wipe the mat and the wall behind the tray too — litter dust settles everywhere.",
                "more": [
                    ("ul", [
                        "Let the tray dry completely before refilling.",
                        "Avoid strong disinfectants and bleach-based cleaners around the tray; cats are sensitive to strong smells and some products can burn paws.",
                        "A covered tray cuts down splashing but can trap smells and dust — give your cat at least one open option.",
                        "Keep the area well ventilated.",
                    ]),
                ],
            },
            {
                "id": "paws",
                "q": "My cat gets litter stuck between its toes — what helps?",
                "answer": "Long-haired cats carry more litter between their paw pads. Trim the fur flush with the pads with blunt-tipped scissors, or let a groomer do it, and check between the toes for stuck clumps after the tray. A paw wash cup with soft silicone bristles can rinse dirty paws before they reach the floor.",
                "more": [
                    ("callout", "Never cut close to the skin.", "The skin between paw pads is very thin. Use blunt-tipped scissors, trim only the fur, and stop if your cat is not relaxed."),
                    ("p", "Switching to a larger-particle litter and keeping the tray depth generous also cuts down how much sticks."),
                ],
            },
            {
                "id": "when-problem",
                "q": "When is tracking a sign of a problem?",
                "answer": "Sweep up litter, not accidents. If your cat is urinating or pooping outside the tray, straining without passing much urine, visiting the tray very often, or has blood in its urine, contact a vet. Those are signs of a medical or stress problem, not a tracking problem.",
            },
        ],
        "products": [
            {"pid": "litter", "why": "A two-layer EVA honeycomb mat, 46 × 60 cm: the top opens under a paw and holds the litter; the waterproof layer keeps it off the floor."},
            {"pid": "paw-cup", "why": "A cup of soft silicone bristles for small paws up to 2 in — water in, paw in, twist, and the dirt comes off before it reaches the hall."},
            {"pid": "scratch", "why": "A tight-woven natural sisal mat for the spot where your cat wants to rake its claws — lay it flat or roll it around a chair leg."},
            {"pid": "curve-scratcher", "why": "A curved corrugated-paper scratcher that gives your cat a proper place to scratch, with a replaceable core."},
        ],
        "products_sub": "The mat does the heavy lifting; these are the HearthPaws pieces that help with the rest of the tray area. Prices are in USD; free shipping over $50, $4.95 below, tracked.",
        "faqs": [
            {"q": "Do litter trapping mats really work?",
             "a": "A honeycomb mat set right at the tray exit catches a good share of the litter that would otherwise be walked through the house — especially fine clumping litter — but no mat catches everything. Pair it with a large tray, the right litter depth and a daily sweep."},
            {"q": "Which litter is least likely to track?",
             "a": "Pellets, larger crystal litters and paper litters stick to paws less than fine clumping clay. Cats can be choosy, so switch gradually over about a week."},
            {"q": "How often should I clean a litter trap mat?",
             "a": "Tip caught litter back into the tray every day or two, rinse the mat weekly with warm water and mild soap, and air-dry it fully before putting it back."},
            {"q": "My cat avoids the mat after I put it down. What should I do?",
             "a": "Cats can be picky about texture. Make sure the mat lies flat and does not rock, leave a small gap so your cat can step around it at first, and give it a few days. If your cat still avoids the tray area, try a different mat or move it slightly."},
            {"q": "Should I trim the fur between my cat's paw pads?",
             "a": "Long-haired cats can carry more litter between their toes. A careful trim of the fur flush with the pads, or a groomer's help, reduces it — use blunt-tipped scissors and never cut close to the skin."},
        ],
        "related": ["cat-drinking-water-fountain", "indoor-cat-entertainment-away", "anxious-pet-sleep-better"],
    },
    # ------------------------------------------------------------------ 3
    {
        "slug": "anxious-pet-sleep-better",
        "category": "Sleep & Calm",
        "breadcrumb": "Anxious pets and sleep",
        "title": "How to Help an Anxious Dog or Cat Sleep Better",
        "card_title": "How to help an anxious dog or cat sleep better",
        "meta_title": "How to Help an Anxious Dog or Cat Sleep Better | HearthPaws",
        "meta_description": "A calm bedtime routine, the right enclosed bed and simple calming cues that help an anxious dog or cat settle at night — plus when to see a vet.",
        "excerpt": "The bed, the room and the evening routine that help an anxious dog or cat settle — and when it is time to call a vet.",
        "hero_img": "haven-bed.jpg",
        "hero_alt": "The Haven Bed, a deep plush cave bed for cats and small dogs",
        "lede": "A pet that paces, whines or wakes you at 3 am is not doing it to annoy you. Anxiety makes it hard for dogs and cats to switch off, and a bad night for them is usually a bad night for you too. This guide covers the bed, the room and the evening routine that help most pets settle.",
        "quick_answer": "An anxious dog or cat sleeps better with a predictable routine and a safe place of their own. Give them a quiet, enclosed bed away from foot traffic and noise, keep bedtime the same every night, burn off energy before bed, and add gentle calming cues such as white noise or a lick mat. If sleeplessness is new, severe or comes with other symptoms, ask a vet.",
        "sections": [
            {
                "id": "why-wake",
                "q": "Why does my anxious dog or cat wake up at night?",
                "answer": "The usual reasons are noise, an unsettled routine, a bed that feels exposed, not enough daytime exercise and, in older pets, pain or cognitive changes. Cats are naturally most active at dawn and dusk, so early-morning waking can be instinct as much as anxiety.",
                "more": [
                    ("ul", [
                        "<strong>Separation anxiety</strong> — some pets cannot settle when they cannot see or smell you.",
                        "<strong>Noise</strong> — traffic, neighbours, building work, fireworks or storms.",
                        "<strong>Change</strong> — a move, a new baby, a new pet, or you being away.",
                        "<strong>Discomfort</strong> — arthritis, dental pain or an upset stomach; older pets may also be disoriented at night.",
                        "<strong>Daytime boredom</strong> — a dog that sleeps all day is ready to party at midnight.",
                    ]),
                ],
            },
            {
                "id": "which-bed",
                "q": "What kind of bed helps an anxious pet sleep?",
                "answer": "An enclosed, cave-style bed suits most anxious cats and small dogs: the raised rim and hood cut out light and noise and give them a corner to tuck into. Choose a bed that fits the way your pet curls up when asleep, with room to stretch — and check the size before you order.",
                "more": [
                    ("p", "<strong>The Haven Bed</strong> is a deep, rounded cave in long-pile crystal velvet with a plush PP-cotton cushion and a raised rim to tuck a chin over. Medium is 20 in (50 cm) across for cats and small dogs ($32); Large is 26 in (65 cm) for small-to-medium dogs ($39). It ships to the US, Canada, the UK, Japan, Singapore and Australia — it is not available for South Korea."),
                    ("p", "For a round nest, <strong>The Cloud Nest</strong> (60 cm, $36) has a high rim; it ships compressed, so give it a day to loft, and it is hand wash only. A <strong>Cocoon Sack</strong> (Small, $13.50) wraps around a cat that likes to burrow, while <strong>The Hooded Nest</strong> (40 cm, $17) gives a cat a semi-enclosed hood with a removable cover. A fabric teepee or pop-up tent — <strong>The Teepee Hideout</strong> ($34.50) and <strong>The Basecamp Tent</strong> ($20) — gives a small dog or cat a private den of its own."),
                    ("callout", "Measure the sleeper, not the standing pet.", "Measure how your pet curls up when asleep and pick a bed they fit inside with room to spare. If you are between sizes, size up — a bed that is too tight is one an anxious pet will avoid."),
                ],
            },
            {
                "id": "where-sleep",
                "q": "Where should an anxious pet sleep?",
                "answer": "Pick a quiet corner in a room the family uses, away from the front door, washing machine and busy walkways. Put the bed in place for a few days without forcing your pet into it and let them choose it — a bed in the right spot gets used on its own.",
                "more": [
                    ("ul", [
                        "For a crate-trained dog, a covered crate in the same room can be the safest den; leave the door open at first.",
                        "For a new rescue or a puppy, keep the bed near your bedroom door for the first weeks — being alone all night can come later.",
                        "Cats like height and a view: a warm, high perch or a window nook can be their daytime spot, with a cave bed on the floor for night.",
                        "In a multi-pet home, give each pet its own bed so nobody has to guard a favourite spot.",
                    ]),
                ],
            },
            {
                "id": "bedtime-routine",
                "q": "How do you build a calming bedtime routine for a dog or cat?",
                "answer": "Same bedtime, same order, every night: a bit of exercise an hour or two before bed, a quiet wind-down, a last toilet break, then settle your pet in their bed with a calm word and a small reward. Predictability does more for most anxious pets than any gadget.",
                "steps": [
                    ("Keep the same bedtime", "Feeding, last toilet trip and lights-out at roughly the same times every night, including weekends. Predictability is the most calming thing you can offer."),
                    ("Burn off energy early", "A good walk or a 10–15 minute play session an hour or two before bed. End with a calm activity, not a wild game."),
                    ("Wind down for 20 minutes", "Dim the lights, lower the volume and speak quietly. Put away squeaky toys and turn off the TV."),
                    ("Give a last toilet break", "Take the dog out to the garden or the usual spot; give the cat a freshly scooped tray."),
                    ("Settle them in their bed", "Lead them to the bed with a treat or a calm cue and a soft word. Do not wait until they are asleep on the sofa to move them."),
                    ("Respond calmly to night waking", "Check for a real need — toilet, water, pain — then keep lights low and fuss to a minimum. Do not start a game in the middle of the night."),
                ],
            },
            {
                "id": "calming-products",
                "q": "What calming products help an anxious pet sleep?",
                "answer": "A pheromone diffuser or collar, white noise and a lick mat can all help a pet settle; none of them is a cure, and they work best alongside a routine. Never give your pet a human sedative — only a vet can prescribe one for anxiety.",
                "more": [
                    ("ul", [
                        "<strong>Lick mats.</strong> Press wet food, plain yoghurt or a xylitol-free peanut butter into the grooves. The <strong>Fish Lick Mat</strong> ($14) turns five seconds of snack into ten minutes of licking, which settles many dogs and cats before bed or in a storm.",
                        "<strong>Pheromones.</strong> Dog-appeasing or cat-calming pheromone diffusers and collars help some pets; give them a week or two.",
                        "<strong>White noise and a nightlight.</strong> A quiet fan can mask traffic noise; keep a nightlight low and warm.",
                        "<strong>Familiar scent.</strong> A worn T-shirt or blanket from your bed in their bed makes being alone feel less alone.",
                        "<strong>For cats: play, then feed.</strong> A wand-toy session followed by a small meal hits the hunt-catch-eat-sleep pattern cats follow naturally. Put string toys away afterwards.",
                    ]),
                ],
            },
            {
                "id": "bed-or-not",
                "q": "Should an anxious dog sleep in your bed or its own?",
                "answer": "It depends on your household and on the pet. A dog that settles well in your bed is fine on your bed, unless it guards the bed, disrupts your sleep or has house-training accidents. Separation-anxious dogs often do better in a covered crate in your bedroom at first, then gradually moved further away — not sent to sleep alone outside.",
            },
            {
                "id": "cat-early-waking",
                "q": "Why does my cat wake me at 4 or 5 am?",
                "answer": "Cats are crepuscular — most active at dawn and dusk — so a 4 am request for breakfast is instinct, not revenge. Push the first meal later a little at a time, give a play session and a meal just before you go to sleep, and do not reward the early wake-up by getting up to feed.",
            },
            {
                "id": "when-vet",
                "q": "When should you see a vet about your pet's sleep?",
                "answer": "Make an appointment if sleep problems start suddenly, if an older pet is restless or vocal at night, if your pet pants, breathes noisily or seems in pain, or if anxiety is getting worse rather than better. Arthritis, dental pain, thyroid problems and cognitive dysfunction can all show up first as poor sleep.",
                "more": [
                    ("callout", "This guide is general information, not veterinary advice.", "If your pet is unwell or you are worried, contact your vet. Never give human medication to a dog or cat."),
                ],
            },
        ],
        "products": [
            {"pid": "bed", "why": "A deep, rounded cave in long-pile crystal velvet with a plush PP-cotton cushion and a raised rim to tuck a chin over. Medium 20 in ($32) or Large 26 in ($39)."},
            {"pid": "round-bed", "why": "A round 60 cm plush bed with a high rim for a chin to rest on; ships compressed, so give it a day to loft. Hand wash only."},
            {"pid": "cocoon-sack", "why": "A soft plush sleeping sack with a tunnel-like opening that folds around a cat for warmth — Small, $13.50."},
            {"pid": "hooded-nest", "why": "A semi-enclosed hooded cat bed with a removable cover, 40 cm — a quiet hood for a cat that likes to hide."},
            {"pid": "teepee-hideout", "why": "A fabric teepee tent with a cushion for small dogs, cats and rabbits — a den of their own, $34.50."},
            {"pid": "lickmat", "why": "A soft silicone lick mat: press wet food or yoghurt into the grooves for ten minutes of quiet licking before bed."},
        ],
        "products_sub": "The bed and the routine do most of the work; these are the HearthPaws pieces that help an anxious pet settle. Prices are in USD; free shipping over $50, $4.95 below, tracked. The Haven Bed is not available for South Korea.",
        "faqs": [
            {"q": "Do cave beds really help anxious cats and dogs?",
             "a": "For many pets, yes: an enclosed bed blocks light and noise and gives them a corner to back into. It is not a cure for anxiety — pair it with a steady routine, and see a vet if your pet is distressed."},
            {"q": "What size bed should an anxious pet have?",
             "a": "Measure how your pet curls up when asleep rather than how they stand, and pick a bed they fit inside with a little room to stretch. The Haven Bed comes in 20 in (50 cm) for cats and small dogs and 26 in (65 cm) for small-to-medium dogs; if in doubt, size up."},
            {"q": "Can I give my dog melatonin or Benadryl to sleep?",
             "a": "Do not give any human medicine — including melatonin, antihistamines or sedatives — without your vet's advice. Doses for pets are different, and some human products contain ingredients that are dangerous to dogs and cats. Ask your vet first."},
            {"q": "Why is my older cat yowling at night?",
             "a": "Night waking and loud vocalising in senior cats can come from cognitive dysfunction, high blood pressure, thyroid or kidney problems, poor eyesight or pain. It deserves a vet visit rather than punishment."},
            {"q": "Should I leave a light on for my pet?",
             "a": "A soft nightlight in a hallway is fine if your pet seems uneasy in the dark. Total darkness is usually better for sleep; the bigger levers are quiet, a familiar bed and a predictable routine."},
        ],
        "related": ["indoor-cat-entertainment-away", "cat-drinking-water-fountain", "groom-shedding-pets-at-home"],
    },
    # ------------------------------------------------------------------ 4
    {
        "slug": "groom-shedding-pets-at-home",
        "category": "Grooming",
        "breadcrumb": "Shedding and grooming",
        "title": "How to Groom Shedding Pets at Home Without Stressing Them Out",
        "card_title": "How to groom shedding pets at home without stressing them out",
        "meta_title": "How to Groom Shedding Pets at Home Without Stress | HearthPaws",
        "meta_description": "Short, calm grooming sessions, the right brush for the coat, and safe nail and bath routines for shedding dogs and cats — a HearthPaws pet care guide.",
        "excerpt": "Short, calm sessions and the right tool for the coat — how to brush, trim nails and bathe a shedding pet without a wrestling match.",
        "hero_img": "steamgroom.jpg",
        "hero_alt": "The SteamGroom 3-in-1 mist brush grooming a pet",
        "lede": "Shedding season does not have to mean fur tumbleweeds, a wrestling match or a stressed pet. A few minutes with the right brush, at the right time, does more than an hour of chasing your dog around the kitchen with a comb.",
        "quick_answer": "Short, calm sessions beat marathon grooming. Brush for 5–10 minutes after a walk or play when your pet is tired, use the right tool for the coat — a slicker or rake for loose fur, a comb for the face and legs — trim nails a little at a time, and finish with a treat. Stop and book a groomer or vet if your pet is matted, in pain or panicking.",
        "sections": [
            {
                "id": "how-often-brush",
                "q": "How often should you brush a shedding dog or cat?",
                "answer": "It depends on the coat: short-coated dogs and cats need a brush two or three times a week, double-coated breeds and long-haired cats need it daily during their seasonal shed, and most pets do well with a short session a few times a week the rest of the year. Little and often beats once-a-month marathons.",
                "more": [
                    ("p", "You will get the most loose hair out with a 5–10 minute brush or comb after a walk or play session, when your pet is relaxed and already warm. Brush in the direction of the coat, with gentle strokes, and check for mats as you go."),
                ],
            },
            {
                "id": "which-tool",
                "q": "Which brush or comb should you use on a shedding pet?",
                "answer": "Pick the tool for the job: a slicker brush or rake lifts loose fur from the top and undercoat, a wide comb works through light tangles, and a small comb handles the face, legs and around the eyes. If your pet's coat is dry and flyaway, a misting brush helps.",
                "more": [
                    ("table", ["Tool", "Best for", "HearthPaws option"], [
                        ["Slicker brush", "Everyday loose fur and finishing", "The Slicker Brush — self-cleaning, one click retracts the pins ($15)"],
                        ["Rake comb", "Undercoat on double-coated dogs and cats", "The Rake Comb Set — rake and comb set ($24)"],
                        ["Fur-catcher comb", "Loose fur on cats and small dogs; quick passes", "Fur Catcher Comb — adjustable comb with a release button ($15)"],
                        ["Mist brush", "Static, light tangles and flyaway fur", "SteamGroom 3-in-1 — 30 ml mist tank, three levels ($14–$16)"],
                        ["Nail trimmer", "Claw upkeep between groomer visits", "The Quiet Nail Trimmer — compact trimmer for cats and dogs ($16)"],
                        ["Quiet dryer", "Drying after a bath without noise stress", "The Breeze Dryer — cordless dryer and comb, quiet airflow ($40.50, US plug)"],
                    ]),
                    ("p", "If you are unsure which tool suits your coat type, start with a slicker brush and a wide-toothed comb, and ask your vet or groomer before using a rake on a short-coated pet."),
                ],
            },
            {
                "id": "brush-without-stress",
                "q": "How do you brush a cat or dog without stressing them?",
                "answer": "Pick a quiet moment, start where your pet likes being brushed, keep the session to three to five minutes, and stop while it is still going well. Hold the fur at the base of a tangle so it does not pull on the skin, reward with a treat, and never chase a pet that walks away.",
                "steps": [
                    ("Pick a quiet moment", "After a walk or a play session, when your pet is tired and relaxed — not when food is about to go down or visitors are at the door."),
                    ("Start where they like it", "Most cats and dogs enjoy a brush on the back of the neck, the shoulders or the back. Start there for a slow minute before moving on."),
                    ("Keep sessions short", "Three to five minutes for a fidgety cat or puppy; stop while it is still going well, before your pet wriggles."),
                    ("Hold the fur, not the mat", "Where you meet a tangle, pinch the fur at the base to protect the skin and work the tangle loose from the tip down. Never pull a mat through."),
                    ("Reward and release", "A treat or a lick mat afterwards, then let your pet walk away. End on a calm note so the next session is easier."),
                    ("Never chase", "If your pet hides or hisses, stop and try again later. A forced session makes the next one harder."),
                ],
            },
            {
                "id": "mats",
                "q": "How do you deal with matted fur safely?",
                "answer": "Work on small, loose mats from the tips inwards with your fingers and a comb; never try to slice a tight mat with scissors near the skin, because pet skin is thin and easy to cut. Severe matting pulls on the skin, hurts and can hide sores — that is a job for a professional groomer or your vet.",
                "more": [
                    ("ul", [
                        "A misting comb or a little detangler makes small tangles easier to tease apart.",
                        "Do not bathe a badly matted pet first — water tightens mats against the skin.",
                        "Never shave a double-coated dog at home; it can damage how the coat grows back and how it regulates temperature.",
                        "Check the armpits, behind the ears, the tail base and the collar line, where mats form first.",
                    ]),
                ],
            },
            {
                "id": "nails",
                "q": "How do you trim nails at home without a fight?",
                "answer": "Do one or two claws at a time, take a tiny slice off the tip, and reward your pet. Stay away from the pink quick — in dark nails, cut in small steps and look at the cut face for a dark dot. A quiet handheld trimmer is fine for routine upkeep; a battery-powered nail grinder smooths rough edges.",
                "more": [
                    ("callout", "If you cut the quick:", "Stop, press a clean paper towel or styptic powder on the tip, and give your pet a break. Do not try to cut the rest of the nails in that session."),
                ],
            },
            {
                "id": "bath-dry",
                "q": "How do you bathe and dry a pet at home?",
                "answer": "Use a pet shampoo, lukewarm water and a non-slip mat or towel at the bottom of the tub. Rinse until the water runs clear, blot with a quick-drying towel, and dry on the lowest power setting — or let your pet air-dry in a warm room. Never use human shampoo or a hot human hairdryer.",
                "more": [
                    ("p", "The Breeze Dryer is a cordless dryer and comb with quiet airflow; note that it ships with a US plug. For muddy paws after a walk, a cup of soft silicone bristles and water cleans them before they reach the hall floor."),
                ],
            },
            {
                "id": "when-pro",
                "q": "When should you call a professional groomer or the vet?",
                "answer": "Book a professional if your pet is matted to the skin, has a skin rash or lumps under the fur, bites or panics during grooming, or if the coat has not been brushed for a long time. A vet should look at any hotspot, sore, wound or sudden bald patch.",
            },
        ],
        "products": [
            {"pid": "groom", "why": "A mist brush with a 30 ml tank that sprays a fine mist ahead of the needles, three mist levels and a UVC light on a long press — Ceramic white $16, Blush pink $14."},
            {"pid": "slicker-brush", "why": "A self-cleaning slicker brush: one click retracts the pins and drops the collected fur — $15."},
            {"pid": "fur-catcher-comb", "why": "An adjustable floating-hair removal comb with a release button to clear caught fur — $15."},
            {"pid": "rake-comb-set", "why": "A grooming rake and comb set for pulling loose undercoat out of double-coated cats and dogs — $24."},
            {"pid": "quiet-trimmer", "why": "A compact handheld nail trimmer for dogs and cats, black — $16."},
            {"pid": "breeze-dryer", "why": "A cordless pet hair dryer and comb with quiet airflow for drying and styling; US plug — $40.50."},
        ],
        "products_sub": "The tools that match the advice above. Prices are in USD; free shipping over $50, $4.95 below, tracked.",
        "faqs": [
            {"q": "Should I shave my double-coated dog in summer?",
             "a": "No — the double coat actually helps insulate a dog against heat and sunburn, and shaving it can leave the regrowth patchy. Brush out the loose undercoat instead and keep your dog out of the midday sun."},
            {"q": "Is it safe to cut mats out with scissors?",
             "a": "Only for a small, loose mat well away from the skin — and even then, blunt-tipped scissors. Pet skin tents up under a tight mat and is easily cut. Large or tight mats belong with a groomer or vet."},
            {"q": "How often should I trim my dog's nails?",
             "a": "Usually every three to four weeks for most dogs and every two to three weeks for cats. If you hear clicking on the floor, the nails are due; trim a little at a time and reward each paw."},
            {"q": "My cat hates being brushed. What can I do?",
             "a": "Keep sessions to a minute or two, use a soft brush and start with the cheeks and chin, which most cats enjoy. Let your cat leave whenever it wants, and reward afterwards. A wall-mounted corner groomer gives an independent cat a way to rub and groom its own face."},
            {"q": "How do I stop hair flying around while brushing?",
             "a": "Brush in a small room or over a towel, use a self-cleaning brush or a fur-catcher comb that holds the fur, and put on a grooming bib to catch what falls. Then vacuum or rinse the surface."},
        ],
        "related": ["anxious-pet-sleep-better", "cat-drinking-water-fountain", "stop-cat-litter-tracking"],
    },
    # ------------------------------------------------------------------ 5
    {
        "slug": "indoor-cat-entertainment-away",
        "category": "Play & Enrichment",
        "breadcrumb": "Indoor cat entertainment",
        "title": "How to Keep Indoor Cats Entertained When You Are Away",
        "card_title": "How to keep indoor cats entertained when you are away",
        "meta_title": "How to Keep Indoor Cats Entertained While You're Away | HearthPaws",
        "meta_description": "How to set up a room, pick self-playing toys and feed a puzzle so an indoor cat stays busy and calm while you are out — a HearthPaws pet care guide.",
        "excerpt": "A window view, a few self-playing toys and a food puzzle: how to set up an indoor cat for a happy, busy day while you are out.",
        "hero_img": "pulse-tail.jpg",
        "hero_alt": "The Pulse Tail, an interactive rolling cat ball with a soft wagging tail",
        "lede": "Cats sleep most of the day, which is why some people think they do not need anything in it. The other twelve hours are when a bored indoor cat goes looking for trouble: the sofa, the plant pots, or an early-morning attack on your ankles.",
        "quick_answer": "Before you leave for the day, set your cat up with what a hunter needs: a window view, a high perch, something to scratch and hide in, and a toy or two that moves on its own. Rotate the toys every few days, and keep wand, string and laser toys for supervised play together — those are the ones most likely to be swallowed or overstimulate.",
        "sections": [
            {
                "id": "how-long-alone",
                "q": "How long can a cat be left alone during the day?",
                "answer": "Most healthy adult cats do fine alone for a normal working day — around 8–10 hours — with fresh water, a clean litter tray, a comfortable place to sleep and something to do. Kittens, senior cats and cats with health conditions need more frequent check-ins, and no cat should be left without a visit for more than 24 hours.",
                "more": [
                    ("p", "If you are away overnight, arrange for a neighbour, a cat sitter or a drop-in service to visit at least once a day to feed, scoop and check on your cat. A camera can show you what your cat is up to, but it is not a replacement for a person."),
                ],
            },
            {
                "id": "why-bored",
                "q": "Why do indoor cats get bored — and how does it show?",
                "answer": "Indoor cats have a tiny territory and no hunting job, so the chase-and-catch instinct that would fill their day in the wild has nowhere to go. Boredom shows up as over-grooming, yowling, scratching furniture, eating plants, staring at the wall, 3 am zoomies or a flat mood.",
                "more": [
                    ("ul", [
                        "They are crepuscular: most active at dawn and dusk, and happy to nap the rest of the day.",
                        "A short hunting sequence — stalk, chase, catch, eat, groom, sleep — is what a cat is built for.",
                        "Novelty matters: a toy left out for a week is furniture; a toy that reappears every few days is interesting again.",
                    ]),
                ],
            },
            {
                "id": "toys-while-out",
                "q": "Which toys can a cat play with while you are out?",
                "answer": "The best ones for unsupervised play move or release treats on their own, with no loose cord or feathers left to chew. A rolling tail ball, a wandering feather pod, a bat-and-turn turntable or a treat tumbler keeps a cat busy without you.",
                "more": [
                    ("ul", [
                        "<strong>The Pulse Tail</strong> ($8) is a 68 g ball that rolls and swings a soft tail, with fast, slow and touch-wake modes and an optional bird chirp you can switch off. It rests after five minutes and wakes every two hours, and it works on hard floors and low-pile rugs rather than thick carpet. It needs a street address — it cannot go to a PO Box.",
                        "<strong>Lure Pod</strong> ($14) swings real feathers that change direction on their own over a base, with a laser dot for cats who only chase the light; the feathers unclip when they have been played to death.",
                        "<strong>Triangle Turntable</strong> ($26) has a weighted ball on top and a feather that sweeps the play surface as the ball rolls — battery-powered, with a wipe-clean ABS body.",
                        "<strong>Tumble Treat</strong> ($12.50) turns dinner into a puzzle: a tumbler that rolls in every direction and drops a piece of kibble as it turns, with an opening you can twist wider or narrower.",
                        "<strong>The Window Nook</strong> ($32) gives a cat a wooden-framed hanging bed at the window or balcony, 44 × 18 cm, with a plush pad — the best TV a cat can get.",
                        "<strong>The Timed Feeder</strong> ($46) portions dry food on a schedule, so a small lunch lands in the middle of the afternoon.",
                    ]),
                    ("callout", "Not for unsupervised play:", "Wand toys, string, feathers on an elastic, ribbon and laser pointers should only be used with you there. String and feathers can be swallowed, and endless laser chasing with nothing to catch can leave a cat frustrated. Put them away after a session."),
                ],
            },
            {
                "id": "room-setup",
                "q": "How do you set up a room for a cat left alone?",
                "answer": "Think like a cat: close the windows, hide the hazards, give a view and a high place, add hiding and scratching spots, set up food, water and litter well apart, and rotate a few toys so there is always something new to investigate.",
                "steps": [
                    ("Close the windows and check the cords", "Secure window screens, tie up blind cords and loop cables out of reach. Lilies, string and small batteries are common household hazards — put them away."),
                    ("Give a view and a high place", "A window perch, a cat tree or a clear shelf gives your cat something to watch and a safe spot up high."),
                    ("Add hiding and scratching", "The <strong>Zip Tunnel</strong> ($16) folds flat in a second and pops into a 50 cm tube; <strong>The Curve Scratcher</strong> ($33.50) and the <strong>Sisal Scratch Mat</strong> ($29) give claws a proper place."),
                    ("Set up food, water and litter", "Litter tray well away from food and water; a wide water bowl or fountain; dry food in a timed feeder or puzzle toy."),
                    ("Rotate the toys", "Leave out two or three motion toys and puzzle feeders, then swap them for a different set every few days so they stay new."),
                    ("Check the toy after play", "Look for chewed tails, cracked plastic or loose batteries, and replace anything damaged. Battery compartments should be screwed shut."),
                ],
            },
            {
                "id": "food-puzzles",
                "q": "How do you keep a cat busy with food while you are out?",
                "answer": "Puzzle feeding is the closest thing to a hunting job. Put part of the daily kibble in a rolling treat puzzle or a timed feeder instead of the bowl, and scatter a few pieces around the room for the cat to hunt. Measure the total so your cat does not gain weight.",
                "more": [
                    ("p", "A lick mat pressed with wet food also gives a cat something to work at — freeze it for a longer session on warm days. Leave plenty of fresh water next to the dry-food puzzle."),
                ],
            },
            {
                "id": "destructive",
                "q": "How do you stop a cat from being destructive when bored?",
                "answer": "Give the instinct a legal outlet. Two short wand-toy sessions each day — one in the morning, one before bed — plus scratching posts, a window spot and rotating toys do more than punishment. Never yell or squirt water: most cats simply learn to do it when you are not looking.",
                "more": [
                    ("ul", [
                        "Play for 10–15 minutes twice a day and always end with the cat catching the toy.",
                        "Place scratchers near the corner of the sofa your cat has already chosen; put a little catnip or a treat there if your cat is interested.",
                        "Move plants that are toxic to cats (lilies are particularly dangerous) out of reach, and give a pot of cat grass if your cat likes to chew.",
                    ]),
                ],
            },
            {
                "id": "separation-anxiety",
                "q": "Do automatic toys help with separation anxiety?",
                "answer": "They help with boredom, but they are not a fix for true separation anxiety. If your cat stops eating while you are gone, over-grooms, howls or urinates outside the tray, ask your vet or a feline behaviourist. Leaving an item that smells of you and practising short absences can help; for severe cases, your vet may recommend a plan.",
            },
        ],
        "products": [
            {"pid": "pulse", "why": "A 68 g interactive cat ball that rolls and swings a soft tail — three modes, an optional bird chirp you can switch off, and a five-minute rest between play. Street addresses only; no PO Boxes."},
            {"pid": "teaser", "why": "A feather teaser and laser dot on a self-moving wand, USB-powered; the feathers unclip when they have been played to death — $14."},
            {"pid": "tri-turntable", "why": "A battery-powered ABS triangle with a weighted ball and a sweeping feather — the game carries on after you sit down — $26."},
            {"pid": "tumbler", "why": "A treat-puzzle tumbler that drops a piece of kibble each time it turns over; twist the opening wider or narrower — $12.50."},
            {"pid": "window-nook", "why": "A wooden-framed hanging cat bed for a window or balcony, 44 × 18 cm, with a plush pad — a front-row seat for bird TV — $32."},
            {"pid": "timed-feeder", "why": "A timed pet feeder that portions dry food on a schedule, so a small meal lands while you are out — $46."},
        ],
        "products_sub": "The pieces that put the advice above to work while you are out. Prices are in USD; free shipping over $50, $4.95 below, tracked.",
        "faqs": [
            {"q": "Is it okay to leave my cat alone while I go to work?",
             "a": "Yes, most healthy adult cats are fine for an ordinary working day with fresh water, a clean tray, a quiet sleeping spot and something to do. Make sure a person can check in if you will be away overnight, and feed and play with your cat before and after work."},
            {"q": "Can I leave a laser toy running for my cat?",
             "a": "Automatic laser toys such as the Lumi Bear are fine for short sessions — it sweeps a red dot at five angles and two speeds, runs for fifteen minutes and rests for an hour and a half. Always let your cat catch a tangible toy afterwards so the chase has a finish, and put manual laser pointers away for supervised play."},
            {"q": "Do automatic cat toys need batteries or charging?",
             "a": "It varies by toy — the Triangle Turntable is battery-powered, Lure Pod is USB-powered and Lumi Bear takes four AA batteries or USB power (batteries not included). Check each product card before buying."},
            {"q": "Is it safe to leave a string toy out for my cat?",
             "a": "No. Strings, ribbons and feather wands can be swallowed or wrap around the tongue and are a common cause of emergency vet visits. Keep them for supervised play and put them away afterwards."},
            {"q": "My cat ignores every toy. What else can I try?",
             "a": "Try a different kind of play: food puzzles, a window perch, a cardboard box, or a wand toy in short sessions at dawn and dusk. Some cats only play in bursts and are not interested in automatic toys — a daily play session with you does more than any gadget."},
        ],
        "related": ["cat-drinking-water-fountain", "anxious-pet-sleep-better", "stop-cat-litter-tracking"],
    },
    # ------------------------------------------------------------------ 6
    {
        "slug": "dog-walk-travel-packing-list",
        "category": "Walks & Travel",
        "breadcrumb": "Dog walks and travel",
        "title": "What to Pack for Stress-Free Dog Walks and Travel",
        "card_title": "What to pack for stress-free dog walks and travel",
        "meta_title": "What to Pack for Stress-Free Dog Walks and Travel | HearthPaws",
        "meta_description": "A practical dog walking and travel packing list: harness and lead, water bottle and bowl, car safety and the extras that keep a trip calm — HearthPaws guide.",
        "excerpt": "The walk-bag essentials and the road-trip checklist — plus small habits that keep a dog calm in the car and on the lead.",
        "hero_img": "harness.jpg",
        "hero_alt": "The Trailhead Harness and Lead, a blue and mustard step-in dog harness",
        "lede": "The difference between a stroll and a stressful outing is usually what is in the bag. Here is a practical dog walk and travel packing list, plus the small habits that keep a dog calm in the car, on the lead and at a new place.",
        "quick_answer": "For a daily walk, pack a sturdy harness and lead, water and a collapsible bowl, poop bags, treats and ID tags. For a car ride or a weekend away, add a seatbelt tether or carrier, bowls, a bed or blanket that smells like home, food in daily portions, any medication, vaccination records and a basic pet first-aid kit.",
        "sections": [
            {
                "id": "walk-bag",
                "q": "What should be in a dog walking bag?",
                "answer": "The core kit fits in a small backpack or a pocket: a well-fitted harness and lead, a bottle of water and a collapsible bowl, poop bags, a handful of treats, and an ID tag on the collar with a current phone number. Add a towel in wet weather and a reflective collar or lead when walking at dusk.",
                "more": [
                    ("ul", [
                        "<strong>Harness and lead.</strong> The Trailhead Harness &amp; Lead ($12) is a soft nylon step-in harness that closes with one buckle, adjusts at the chest and neck, with a metal D-ring between the shoulders and a lined lead handle.",
                        "<strong>Water on the go.</strong> The TrailSip Bottle ($19) is an 800 ml bottle and bowl in one: flip the trough out, press once and water fills the cup; lift it and what your dog didn't drink runs back in. A lock stops the button being pressed inside a bag.",
                        "<strong>A bowl for food or a long drink.</strong> The Fold &amp; Go Bowl ($15) is two silicone bowls in one folding frame that closes to the size of a paperback, with a storage bag; the Trail Bowl ($12.50) presses flat and clips to a lead or bag.",
                        "<strong>Visibility.</strong> The Reflective Collar ($10) has reflective thread woven through nylon webbing, a rust-resistant clip and padding under the buckle — it reflects when light hits it, not in the dark, so it works alongside a torch or a light.",
                        "<strong>Safety on busy roads or in the car.</strong> The Bungee Lead ($13.50) is a 4–6 ft shock-absorbing lead with a car seatbelt buckle and reflective stitching.",
                    ]),
                ],
            },
            {
                "id": "travel-packing-list",
                "q": "What should you pack for a dog road trip or weekend away?",
                "answer": "Pack for the same routine your dog has at home — food, water, bowls, bed and medication first; then the travel gear: a seatbelt harness or carrier, a blanket, towels, ID records and a pet first-aid kit. Keep it in one bag so you do not hunt for the lead at the rest stop.",
                "more": [
                    ("table", ["Category", "What to pack"], [
                        ["Food & water", "Measured daily portions of the same food (plus a little extra), treats, 1–2 litres of water, collapsible bowls; the TrailSip Bottle for stops."],
                        ["Gear", "Harness and lead, spare lead clip, seatbelt tether or crash-tested carrier, a long line for safe recall practice (the Long Line, 4.5 m, $17 — a plain strap, not retractable), poop bags."],
                        ["Comfort", "A bed or blanket that smells of home, a familiar toy, a favourite treat; the Raincoat Lead ($17) in wet weather."],
                        ["Health", "Regular medication with a few days' extra, vaccination records, insurance details, tick and worm treatment, a basic pet first-aid kit (gauze, tape, saline, tick hook, tweezers, styptic powder)."],
                        ["Clean-up", "The Dry Towel ($11.50, 85% polyester / 15% nylon, quick-drying), paw wash cup, wipes, an old towel for the car seat."],
                    ]),
                ],
            },
            {
                "id": "calm-in-car",
                "q": "How do you keep a dog calm in the car?",
                "answer": "Secure your dog so it cannot move around the cabin — a seatbelt harness or carrier is safest — give short practice rides before the big trip, and keep the first hour calm and quiet. Stop every two to three hours for a toilet break, a drink and a short sniff, and never leave a dog alone in a parked car.",
                "more": [
                    ("ul", [
                        "Skip a big meal 1–2 hours before leaving; offer water at stops instead. A small plain treat helps some dogs with travel sickness.",
                        "Crack a window slightly for fresh air, keep the car cool, and cover leather seats with a towel or blanket.",
                        "Bring a familiar blanket to the car and use the same calm phrase each time you lift your dog in.",
                        "If your dog is very anxious or carsick, ask your vet before travelling.",
                    ]),
                ],
            },
            {
                "id": "harness-lead",
                "q": "Which harness or lead is best for walks?",
                "answer": "A well-fitted harness that sits across the chest and back spreads force over the body and lets you steer without pulling on the neck. Choose one that adjusts at more than one point and allows two fingers under every strap. For a dog that pulls hard, a harness plus reward-based loose-leash training is far kinder than a choke chain.",
                "more": [
                    ("ul", [
                        "Step-in: <strong>Trailhead Harness &amp; Lead</strong>, Step-In Harness and Saddle Harness all close with simple buckles and have a back D-ring.",
                        "For routine walks: the Everyday Lead and Stretch Lead fit the same clip; the Retract Lead (3 m) is handy in open space but avoid it for training or near traffic.",
                        "For recall practice: the <strong>Long Line</strong> (4.5 m) is a plain nylon strap — keep it in hand and never attach it to a collar in heavy traffic.",
                        "For cats: the <strong>Cat Harness</strong> ($12) is a lightweight polyester harness with a lead clip point for cats and small dogs; train indoors first.",
                    ]),
                ],
            },
            {
                "id": "new-place",
                "q": "How do you make a trip to a new place less stressful?",
                "answer": "Bring something that smells of home, keep your dog's first hour there quiet and on a lead, and let them sniff before you take them inside. Set up their bed in a quiet corner, keep meals and walks at their usual times, and give them an escape spot away from guests or other pets.",
                "more": [
                    ("ul", [
                        "Book a vet check and ask about travel or vaccination requirements well before you go.",
                        "Make sure the microchip details and ID tags have your current phone number.",
                        "For a first night in a hotel or a friend's house, keep a familiar blanket and a chew or lick mat to help them settle.",
                    ]),
                ],
            },
            {
                "id": "wet-weather",
                "q": "What about wet-weather walks and muddy paws?",
                "answer": "A raincoat that snaps on quickly keeps the worst of the weather off, and a quick-drying towel handles the rest. Wipe paws before they reach the hall floor — a cup of soft silicone bristles and water, then a towel, works well for small-to-medium paws.",
                "more": [
                    ("p", "The <strong>Raincoat Lead</strong> ($17) is a transparent PE-film raincoat that snaps onto a stainless-steel lead, 77 × 73 cm. The <strong>Paw Wash Cup</strong> ($15) is sized for small dogs and cats with paws up to 2 in and has a lanyard for the car."),
                ],
            },
            {
                "id": "hot-car",
                "q": "What should you do with a dog in a car on a hot day?",
                "answer": "Never leave a dog in a parked car, even for a minute with the window cracked — cars heat up quickly and dogs cannot cool down the way people do. If you are running an errand, leave your dog at home or take them inside where dogs are welcome.",
            },
        ],
        "products": [
            {"pid": "harness", "why": "A soft nylon step-in harness with one buckle, chest and neck adjustment, a metal D-ring between the shoulders and a lined lead handle — L, blue & mustard, $12."},
            {"pid": "bottle", "why": "An 800 ml bottle and water bowl in one: flip the trough out, press once, and what your dog doesn't drink runs back in — $19."},
            {"pid": "fold-bowl", "why": "Two silicone bowls in one folding frame that closes to the size of a paperback, with a storage bag — $15."},
            {"pid": "travel-bowl", "why": "A collapsible bowl that presses flat to a couple of centimetres and clips to a lead or bag; 19 cm — $12.50."},
            {"pid": "raincoat-lead", "why": "A transparent PE-film raincoat that snaps onto a stainless-steel lead, 77 × 73 cm, for wet-weather walks — $17."},
            {"pid": "bungee-lead", "why": "A 4–6 ft shock-absorbing bungee lead with a car seatbelt buckle and reflective stitching — $13.50."},
        ],
        "products_sub": "The HearthPaws gear that matches the packing list. Prices are in USD; free shipping over $50, $4.95 below, tracked.",
        "faqs": [
            {"q": "What should always be in a dog walking bag?",
             "a": "A harness and lead, water and a bowl, poop bags, treats, ID tags with a current phone number and — in the dark or wet — a reflective collar or lead and a towel."},
            {"q": "Do dogs need water on short walks?",
             "a": "On a short, cool walk most healthy dogs do not need water. On warm days, long walks or after lots of running, offer small sips every 20–30 minutes and let your dog stop when it has had enough."},
            {"q": "How do I stop my dog pulling on the lead?",
             "a": "Reward the behaviour you want: stop or turn when the lead goes tight, reward when your dog comes back to your side, and practise in a quiet place first. A well-fitted harness makes this easier; a trainer or behaviourist can help if pulling is long-standing."},
            {"q": "Is a retractable lead okay for walks?",
             "a": "A retractable lead is fine for open, safe spaces, but keep your dog close near roads, other dogs and cars. For training and crowded areas a fixed lead gives you more control."},
            {"q": "What should I pack for a dog's first night away from home?",
             "a": "Their own bed or a blanket that smells of home, the same food, a familiar toy, a water bowl and their usual bedtime routine. A first night can be unsettled anywhere — keep it quiet and expect extra toilet trips."},
        ],
        "related": ["anxious-pet-sleep-better", "groom-shedding-pets-at-home", "cat-drinking-water-fountain"],
    },
]

# fields that are plain text and must be escaped at render time
PLAIN_FIELDS = ("title", "meta_title", "meta_description", "excerpt", "lede", "quick_answer", "card_title")


# --------------------------------------------------------------------------
# html helpers
# --------------------------------------------------------------------------
def render_more(blocks):
    out = []
    for block in blocks or []:
        kind = block[0]
        if kind == "p":
            out.append(f"<p>{block[1]}</p>")
        elif kind == "h3":
            out.append(f"<h3>{block[1]}</h3>")
        elif kind in ("ul", "ol"):
            items = "".join(f"<li>{x}</li>" for x in block[1])
            out.append(f"<{kind}>{items}</{kind}>")
        elif kind == "callout":
            out.append(f'<div class="callout"><b>{block[1]}</b>{block[2]}</div>')
        elif kind == "table":
            heads = "".join(f"<th scope=\"col\">{esc(h)}</th>" for h in block[1])
            rows = "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in row) + "</tr>" for row in block[2])
            out.append(f'<div class="table-wrap"><table><thead><tr>{heads}</tr></thead><tbody>{rows}</tbody></table></div>')
        else:
            raise SystemExit(f"unknown block kind {kind}")
    return "\n".join(out)


def render_steps(steps):
    return '<ol class="steps">' + "".join(
        f"<li><b>{esc(t)}</b>{x}</li>" for t, x in steps
    ) + "</ol>"


def render_sections(guide):
    out = []
    for i, s in enumerate(guide["sections"], 1):
        parts = [f'<section class="qa" id="{esc(s["id"])}">',
                 f'<h2>{esc(s["q"])}</h2>',
                 f'<p class="answer">{esc(s["answer"])}</p>']
        if s.get("more"):
            parts.append(render_more(s["more"]))
        if s.get("steps"):
            parts.append(render_steps(s["steps"]))
        parts.append("</section>")
        out.append("\n".join(parts))
    return "\n".join(out)


def render_toc(guide):
    items = "".join(f'<li><a href="#{esc(s["id"])}">{esc(s["q"])}</a></li>' for s in guide["sections"])
    items += '<li><a href="#products">Products that help</a></li>'
    items += '<li><a href="#quick-questions">More quick questions</a></li>'
    items += '<li><a href="#related">Related guides</a></li>'
    return f'<ol>{items}</ol>'


def render_products(guide, cat):
    cards = []
    for item in guide["products"]:
        p = cat[item["pid"]]
        name_html = p["name"]
        name_plain = plain(p["name"])
        spec = product_spec(p)
        media = (f'<div class="pcard-media"><img src="../assets/{esc(p["img"])}" alt="{esc(name_plain)}" '
                 f'width="760" height="760" loading="lazy" decoding="async"></div>') if p["img"] \
            else f'<div class="pcard-media">{TILE_SVG}</div>'
        href = f'../index.html?view={esc(item["pid"])}#shop'
        cards.append(
            f'<a class="pcard" href="{href}" aria-label="{esc(name_plain)} — view in the HearthPaws store">'
            f'{media}'
            f'<div class="pcard-body">'
            f'<p class="pcard-cat">{esc(CATS[p["cat"]])}</p>'
            f'<h3>{name_html}</h3>'
            f'<p class="pcard-spec">{esc(spec)}</p>'
            f'<p class="pcard-why">{esc_allow(item["why"])}</p>'
            f'<span class="pcard-cta">View in store →</span>'
            f'</div></a>'
        )
    sub = f'<p class="sub">{esc(guide["products_sub"])}</p>' if guide.get("products_sub") else ""
    return (
        '<section class="gblock" id="products">'
        '<h2>Products that make it easier</h2>'
        f'{sub}'
        f'<div class="pgrid">{"".join(cards)}</div>'
        '<p class="pcard-note">Every product link opens that item in the HearthPaws store, where you can choose the variant and add it to your cart. '
        'All sales are final; check the measurements on the product card before ordering.</p>'
        '</section>'
    )


def render_faqs(guide):
    items = "".join(
        f'<div class="qq-item"><h3>{esc(q["q"])}</h3><p>{esc(q["a"])}</p></div>'
        for q in guide["faqs"]
    )
    return (
        '<section class="gblock" id="quick-questions">'
        '<h2>More quick questions</h2>'
        f'<div class="qq">{items}</div>'
        '</section>'
    )


def render_related(guide, by_slug):
    cards = []
    for slug in guide["related"]:
        g = by_slug[slug]
        cards.append(
            f'<a class="rel-card" href="./{esc(slug)}.html">'
            f'<img src="../assets/{esc(g["hero_img"])}" alt="" width="116" height="116" loading="lazy" decoding="async">'
            f'<span><b>{esc(g["title"])}</b><small>Read the guide →</small></span>'
            f'</a>'
        )
    return (
        '<section class="gblock" id="related" style="border-bottom:0">'
        '<h2>Related pet care guides</h2>'
        f'<div class="related">{"".join(cards)}</div>'
        '</section>'
    )


def guide_jsonld(guide):
    url = SITE + "guides/" + guide["slug"] + ".html"
    org = {"@type": "Organization", "name": "HearthPaws", "url": SITE,
           "logo": {"@type": "ImageObject", "url": SITE + "logo-512.png"}}
    questions = []
    for s in guide["sections"]:
        questions.append({"@type": "Question", "name": s["q"],
                          "acceptedAnswer": {"@type": "Answer", "text": s["answer"]}})
    for q in guide["faqs"]:
        questions.append({"@type": "Question", "name": q["q"],
                          "acceptedAnswer": {"@type": "Answer", "text": q["a"]}})
    graph = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Article",
                "@id": url + "#article",
                "headline": guide["title"],
                "description": guide["meta_description"],
                "url": url,
                "mainEntityOfPage": {"@id": url},
                "image": [SITE + "assets/" + guide["hero_img"]],
                "datePublished": TODAY,
                "dateModified": TODAY,
                "inLanguage": "en",
                "author": org,
                "publisher": org,
                "isPartOf": {"@type": "WebSite", "name": "HearthPaws", "url": SITE},
                "about": [{"@type": "Thing", "name": guide["category"] + " — pet care"}],
                "speakable": {"@type": "SpeakableSpecification",
                              "cssSelector": [".quick-answer p:last-child", "h1"]},
            },
            {
                "@type": "FAQPage",
                "@id": url + "#faq",
                "url": url,
                "inLanguage": "en",
                "isPartOf": {"@id": url + "#article"},
                "mainEntity": questions,
            },
            {
                "@type": "BreadcrumbList",
                "@id": url + "#breadcrumb",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "HearthPaws", "item": SITE},
                    {"@type": "ListItem", "position": 2, "name": "Pet Care Guides", "item": SITE + "guides/"},
                    {"@type": "ListItem", "position": 3, "name": guide["title"], "item": url},
                ],
            },
        ],
    }
    return json.dumps(graph, ensure_ascii=False, separators=(",", ":"))


def header(active="guides"):
    return (
        '<header class="ghead">\n'
        '  <div class="ghead-in">\n'
        f'    <a class="glogo" href="../index.html" aria-label="HearthPaws home">{LOGO_SVG}<span><b>Hearth</b>Paws</span></a>\n'
        '    <nav class="gnav" aria-label="Site">\n'
        '      <a href="./index.html" aria-current="page"><span class="glong">Pet Care Guides</span><span class="gshort">Guides</span></a>\n'
        '      <a href="../index.html#shop">Shop</a>\n'
        '      <a href="../index.html#track">Track Order</a>\n'
        '    </nav>\n'
        '  </div>\n'
        '</header>'
    )


def footer():
    return (
        '<footer class="gfoot">\n'
        '  <div class="gwrap gfoot-in">\n'
        '    <div>\n'
        f'      <a class="glogo glogo-light" href="../index.html" aria-label="HearthPaws home">{LOGO_SVG}<span><b>Hearth</b>Paws</span></a>\n'
        '      <p>Premium comfort for the pets who wait for you. 95 pieces, honest measurements, tracked from our fulfilment partner.</p>\n'
        '    </div>\n'
        '    <nav class="gfoot-links" aria-label="Footer">\n'
        '      <a href="../index.html#shop">Shop all products</a>\n'
        '      <a href="./index.html">Pet Care Guides</a>\n'
        '      <a href="../index.html#faqs">FAQs</a>\n'
        '      <a href="../index.html#track">Track Order</a>\n'
        '      <a href="mailto:chaeminleeandrew@gmail.com">chaeminleeandrew@gmail.com</a>\n'
        '    </nav>\n'
        '  </div>\n'
        '  <div class="gwrap gfoot-bottom">&copy; 2026, HearthPaws. &middot; USD &middot; Ships to US, CA, UK, JP, SG, AU &amp; KR &middot; All sales are final.</div>\n'
        '</footer>'
    )


FAVICONS = (
    '<link rel="icon" href="/favicon.ico" sizes="16x16 32x32 48x48">\n'
    '<link rel="icon" href="/favicon.svg" type="image/svg+xml" sizes="any">\n'
    '<link rel="icon" href="/favicon-48x48.png" type="image/png" sizes="48x48">\n'
    '<link rel="icon" href="/favicon-192x192.png" type="image/png" sizes="192x192">\n'
    '<link rel="apple-touch-icon" href="/apple-touch-icon.png">\n'
    '<meta name="theme-color" content="#ea7808">'
)

GOATCOUNTER = ('<script data-goatcounter="https://hearthpaws.goatcounter.com/count" async '
               'src="https://gc.zgo.at/count.js"></script>')


def page_shell(title, description, canonical, extra_head, body):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{esc(canonical)}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="HearthPaws">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{esc(canonical)}">
<meta name="twitter:card" content="summary_large_image">
{FAVICONS}
<link rel="stylesheet" href="../assets/guides.css">
{extra_head}
</head>
<body>
{body}
{GOATCOUNTER}
</body>
</html>
"""


def build_guide_page(guide, by_slug, cat):
    url = SITE + "guides/" + guide["slug"] + ".html"
    og_image = SITE + "assets/" + guide["hero_img"]
    extra = (
        f'<meta property="og:image" content="{esc(og_image)}">\n'
        f'<script type="application/ld+json">\n{guide_jsonld(guide)}\n</script>'
    )

    hero = f'''
<div class="gwrap">
  <nav class="crumbs" aria-label="Breadcrumb">
    <a href="../index.html">Home</a><span aria-hidden="true">&rsaquo;</span>
    <a href="./index.html">Pet Care Guides</a><span aria-hidden="true">&rsaquo;</span>
    <span aria-current="page">{esc(guide["breadcrumb"])}</span>
  </nav>
  <header class="ghero">
    <div>
      <p class="eyebrow">Pet Care Q&amp;A Guide &middot; {esc(guide["category"])}</p>
      <h1>{esc(guide["title"])}</h1>
      <p class="gmeta">By HearthPaws &middot; Updated {DATE_HUMAN} &middot; {guide["read_min"]} min read</p>
      <p class="glede">{esc(guide["lede"])}</p>
    </div>
    <figure class="ghero-media"><img src="../assets/{esc(guide["hero_img"])}" alt="{esc(guide["hero_alt"])}" width="760" height="760" fetchpriority="high"></figure>
  </header>
  <aside class="quick-answer" aria-label="Quick answer">
    <p class="qa-label">Quick answer</p>
    <p>{esc(guide["quick_answer"])}</p>
  </aside>
</div>'''

    body_main = f'''
<main id="main">
{hero}
  <div class="gwrap">
    <div class="glayout">
      <nav class="toc" aria-label="On this page">
        <p class="toc-title">On this page</p>
        {render_toc(guide)}
        <p class="toc-title" style="margin-top:16px">Shop the range</p>
        <div class="toc-shop"><a href="../index.html#shop">All 95 HearthPaws products &rarr;</a></div>
      </nav>
      <article class="garticle">
        {render_sections(guide)}
        {render_products(guide, cat)}
        {render_faqs(guide)}
        {render_related(guide, by_slug)}
        <div class="gcta">
          <div>
            <h2>Premium comfort for the pets who wait for you.</h2>
            <p>95 products for cats and dogs &middot; Free shipping over $50, $4.95 below &middot; Tracked delivery to 7 countries &middot; PayPal checkout.</p>
          </div>
          <div style="display:flex;flex-wrap:wrap;gap:10px">
            <a class="gbtn" href="../index.html#shop">Shop best sellers</a>
            <a class="gbtn ghost" href="./index.html">All pet care guides</a>
          </div>
        </div>
        <p class="gdisclaimer">This guide is general pet-care information, not veterinary advice. If your pet is unwell, hurt or behaving very differently, contact your veterinarian. Prices and product details were checked on {DATE_HUMAN} and match the HearthPaws store; see the product card in the store for the current price and measurements.</p>
      </article>
    </div>
  </div>
</main>
{footer()}'''
    body = header() + "\n" + body_main
    return page_shell(guide["meta_title"], guide["meta_description"], url, extra, body)


def hub_jsonld(cat):
    items = []
    for i, g in enumerate(GUIDES, 1):
        items.append({
            "@type": "ListItem",
            "position": i,
            "name": g["title"],
            "url": SITE + "guides/" + g["slug"] + ".html",
        })
    graph = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "CollectionPage",
                "@id": SITE + "guides/#page",
                "name": "Pet Care Q&A Guides",
                "description": "Practical, question-led pet care guides for cat and dog owners from HearthPaws — direct answers first, then the detail and the products that help.",
                "url": SITE + "guides/",
                "inLanguage": "en",
                "isPartOf": {"@type": "WebSite", "name": "HearthPaws", "url": SITE},
                "mainEntity": {
                    "@type": "ItemList",
                    "numberOfItems": len(GUIDES),
                    "itemListOrder": "https://schema.org/ItemListOrderAscending",
                    "itemListElement": items,
                },
            },
            {
                "@type": "BreadcrumbList",
                "@id": SITE + "guides/#breadcrumb",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "HearthPaws", "item": SITE},
                    {"@type": "ListItem", "position": 2, "name": "Pet Care Guides", "item": SITE + "guides/"},
                ],
            },
        ],
    }
    return json.dumps(graph, ensure_ascii=False, separators=(",", ":"))


def build_hub(cat):
    cards = []
    for g in GUIDES:
        cards.append(
            f'<a class="gcard" href="./{esc(g["slug"])}.html">'
            f'<div class="gcard-media"><img src="../assets/{esc(g["hero_img"])}" alt="{esc(g["hero_alt"])}" '
            f'width="760" height="760" loading="lazy" decoding="async"></div>'
            f'<div class="gcard-body">'
            f'<span class="gcard-tag">{esc(g["category"])}</span>'
            f'<h2>{esc(g["card_title"])}</h2>'
            f'<p>{esc(g["excerpt"])}</p>'
            f'<span class="gcard-more">Read the guide →</span>'
            f'</div></a>'
        )
    extra = (
        f'<meta property="og:image" content="{SITE}assets/fountain-life.jpg">\n'
        f'<script type="application/ld+json">\n{hub_jsonld(cat)}\n</script>'
    )
    body = f'''{header()}
<main id="main">
  <div class="gwrap">
    <nav class="crumbs" aria-label="Breadcrumb">
      <a href="../index.html">Home</a><span aria-hidden="true">&rsaquo;</span>
      <span aria-current="page">Pet Care Guides</span>
    </nav>
    <header class="hub-hero">
      <p class="eyebrow">Pet Care Q&amp;A Guides</p>
      <h1>Pet Care Q&amp;A Guides</h1>
      <p>Straight answers to the questions cat and dog owners ask most — how to get a cat to drink more water, stop litter tracking, help an anxious pet sleep, groom a shedding coat, keep an indoor cat busy, and pack for a calm walk or trip. Each guide gives you the short answer first, then the detail, and links to the HearthPaws products that help.</p>
      <p class="gmeta">By HearthPaws &middot; Updated {DATE_HUMAN} &middot; 6 guides</p>
    </header>
    <div class="hub-grid">
      {"".join(cards)}
    </div>
    <p class="gdisclaimer">These guides are general pet-care information, not veterinary advice. If your pet is unwell or you are worried, contact your veterinarian. Prices and product details were checked on {DATE_HUMAN} and match the HearthPaws store.</p>
  </div>
</main>
{footer()}'''
    return page_shell(
        "Pet Care Q&A Guides — Plain Answers for Cat & Dog Owners | HearthPaws",
        "Practical pet care Q&A guides from HearthPaws: cat hydration, litter tracking, anxious pets and sleep, grooming shedding pets, indoor cat play and dog walk packing lists.",
        SITE + "guides/",
        extra,
        body,
    )


def main():
    cat = load_catalog()
    by_slug = {g["slug"]: g for g in GUIDES}
    os.makedirs(GUIDES_DIR, exist_ok=True)

    manifest = {"updated": TODAY, "guides": []}
    for g in GUIDES:
        # read time from visible words (quick answer + answers + extra blocks)
        words = len(g["quick_answer"].split()) + len(g["lede"].split())
        for s in g["sections"]:
            words += len(s["q"].split()) + len(s["answer"].split())
            for b in s.get("more", []):
                if b[0] in ("p", "h3"):
                    words += len(plain(b[1]).split())
                elif b[0] in ("ul", "ol"):
                    words += sum(len(plain(x).split()) for x in b[1])
                elif b[0] == "callout":
                    words += len(plain(b[1] + " " + b[2]).split())
                elif b[0] == "table":
                    words += sum(len(str(c).split()) for row in b[2] for c in row)
            for t, x in s.get("steps", []):
                words += len(plain(t + " " + x).split())
        for q in g["faqs"]:
            words += len(q["q"].split()) + len(q["a"].split())
        g["read_min"] = max(4, round(words / 190))

        open(os.path.join(GUIDES_DIR, g["slug"] + ".html"), "w", encoding="utf-8").write(
            build_guide_page(g, by_slug, cat)
        )
        questions = [{"q": s["q"], "a": s["answer"]} for s in g["sections"]]
        questions += [{"q": q["q"], "a": q["a"]} for q in g["faqs"]]
        manifest["guides"].append({
            "slug": g["slug"],
            "url": SITE + "guides/" + g["slug"] + ".html",
            "path": "guides/" + g["slug"] + ".html",
            "title": g["title"],
            "card_title": g["card_title"],
            "category": g["category"],
            "excerpt": g["excerpt"],
            "meta_description": g["meta_description"],
            "hero_img": g["hero_img"],
            "hero_alt": g["hero_alt"],
            "read_min": g["read_min"],
            "updated": TODAY,
            "questions": questions[:5],
            "all_questions": [q["q"] for q in questions],
        })

    open(os.path.join(GUIDES_DIR, "index.html"), "w", encoding="utf-8").write(build_hub(cat))
    open(os.path.join(GUIDES_DIR, "guides.json"), "w", encoding="utf-8").write(
        json.dumps(manifest, ensure_ascii=False, indent=1)
    )
    print(f"built {len(GUIDES)} guides + hub in {GUIDES_DIR}")


if __name__ == "__main__":
    main()

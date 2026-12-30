#!/usr/bin/env python3
"""
Seatle Tours & Travel Africa - static page builder.

1. Rewrites every menu / card / footer link in index.html to real pages.
2. Removes the temporary "presentation mode" navigation blocks in js/main.js
   and wires the hero search + enquiry forms to the new pages.
3. Generates all inner pages reusing the exact header / footer markup of
   index.html so every page shares the same chrome.

Run:  python3 tools/build_pages.py
"""

import os
import re
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IDX = os.path.join(ROOT, "index.html")
JS = os.path.join(ROOT, "js", "main.js")

WA = "https://wa.me/256784312741"
HERO_IMG = "images/WhatsApp Image 2026-12-20 at 2.31.35 PM (2).jpeg"

IMG = {
    "gorilla": "images/WhatsApp Image 2025-12-13 at 1.29.03 PM (1).jpeg",
    "murchison": "images/WhatsApp Image 2025-12-13 at 1.29.04 PM (1).jpeg",
    "queen": "images/WhatsApp Image 2025-12-13 at 1.29.05 PM (1).jpeg",
    "serengeti": "images/WhatsApp Image 2025-12-13 at 1.29.06 PM (1).jpeg",
    "mara": "images/WhatsApp Image 2025-12-13 at 1.29.07 PM (1).jpeg",
    "zanzibar": "images/WhatsApp Image 2025-12-13 at 1.29.08 PM (1).jpeg",
    "rwanda_gorilla": "images/WhatsApp Image 2025-12-13 at 1.29.03 PM (2).jpeg",
    "uganda_complete": "images/WhatsApp Image 2025-12-13 at 1.29.04 PM (3).jpeg",
    "exp_gorilla": "images/WhatsApp Image 2025-12-13 at 1.29.03 PM (3).jpeg",
    "exp_chimp": "images/WhatsApp Image 2025-12-13 at 1.29.05 PM (3).jpeg",
    "exp_game": "images/WhatsApp Image 2025-12-13 at 1.29.05 PM (4).jpeg",
    "exp_boat": "images/WhatsApp Image 2025-12-13 at 1.29.06 PM (3).jpeg",
    "exp_culture": "images/WhatsApp Image 2025-12-13 at 1.29.07 PM (3).jpeg",
    "exp_beach": "images/WhatsApp Image 2026-12-20 at 2.31.33 PM.jpeg",
    "dest_uganda": "images/WhatsApp Image 2026-12-20 at 2.31.28 PM (1).jpeg",
    "dest_rwanda": "images/WhatsApp Image 2026-12-20 at 2.31.29 PM (1).jpeg",
    "dest_kenya": "images/WhatsApp Image 2026-12-20 at 2.31.30 PM (1).jpeg",
    "dest_tanzania": "images/WhatsApp Image 2026-12-20 at 2.31.31 PM.jpeg",
    "dest_zanzibar": "images/WhatsApp Image 2026-12-20 at 2.31.33 PM.jpeg",
    "blog1": "images/WhatsApp Image 2025-12-13 at 1.29.03 PM.jpeg",
    "blog2": "images/WhatsApp Image 2025-12-13 at 1.29.05 PM.jpeg",
    "blog3": "images/WhatsApp Image 2026-12-20 at 2.31.36 PM (2).jpeg",
    "blog_h": "images/WhatsApp Image 2025-12-13 at 1.29.04 PM (3).jpeg",
    "blog_q": "images/WhatsApp Image 2025-12-13 at 1.29.05 PM (2).jpeg",
}

GALLERY = [
    ("images/WhatsApp Image 2025-12-13 at 1.29.02 PM.jpeg", "Safari Wildlife"),
    ("images/WhatsApp Image 2025-12-13 at 1.29.03 PM (2).jpeg", "Mountain Gorillas"),
    ("images/WhatsApp Image 2025-12-13 at 1.29.04 PM (3).jpeg", "Safari Landscape"),
    ("images/WhatsApp Image 2025-12-13 at 1.29.05 PM (2).jpeg", "Wildlife Close-up"),
    ("images/WhatsApp Image 2025-12-13 at 1.29.06 PM (2).jpeg", "Safari Adventure"),
    ("images/WhatsApp Image 2025-12-13 at 1.29.07 PM (2).jpeg", "African Sunset"),
    ("images/WhatsApp Image 2026-12-20 at 2.31.34 PM (1).jpeg", "Safari Experience"),
    ("images/WhatsApp Image 2026-12-20 at 2.31.35 PM (2).jpeg", "Wildlife Safari"),
    ("images/WhatsApp Image 2026-12-20 at 2.31.28 PM (2).jpeg", "Lake Islands"),
    ("images/WhatsApp Image 2026-12-20 at 2.31.29 PM (2).jpeg", "Rwanda Landscapes"),
    ("images/WhatsApp Image 2026-12-20 at 2.31.30 PM (2).jpeg", "Kenya Safari Plains"),
    ("images/WhatsApp Image 2026-12-20 at 2.31.36 PM (1).jpeg", "Safari Sunset"),
    ("images/WhatsApp Image 2025-12-13 at 1.29.03 PM (3).jpeg", "Gorilla Encounter"),
    ("images/WhatsApp Image 2025-12-13 at 1.29.05 PM (3).jpeg", "Chimpanzee Tracking"),
    ("images/WhatsApp Image 2025-12-13 at 1.29.06 PM (3).jpeg", "Boat Safari"),
    ("images/WhatsApp Image 2025-12-13 at 1.29.07 PM (3).jpeg", "Cultural Visit"),
    ("images/WhatsApp Image 2025-12-13 at 1.29.08 PM.jpeg", "Beach Landscapes"),
    ("images/WhatsApp Image 2026-12-20 at 2.31.35 PM (3).jpeg", "Safari Moments"),
]

# --------------------------------------------------------------------------
# Page / tour / destination / experience registries
# --------------------------------------------------------------------------

TOURS = [
    dict(key="gorilla", page="tour-gorilla-trekking-bwindi.html", img="gorilla",
         title="Gorilla Trekking Bwindi", badge="Up to 15% savings",
         days=3, group="Max 8 Guests", dest="Bwindi Impenetrable Forest, Uganda",
         price=("1,500", None), country="uganda", type="gorilla",
         blurb="Trek through the misty rainforest of Bwindi Impenetrable National Park and spend a full hour face to face with a wild mountain gorilla family, guided by local trackers and porters."),
    dict(key="murchison", page="tour-murchison-falls.html", img="murchison",
         title="Murchison Falls Safari", badge="Best Seller",
         days=4, group="Max 8 Guests", dest="Murchison Falls National Park, Uganda",
         price=("1,200", "1,800"), country="uganda", type="wildlife",
         blurb="Game drives across the savannah, a boat cruise on the Nile to the foot of the falls, and the dramatic viewpoint where the whole river squeezes through a seven-metre gorge."),
    dict(key="queen", page="tour-queen-elizabeth.html", img="queen",
         title="Queen Elizabeth Safari", badge=None,
         days=5, group="Max 8 Guests", dest="Queen Elizabeth National Park, Kyambura Gorge",
         price=("1,400", "2,000"), country="uganda", type="wildlife",
         blurb="Tree-climbing lions of Ishasha, a boat safari on the Kazinga Channel packed with hippos and birds, and chimpanzee tracking in the Kyambura Gorge."),
    dict(key="serengeti", page="tour-serengeti.html", img="serengeti",
         title="Serengeti Safari Adventure", badge=None,
         days=7, group="Max 8 Guests", dest="Serengeti National Park, Ngorongoro Crater",
         price=("2,500", "4,000"), country="tanzania", type="wildlife",
         blurb="The endless plains of the Serengeti, the Big Five, the great wildebeest migration and a descent into the wildlife-packed Ngorongoro Crater."),
    dict(key="mara", page="tour-maasai-mara.html", img="mara",
         title="Maasai Mara Safari", badge="Best Seller",
         days=6, group="Max 8 Guests", dest="Maasai Mara National Reserve, Kenya",
         price=("2,200", "3,500"), country="kenya", type="wildlife",
         blurb="Kenya's flagship reserve: big cat sightings, the migration river crossings on the Mara River and optional Maasai village cultural visits."),
    dict(key="zanzibar", page="tour-zanzibar-beach.html", img="zanzibar",
         title="Zanzibar Beach Holiday", badge=None,
         days=5, group="Max 12 Guests", dest="Stone Town, Nungwi Beach, Spice Plantations",
         price=("800", "1,500"), country="zanzibar", type="beach",
         blurb="White-sand beaches, turquoise water, a spice plantation tour, dhow sunset cruises and the winding lanes of historic Stone Town."),
    dict(key="rwanda_gorilla", page="tour-rwanda-gorilla.html", img="rwanda_gorilla",
         title="Rwanda Gorilla Trekking", badge=None,
         days=4, group="Max 8 Guests", dest="Volcanoes National Park, Kigali",
         price=("1,800", "3,000"), country="rwanda", type="gorilla",
         blurb="Gorilla trekking in Volcanoes National Park with the golden monkey trek and Kigali city tour including the Genocide Memorial."),
    dict(key="uganda_complete", page="tour-uganda-complete.html", img="uganda_complete",
         title="Uganda Complete Safari", badge=None,
         days=10, group="Max 12 Guests", dest="Bwindi, Murchison Falls, Queen Elizabeth Park",
         price=("3,500", "5,500"), country="uganda", type="wildlife",
         blurb="The best of Uganda in one journey: Murchison Falls, Kibale chimpanzees, Queen Elizabeth, Bwindi gorillas and Lake Bunyonyi."),
]
TOURS_BY_KEY = {t["key"]: t for t in TOURS}

DESTS = [
    dict(key="uganda", name="Uganda", page="destination-uganda.html", img="dest_uganda",
         badge="Most Popular", best="Year-round", packages="12 safari packages",
         price="1,500", label="Uganda",
         blurb="Uganda is the Pearl of Africa: more than half of the world's mountain gorillas, chimpanzee forests, the mighty Nile at Murchison Falls, savannah parks such as Queen Elizabeth and Kidepo, and the islands of Lake Victoria and Lake Bunyonyi.",
         highlights=[("Gorillas & Primates", "Bwindi Impenetrable Forest and Mgahinga protect more than half of the world's remaining mountain gorillas, and Kibale Forest is home to over 1,500 chimpanzees."),
                      ("The Nile & Murchison Falls", "Watch the world's longest river force its way through a narrow gorge and drop 43 metres in a thunderous plume of mist."),
                      ("Savannah Game Parks", "Queen Elizabeth, Murchison Falls and Kidepo offer classic Big Five game drives with tree-climbing lions in Ishasha.")],
         tours=["gorilla", "murchison", "queen", "uganda_complete"]),
    dict(key="rwanda", name="Rwanda", page="destination-rwanda.html", img="dest_rwanda",
         badge=None, best="June-September", packages="8 safari packages",
         price="1,800", label="Rwanda",
         blurb="Rwanda pairs gorilla trekking in the misty Virunga volcanoes with clean, safe travel, tea plantations, Nyungwe Forest canopy walks and the vibrant capital Kigali.",
         highlights=[("Volcanoes National Park", "Gorilla families roam the forested slopes of the Virunga Massif alongside golden monkeys and Dian Fossey's legacy."),
                      ("Nyungwe Forest", "East Africa's largest montane rainforest with a canopy walkway and thirteen primate species including chimpanzees."),
                      ("Kigali City", "One of Africa's cleanest and safest capitals, with moving memorial sites, craft markets and great food.")],
         tours=["rwanda_gorilla"]),
    dict(key="kenya", name="Kenya", page="destination-kenya.html", img="dest_kenya",
         badge="Best Seller", best="July-October", packages="10 safari packages",
         price="1,200", label="Kenya",
         blurb="Kenya is the classic safari image: the Maasai Mara's big cats and migration crossings, flamingo lakes in the Rift Valley, Mount Kenya and Maasai culture.",
         highlights=[("Maasai Mara", "Big cat country and stage of the great wildebeest migration river crossings between July and October."),
                      ("Rift Valley Lakes", "Lake Nakuru and Lake Naivasha draw rhinos, flamingos, hippos and hundreds of bird species."),
                      ("Maasai Culture", "Visit Maasai villages and schools supported by community tourism revenue.")],
         tours=["mara"]),
    dict(key="tanzania", name="Tanzania", page="destination-tanzania.html", img="dest_tanzania",
         badge=None, best="June-October", packages="9 safari packages",
         price="1,400", label="Tanzania",
         blurb="Tanzania holds the Serengeti's endless plains, the wildlife amphitheatre of the Ngorongoro Crater, Kilimanjaro and the spice island of Zanzibar just offshore.",
         highlights=[("Serengeti", "Two million migrating wildebeest and zebra move across the plains in one of nature's greatest spectacles."),
                      ("Ngorongoro Crater", "The world's largest intact volcanic caldera hosts a permanent density of Big Five wildlife."),
                      ("Kilimanjaro", "Africa's highest mountain can be climbed on guided routes from five to nine days.")],
         tours=["serengeti"]),
    dict(key="zanzibar", name="Zanzibar", page="destination-zanzibar.html", img="dest_zanzibar",
         badge=None, best="June-October", packages="6 beach packages",
         price="800", label="Zanzibar",
         blurb="Zanzibar combines powder-white beaches and turquoise water with Swahili history in Stone Town, spice farms and dhow sunset cruises, the perfect safari finish.",
         highlights=[("Beaches", "Nungwi, Kendwa, Paje and Michamvi offer swimming, snorkelling, diving and kite surfing."),
                      ("Stone Town", "A UNESCO-listed Swahili old town of carved doors, spice markets and sunset dhows."),
                      ("Spice & Island Tours", "Visit clove and vanilla plantations, Prison Island tortoises and dolphin safaris.")],
         tours=["zanzibar"]),
]
DESTS_BY_KEY = {d["key"]: d for d in DESTS}

EXPS = [
    dict(key="gorilla", name="Gorilla Trekking", page="experience-gorilla-trekking.html",
         img="exp_gorilla", title="Gorilla Trekking",
         blurb="Encounter endangered mountain gorillas in their natural habitat in Bwindi, Mgahinga and Volcanoes National Park.",
         long="Gorilla trekking is one of Africa's most extraordinary wildlife encounters. Accompanied by experienced trackers and armed rangers, you hike through dense tropical forest until you reach a habituated gorilla family, then spend one unforgettable hour just metres away while the silverback watches over his group. Uganda's Bwindi Impenetrable Forest and Mgahinga Gorilla National Park host more than half of the world's remaining mountain gorillas, while Rwanda's Volcanoes National Park offers shorter drives from Kigali and steeper volcanic trails. Permits are required and sell out in high season, so book early.",
         tours=["gorilla", "rwanda_gorilla", "uganda_complete"]),
    dict(key="chimp", name="Chimpanzee Trekking", page="experience-chimpanzee-trekking.html",
         img="exp_chimp", title="Chimpanzee Tracking",
         blurb="Follow wild chimpanzee families through the rainforest with experienced guides and trackers.",
         long="Kibale Forest National Park in western Uganda is the world's best place to see wild chimpanzees, with over 1,500 individuals and very high sighting success rates. Chimpanzee habituation experiences let you spend a full day with researchers following a family as they feed, patrol and call across the canopy. Kyambura Gorge in Queen Elizabeth National Park and Nyungwe Forest in Rwanda also offer chimpanzee tracking alongside other primates such as colobus monkeys, mangabeys and olive baboons.",
         tours=["queen", "uganda_complete"]),
    dict(key="game", name="Game Drives", page="experience-game-drives.html",
         img="exp_game", title="Classic Game Drives",
         blurb="Explore savannah parks in search of lions, elephants, leopards, buffalo and the Big Five.",
         long="Game drives are the heart of every classic safari. Our guides take you out in customised 4x4 safari vehicles during the cool morning and late afternoon hours when predators are most active. In Uganda, Queen Elizabeth and Murchison Falls parks deliver elephants, buffalo, giraffes, hippos and famous tree-climbing lions; in Kenya the Maasai Mara adds cheetah and abundant big cats; and in Tanzania the Serengeti plains and Ngorongoro Crater host the great migration and a remarkable density of wildlife year-round.",
         tours=["murchison", "queen", "mara", "serengeti"]),
    dict(key="boat", name="Boat Safaris", page="experience-boat-safaris.html",
         img="exp_boat", title="Boat Safaris",
         blurb="Cruise the Nile and the Kazinga Channel past hippos, crocodiles, elephants and water birds.",
         long="A boat safari is the most relaxing way to watch wildlife. On the Kazinga Channel in Queen Elizabeth National Park you drift between banks lined with hippos, Nile crocodiles, bathing buffalo and elephants, with some of the richest birdlife in East Africa overhead. On the Victoria Nile in Murchison Falls National Park, the launch cruise runs upstream to the base of the falls, past shoebill habitat in the delta. Sunset cruises on Lake Bunyonyi and dhow cruises in Zanzibar round out the water experiences we offer.",
         tours=["murchison", "queen", "uganda_complete"]),
    dict(key="culture", name="Cultural Tours", page="experience-cultural-tours.html",
         img="exp_culture", title="Cultural Tours",
         blurb="Meet local communities and experience royal heritage, village life and living traditions.",
         long="East Africa's cultures are as rich as its wildlife. In Uganda, visit the Kasubi Royal Tombs and royal heritage sites of the Buganda kingdom, meet the Batwa forest people near Bwindi, or experience the Imbalu initiation traditions of the Bamasaaba around Mount Elgon. In Rwanda and Tanzania, community cooperatives welcome visitors for basket weaving, banana beer and coffee tours, while in Kenya and Zanzibar you can spend time with Maasai communities and explore Swahili spice heritage in Stone Town.",
         tours=["mara", "zanzibar", "uganda_complete"]),
    dict(key="beach", name="Beach Holidays", page="experience-beach-holidays.html",
         img="exp_beach", title="Beach Holidays",
         blurb="Relax on Zanzibar's white-sand beaches with spice tours, snorkelling and dhow cruises.",
         long="After gorilla trekking or long game drives, the beaches of Zanzibar are the perfect finish. Swim in the shallows of Nungwi and Kendwa, snorkel or dive the Mnemba reef, watch the fishermen's dhows at sunset, and explore Stone Town's spice markets and carved wooden doors. Trips can be planned for families, honeymooners or divers, and combined with any mainland safari through a short domestic flight.",
         tours=["zanzibar"]),
]

BLOGS = [
    dict(key="gorilla_timing", page="blog-gorilla-best-time.html", img="blog1",
         title="Best Time to Visit Uganda for Gorilla Trekking",
         category="GORILLA GUIDE", excerpt="Permit availability, trail conditions and weather month by month, so you can pick the perfect dates for Bwindi and Mgahinga."),
    dict(key="packing", page="blog-safari-packing-list.html", img="blog2",
         title="What to Pack for an African Safari",
         category="TRAVEL TIPS", excerpt="Neutral clothing, broken-in boots, binoculars and the small essentials our guides recommend for gorilla treks and game drives."),
    dict(key="ug_vs_rw", page="blog-uganda-vs-rwanda-gorillas.html", img="blog3",
         title="Uganda vs Rwanda: Which Gorilla Trek Is Right for You?",
         category="PLANNING", excerpt="Cost, trek length, scenery and permit differences compared, so you can choose between Bwindi and Volcanoes National Park."),
]

# --------------------------------------------------------------------------
# Small markup helpers (match the classes already styled in style.css)
# --------------------------------------------------------------------------

ICON_TIME = ('<svg class="spec-icon" width="16" height="16" viewBox="0 0 16 16" fill="none">'
             '<circle cx="8" cy="8" r="6.5" stroke="currentColor"></circle>'
             '<path d="M8 4v4l3 2" stroke="currentColor" stroke-linecap="round"></path></svg>')
ICON_PIN = ('<svg class="spec-icon" width="16" height="16" viewBox="0 0 16 16" fill="none">'
            '<path d="M8 2C6.5 2 5 3 5 5c0 2 3 6 3 6s3-4 3-6c0-2-1.5-3-3-3z" stroke="currentColor" fill="none"></path>'
            '<circle cx="8" cy="5" r="1" fill="currentColor"></circle></svg>')
ICON_GROUP = ('<svg class="spec-icon" width="16" height="16" viewBox="0 0 16 16" fill="none">'
              '<circle cx="5.5" cy="5" r="2.2" stroke="currentColor"></circle>'
              '<path d="M1.5 12.5c0-2.2 1.8-3.6 4-3.6s4 1.4 4 3.6" stroke="currentColor" stroke-linecap="round"></path>'
              '<circle cx="11" cy="5.8" r="1.8" stroke="currentColor"></circle>'
              '<path d="M10.7 9c2 .2 3.8 1.4 3.8 3.5" stroke="currentColor" stroke-linecap="round"></path></svg>')
ICON_ARROW_RIGHT = ('<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor">'
                    '<path d="M5 12h14M12 5l7 7-7 7" /></svg>')
ICON_ZOOM = ('<svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">'
             '<circle cx="11" cy="11" r="8" /><path d="M21 21l-4.35-4.35" /><path d="M11 8v6M8 11h6" /></svg>')
ICON_WA = ('<svg viewBox="0 0 24 24" fill="currentColor"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L0 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.890-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z"/></svg>')


def wa_link(title):
    return WA + "?text=" + urllib.parse.quote("Hello, I am interested in the %s tour" % title)


def enquire_link(title):
    return "contact.html?tour=" + urllib.parse.quote(title)


def spec(icon, text):
    return ('<div class="spec-item">%s<span>%s</span></div>' % (icon, text))


def tour_card(t, data_attrs=False):
    attrs = ""
    if data_attrs:
        attrs = ' data-destination="%s" data-type="%s" data-days="%d"' % (
            t["country"], t["type"], t["days"])
    badge = ('<div class="carousel-card-badge">%s</div>' % t["badge"]
             if t.get("badge") else "")
    if t["price"][1]:
        price_html = ('<div class="price-amount"><span class="currency">USD$</span> %s - '
                      '<span class="currency">USD$</span> %s</div>'
                      '<div class="price-label">Per Person</div>' % t["price"])
    else:
        price_html = ('From <span class="currency">USD$</span> %s Per Person' % t["price"][0])
    return f'''            <!-- Tour card: {t['title']} -->
            <div class="carousel-card"{attrs} data-tour-id="{t['key']}">
              <a href="{t['page']}" class="carousel-card-link">
                <div class="carousel-card-image">
                  <img src="{IMG[t['img']]}" alt="{t['title']}" loading="lazy" />
                  {badge}
                </div>
                <div class="carousel-card-content">
                  <h3 class="carousel-card-title">{t['title']}</h3>
                  <div class="carousel-card-specs">
                    {spec(ICON_TIME, "Length: %d Days" % t['days'])}
                    {spec(ICON_PIN, "Destinations: %s" % t['dest'])}
                    {spec(ICON_GROUP, "Group Size: %s" % t['group'])}
                  </div>
                  <div class="carousel-card-price">{price_html}</div>
                </div>
              </a>
              <div class="carousel-card-actions">
                <a href="{t['page']}" class="btn-tour-view">View Tour</a>
                <a href="{enquire_link(t['title'])}" class="btn-tour-enquire">Enquire Now</a>
              </div>
            </div>'''


def destination_card(d):
    badge = ('<div class="carousel-card-badge badge-seller">%s</div>' % d["badge"]
             if d.get("badge") else "")
    return f'''            <!-- Destination card: {d['name']} -->
            <div class="carousel-card" data-destination-id="{d['key']}">
              <a href="{d['page']}" class="carousel-card-link">
                <div class="carousel-card-image">
                  <img src="{IMG[d['img']]}" alt="{d['name']} Safari Destination" loading="lazy" />
                  {badge}
                </div>
                <div class="carousel-card-content">
                  <h3 class="carousel-card-title">{d['name']}</h3>
                  <div class="carousel-card-specs">
                    {spec(ICON_TIME, "Best Time: %s" % d['best'])}
                    {spec(ICON_ARROW_RIGHT, "Tours Available: %s" % d['packages'])}
                  </div>
                  <div class="carousel-card-price">
                    <div class="price-amount">From <span class="currency">USD$</span> {d['price']}</div>
                    <div class="price-label">Per Person</div>
                  </div>
                </div>
              </a>
              <div class="carousel-card-actions">
                <a href="{d['page']}" class="btn-explore">Explore {d['name']}</a>
              </div>
            </div>'''


def experience_card(e):
    return f'''          <!-- Experience card: {e['name']} -->
          <div class="experience-card">
            <div class="experience-image">
              <img src="{IMG[e['img']]}" alt="{e['name']}" loading="lazy" />
              <div class="experience-overlay">{ICON_ZOOM}</div>
            </div>
            <div class="experience-content">
              <h3 class="experience-title">{e['title']}</h3>
              <p class="experience-desc">{e['blurb']}</p>
              <a href="{e['page']}" class="experience-link">Learn More {ICON_ARROW_RIGHT}</a>
            </div>
          </div>'''


def blog_card(b):
    return f'''          <!-- Blog card: {b['title']} -->
          <article class="blog-card">
            <div class="blog-image">
              <img src="{IMG[b['img']]}" alt="{b['title']}" loading="lazy" />
              <span class="blog-category">{b['category']}</span>
            </div>
            <div class="blog-content">
              <h3 class="blog-title">{b['title']}</h3>
              <p class="blog-excerpt">{b['excerpt']}</p>
              <div class="blog-meta">
                <span><i class="far fa-calendar"></i> December 2026</span>
                <a href="{b['page']}" class="blog-link">Read More {ICON_ARROW_RIGHT}</a>
              </div>
            </div>
          </article>'''


def why_card(title, desc, stat=None):
    stat_html = ('<div class="why-stat">%s</div>' % stat) if stat else ""
    return f'''          <div class="why-choose-card">
            <h3 class="why-title">{title}</h3>
            <p class="why-description">{desc}</p>
            {stat_html}
          </div>'''


def page_hero(eyebrow, title, subtitle, img, crumbs):
    crumb_html = ""
    parts = ['<a href="index.html">Home</a><span class="breadcrumb-sep">/</span>']
    for label, href in crumbs[:-1]:
        parts.append('<a href="%s">%s</a><span class="breadcrumb-sep">/</span>' % (href, label))
    parts.append('<span class="breadcrumb-current">%s</span>' % crumbs[-1][0])
    crumb_html = "".join(parts)
    return f'''    <!-- Page Hero -->
    <section class="page-hero" style="background-image: url('{img}');">
      <div class="carousel-container">
        <div class="page-hero-content">
          <span class="page-hero-eyebrow">{eyebrow}</span>
          <h1 class="page-hero-title">{title}</h1>
          <p class="page-hero-subtitle">{subtitle}</p>
          <nav class="breadcrumb" aria-label="Breadcrumb">{crumb_html}</nav>
        </div>
      </div>
    </section>'''


def section_open(cls, alt=False, id_attr=None):
    id_html = ' id="%s"' % id_attr if id_attr else ""
    alt_html = " alt" if alt else ""
    return '    <section class="page-section%s%s"%s>\n      <div class="carousel-container">' % (cls, alt_html, id_html)


def section_close():
    return "      </div>\n    </section>"


def page_cta(title="Plan Your African Safari Today",
             text="Tell us your dates and interests and our Kampala team will send a tailor-made itinerary and quote."):
    return f'''    <!-- Page CTA -->
    <section class="page-cta">
      <div class="carousel-container">
        <h2>{title}</h2>
        <p>{text}</p>
        <div class="cta-buttons-group">
          <a href="{WA}?text={urllib.parse.quote('Hello, I want to plan my African safari')}" class="btn-whatsapp-cta">{ICON_WA} WhatsApp +256 784 312741</a>
          <a href="contact.html" class="btn-contact-cta">Enquire Now {ICON_ARROW_RIGHT}</a>
        </div>
      </div>
    </section>'''


# --------------------------------------------------------------------------
# index.html link fixing
# --------------------------------------------------------------------------

def fix_index(html):
    changes = []

    def rep(old, new, count=-1, must=True):
        nonlocal html
        n = html.count(old)
        if n == 0:
            if must:
                raise SystemExit("index.html pattern not found: %r" % old[:80])
            return
        html = html.replace(old, new, count if count > 0 else n)
        changes.append((old[:60], n))

    def seq(old, hrefs):
        """Replace leftmost occurrence of `old` once per href, in document order."""
        nonlocal html
        for h in hrefs:
            assert old in html, "seq pattern exhausted: %r" % old[:60]
            html = html.replace(old, old.replace('href="#"', 'href="%s"' % h), 1)

    def li(label, href, first_only=False):
        rep('<li><a href="#">%s</a></li>' % label,
            '<li><a href="%s">%s</a></li>' % (href, label),
            count=1 if first_only else -1)

    # ---- Desktop navigation parents (multiline markup) ----
    for label, href in [("Destinations", "destinations.html"),
                        ("Tours", "tours.html"),
                        ("Experiences", "experiences.html")]:
        rep('<a href="#"\n                >%s <i class="fas fa-chevron-down nav-chevron"></i\n              ></a>' % label,
            '<a href="%s"\n                >%s <i class="fas fa-chevron-down nav-chevron"></i\n              ></a>' % (href, label))

    # ---- Desktop dropdown: destinations ----
    for d in DESTS:
        li(d["label"], d["page"])
    # ---- Desktop dropdown: tours (before experiences: duplicate labels) ----
    for label, href in [
        ("Gorilla Trekking", "tour-gorilla-trekking-bwindi.html"),
        ("Murchison Falls", "tour-murchison-falls.html"),
        ("Queen Elizabeth", "tour-queen-elizabeth.html"),
        ("Serengeti", "tour-serengeti.html"),
        ("Maasai Mara", "tour-maasai-mara.html"),
        ("Zanzibar Beach", "tour-zanzibar-beach.html"),
    ]:
        li(label, href, first_only=True)
    # ---- Desktop dropdown: experiences ----
    for e in EXPS:
        li(e["name"], e["page"])

    # ---- Desktop plain nav links + header enquire ----
    rep('<a href="#">About Us</a>', '<a href="about.html">About Us</a>', 1)
    rep('<a href="#">Gallery</a>', '<a href="gallery.html">Gallery</a>', 1)
    rep('<a href="#">Contact</a>', '<a href="contact.html">Contact</a>', 1)
    rep('<a href="#" class="header-enquire">Enquire Now</a>',
        '<a href="contact.html" class="header-enquire">Enquire Now</a>')

    # ---- Mobile menu panel ----
    for key, href in [("destinations", "destinations.html"),
                      ("tours", "tours.html"),
                      ("experiences", "experiences.html")]:
        rep('<a href="#" class="mobile-menu-item" data-submenu="%s">' % key,
            '<a href="%s" class="mobile-menu-item" data-submenu="%s">' % (href, key))
    seq('<a href="#" class="mobile-menu-item">',
        ["tours.html", "gallery.html", "about.html", "contact.html"])  # Themes, Gallery, About, Contact
    # Mobile submenus: destinations, tours, experiences (document order)
    seq('<a href="#" class="mobile-submenu-item">Uganda</a>', [DESTS_BY_KEY["uganda"]["page"]])
    seq('<a href="#" class="mobile-submenu-item">Rwanda</a>', [DESTS_BY_KEY["rwanda"]["page"]])
    seq('<a href="#" class="mobile-submenu-item">Kenya</a>', [DESTS_BY_KEY["kenya"]["page"]])
    seq('<a href="#" class="mobile-submenu-item">Tanzania</a>', [DESTS_BY_KEY["tanzania"]["page"]])
    seq('<a href="#" class="mobile-submenu-item">Zanzibar</a>', [DESTS_BY_KEY["zanzibar"]["page"]])
    seq('<a href="#" class="mobile-submenu-item">Queen Elizabeth</a>', ["tour-queen-elizabeth.html"])
    seq('<a href="#" class="mobile-submenu-item">Serengeti</a>', ["tour-serengeti.html"])
    seq('<a href="#" class="mobile-submenu-item">Maasai Mara</a>', ["tour-maasai-mara.html"])
    seq('<a href="#" class="mobile-submenu-item">Game Drives</a>', ["experience-game-drives.html"])
    seq('<a href="#" class="mobile-submenu-item">Boat Safari</a>', ["experience-boat-safaris.html"])
    seq('<a href="#" class="mobile-submenu-item">Gorilla Trekking</a>',
        ["tour-gorilla-trekking-bwindi.html",   # tours submenu
         "experience-gorilla-trekking.html"])    # experiences submenu
    seq('<a href="#" class="mobile-submenu-item">Chimpanzee Trekking</a>', ["experience-chimpanzee-trekking.html"])
    seq('<a href="#" class="mobile-submenu-item">Bird Watching</a>', ["experiences.html"])
    seq('<a href="#" class="mobile-submenu-item">Cultural Tours</a>', ["experience-cultural-tours.html"])

    # ---- Hero cards ----
    seq('<a href="#" class="hero-card">',
        ["destinations.html", "tours.html", "experiences.html", "tours.html", "gallery.html"])
    rep('<a href="#travel-guides" class="hero-card">',
        '<a href="blog.html" class="hero-card">')

    # ---- Tours carousel: card links, view/enquire buttons ----
    seq('<a href="#" class="carousel-card-link">',
        [t["page"] for t in TOURS] + [d["page"] for d in DESTS])
    seq('<a href="#" class="btn-tour-view">View Tour</a>', [t["page"] for t in TOURS])
    seq('<a href="#" class="btn-tour-enquire">Enquire Now</a>',
        [enquire_link(t["title"]) for t in TOURS])

    # ---- Destination carousel: explore buttons ----
    for d in DESTS:
        rep('<a href="#" class="btn-explore">Explore %s</a>' % d["name"],
            '<a href="%s" class="btn-explore">Explore %s</a>' % (d["page"], d["name"]))

    # ---- Experience cards: learn more links ----
    seq('<a href="#" class="experience-link">',
        [e["page"] for e in EXPS])

    # ---- Blog cards ----
    seq('<a href="#" class="blog-link"', [b["page"] for b in BLOGS])

    # ---- Gallery CTA + big CTA enquire ----
    rep('<a href="#" class="btn-gallery-more">', '<a href="gallery.html" class="btn-gallery-more">')
    rep('<a href="#" class="btn-contact-cta">', '<a href="contact.html" class="btn-contact-cta">')

    # ---- Footer quick links ----
    li("About Us", "about.html")
    li("Safari Tours", "tours.html")
    li("Destinations", "destinations.html")
    li("Experiences", "experiences.html")
    li("Gallery", "gallery.html")
    li("Contact", "contact.html")
    rep('<li><a href="#travel-guides">Blog</a></li>', '<li><a href="blog.html">Blog</a></li>')

    # ---- Footer destinations column ----
    li("Uganda Safaris", DESTS_BY_KEY["uganda"]["page"])
    li("Rwanda Tours", DESTS_BY_KEY["rwanda"]["page"])
    li("Kenya Safaris", DESTS_BY_KEY["kenya"]["page"])
    li("Tanzania Tours", DESTS_BY_KEY["tanzania"]["page"])
    li("Zanzibar Holidays", DESTS_BY_KEY["zanzibar"]["page"])
    li("Wildlife Safaris", "tours.html")

    # ---- Footer legal links ----
    rep('<a href="#">Terms & Conditions</a>', '<a href="terms.html">Terms & Conditions</a>')
    rep('<a href="#">Privacy Policy</a>', '<a href="privacy.html">Privacy Policy</a>')

    return html


# --------------------------------------------------------------------------
# Page assembly
# --------------------------------------------------------------------------

def head_block(title, desc):
    return f'''<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <meta name="description" content="{desc}" />
    <title>{title}</title>
    <meta property="og:type" content="website" />
    <meta property="og:site_name" content="Seatle Tours & Travel Africa" />
    <meta property="og:title" content="{title}" />
    <meta property="og:description" content="{desc}" />
    <meta property="og:image" content="{HERO_IMG}" />
    <link rel="icon" type="image/jpeg" href="images/logo.jpeg" />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link
      href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800&family=Open+Sans:wght@300;400;600;700&display=swap"
      rel="stylesheet"
    />
    <link
      rel="stylesheet"
      href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css"
    />
    <link rel="stylesheet" href="css/style.css" />
    <link rel="stylesheet" href="css/responsive.css" />
    <link rel="stylesheet" href="css/pages.css" />
  </head>
  <body>'''


NAV_PARENTS = {
    "destinations": ("destinations.html", "Destinations"),
    "tours": ("tours.html", "Tours"),
    "experiences": ("experiences.html", "Experiences"),
    "about": ("about.html", "About Us"),
    "gallery": ("gallery.html", "Gallery"),
    "contact": ("contact.html", "Contact"),
}


def header_for(header, active):
    h = header.replace('<a href="index.html" class="active">Home</a>',
                       '<a href="index.html">Home</a>')
    if active in NAV_PARENTS:
        href, label = NAV_PARENTS[active]
        if label in ("Destinations", "Tours", "Experiences"):  # dropdown parent
            h = h.replace('<a href="%s"\n                >%s <i' % (href, label),
                          '<a href="%s" class="active"\n                >%s <i' % (href, label), 1)
        else:  # plain nav link
            h = h.replace('<a href="%s">%s</a>' % (href, label),
                          '<a href="%s" class="active">%s</a>' % (href, label), 1)
    return h


def write_page(fname, title, desc, hero, body, active=None, header="", bottom=""):
    html = "\n".join([
        head_block(title, desc),
        header_for(header, active) if active else header,
        hero,
        body,
        bottom,
        "    <!-- Scripts -->",
        '    <script src="js/main.js"></script>',
        "  </body>",
        "</html>",
        "",
    ])
    with open(os.path.join(ROOT, fname), "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", fname)


def intro(title, text):
    return ('<div class="page-intro"><h2>%s</h2><p>%s</p></div>' % (title, text))


def grid(cards, cls="listing-grid"):
    joined = "\n".join(cards)
    return ('<div class="%s">\n%s\n          <div class="listing-empty">No tours match your filters yet. Adjust the filters or enquire directly and our team will design a custom safari for you.</div>\n        </div>' % (cls, joined))


# --------------------------------------------------------------------------
# Build every page body
# --------------------------------------------------------------------------

def build_listing_pages(header, bottom):
    # ---------------- destinations.html ----------------
    hero = page_hero("Where We Operate", "Popular Safari Destinations",
                     "Gorilla forests, savannah parks, volcanic mountains and Indian Ocean beaches across Uganda, Rwanda, Kenya, Tanzania and Zanzibar.",
                     IMG["dest_uganda"], [("Destinations", "destinations.html")])
    body = "\n".join([
        section_open(""),
        "        " + intro("Choose Your Destination",
                           "Every destination offers different wildlife, landscapes and safari styles. Explore each one below, or message our team and we will match a trip to your dates and budget."),
        grid([destination_card(d) for d in DESTS]),
        section_close(),
        page_cta("Not Sure Where to Start?",
                 "Send one WhatsApp message and our local experts will recommend the right destination and season for your trip."),
    ])
    write_page("destinations.html",
               "Destinations | Seatle Tours & Travel Africa",
               "Explore safari destinations in Uganda, Rwanda, Kenya, Tanzania and Zanzibar with Seatle Tours & Travel Africa.",
               hero, body, "destinations", header, bottom)

    # ---------------- tours.html ----------------
    hero = page_hero("Safari Tours", "All Safari Tours",
                     "Gorilla trekking, wildlife safaris, beach holidays and combined East African journeys, with prices per person and tailor-made options.",
                     IMG["gorilla"], [("Tours", "tours.html")])
    filter_bar = '''    <!-- Tours filter bar -->
    <section class="page-section" style="padding-bottom: 0;">
      <div class="carousel-container">
        <form class="search-form filter-bar" id="toursFilterForm">
          <div class="search-field">
            <label for="destination">Destination</label>
            <select id="destination" name="destination" class="form-control">
              <option value="">All Destinations</option>
              <option value="uganda">Uganda</option>
              <option value="rwanda">Rwanda</option>
              <option value="kenya">Kenya</option>
              <option value="tanzania">Tanzania</option>
              <option value="zanzibar">Zanzibar</option>
            </select>
          </div>
          <div class="search-field">
            <label for="tour-type">Tour Type</label>
            <select id="tour-type" name="type" class="form-control">
              <option value="">All Tour Types</option>
              <option value="gorilla">Gorilla Trekking</option>
              <option value="wildlife">Wildlife Safari</option>
              <option value="cultural">Cultural Tours</option>
              <option value="beach">Beach Holiday</option>
            </select>
          </div>
          <div class="search-field">
            <label for="duration">Duration</label>
            <select id="duration" name="duration" class="form-control">
              <option value="">Any Duration</option>
              <option value="1-3">1 - 3 Days</option>
              <option value="4-7">4 - 7 Days</option>
              <option value="8-14">8 - 14 Days</option>
              <option value="15+">15+ Days</option>
            </select>
          </div>
          <div class="search-field">
            <label for="travelers">Travellers</label>
            <input type="number" id="travelers" name="travelers" class="form-control" min="1" max="20" value="2" inputmode="numeric" />
          </div>
          <button type="submit" class="btn btn-primary search-submit">Search Tours</button>
        </form>
      </div>
    </section>'''
    body = "\n".join([
        filter_bar,
        section_open("", id_attr="toursGrid"),
        "        " + intro("Our Safari Tours",
                           "Fixed departures and private tailor-made journeys planned by our team in Kampala. All prices are starting rates per person and every tour can be adjusted to your dates, budget and interests."),
        grid([tour_card(t, data_attrs=True) for t in TOURS]),
        section_close(),
        page_cta("Want a Tailor-Made Safari?",
                 "Tell us your dates, budget and must-see experiences and we will design a custom itinerary within 24 hours."),
    ])
    write_page("tours.html",
               "Safari Tours | Seatle Tours & Travel Africa",
               "Browse all Seatle Tours & Travel Africa safaris: gorilla trekking, wildlife safaris and beach holidays across East Africa.",
               hero, body, "tours", header, bottom)

    # ---------------- experiences.html ----------------
    hero = page_hero("Things to Do", "Safari Experiences",
                     "From face-to-face gorilla encounters to boat safaris, cultural visits and beach holidays, choose how you want to experience East Africa.",
                     IMG["exp_boat"], [("Experiences", "experiences.html")])
    body = "\n".join([
        section_open(""),
        "        " + intro("Choose Your Experience",
                           "Every Seatle safari is built from the experiences below. Combine them freely: our team will craft the itinerary around them."),
        grid([experience_card(e) for e in EXPS], cls="listing-grid cols-3"),
        section_close(),
        page_cta("Build Your Own Safari",
                 "Pick two or three experiences and we will connect them into one seamless East African journey."),
    ])
    write_page("experiences.html",
               "Experiences | Seatle Tours & Travel Africa",
               "Gorilla trekking, chimpanzee tracking, game drives, boat safaris, cultural tours and beach holidays with Seatle Tours & Travel Africa.",
               hero, body, "experiences", header, bottom)

    # ---------------- gallery.html ----------------
    hero = page_hero("Photo Gallery", "Safari Gallery",
                     "Photos from our safaris across Uganda, Rwanda, Kenya, Tanzania and Zanzibar. Click any image to view it larger.",
                     IMG["blog_h"], [("Gallery", "gallery.html")])
    items = "\n".join(
        '          <div class="gallery-item"><img src="%s" alt="%s" loading="lazy" /><div class="gallery-overlay">%s</div></div>'
        % (src, alt, ICON_ZOOM) for src, alt in GALLERY)
    body = "\n".join([
        section_open(""),
        "        " + intro("Our Safari Photos",
                           "Gorilla encounters, game drives, boat safaris, cultural visits and beach sunsets, captured on trips we have run."),
        '<div class="gallery-grid">\n%s\n        </div>' % items,
        section_close(),
        page_cta("Want Photos Like These?",
                 "Every safari we run is a photo opportunity. Enquire now and start planning yours."),
    ])
    write_page("gallery.html",
               "Gallery | Seatle Tours & Travel Africa",
               "Safari photo gallery from Seatle Tours & Travel Africa trips across East Africa.",
               hero, body, "gallery", header, bottom)

    # ---------------- about.html ----------------
    hero = page_hero("About Us", "About Seatle Tours & Travel Africa",
                     "A Uganda-based safari company run by local experts who have spent more than fifteen years guiding travellers across East Africa.",
                     HERO_IMG, [("About Us", "about.html")])
    story = '''    <!-- Our story -->
    <section class="page-section">
      <div class="carousel-container">
        <div class="article-body" style="max-width: 860px; margin: 0 auto;">
          <h2>Our Story</h2>
          <p>Seatle Tours &amp; Travel Africa is a licensed Ugandan tour operator headquartered in Kampala. We started with one vehicle, a deep knowledge of the national parks and a simple promise: treat every traveller like a guest in our own home. Today we plan gorilla trekking expeditions, wildlife safaris, cultural journeys and beach holidays across Uganda, Rwanda, Kenya, Tanzania and Zanzibar.</p>
          <p>Because we live and work here, our costs are local and our knowledge is firsthand. Our guides know which Bwindi trail dries fastest after rain, where the Ishasha lions rest at midday, and which Zanzibar beach suits families versus honeymooners. We use that knowledge to design trips around you, never around a brochure.</p>
          <h2>What We Stand For</h2>
          <p>We believe tourism should benefit the places it touches. We hire locally, buy supplies from community cooperatives, support conservation fees in every park we visit and pay fair wages to every guide, porter and driver we work with.</p>
        </div>
      </div>
    </section>'''
    values = "\n".join([
        section_open(" alt"),
        "        " + intro("Why Travellers Choose Us",
                           "The standards behind every Seatle safari."),
        grid([
            why_card("Local Experts", "Our team is Ugandan and East African. We plan every trip from firsthand knowledge of the parks, lodges and roads.", "Based in Kampala"),
            why_card("Tailor-Made Tours", "No two itineraries are the same. We adjust days, lodges and pacing to your budget and interests.", "100% Customizable"),
            why_card("Best Price Promise", "Booking direct with a local operator saves you the international agency margin.", "Save Up To 30%"),
            why_card("24/7 WhatsApp Support", "Real people answer your messages before, during and after your trip.", "Under 5 Min Response"),
            why_card("Trusted Guides", "Certified, experienced and safety-first guides lead every departure.", "Licensed & Certified"),
            why_card("Safe Travel", "Insured 4x4 vehicles, tested drivers and careful route planning on every journey.", "Perfect Safety Record"),
        ], cls="listing-grid cols-3"),
        section_close(),
    ])
    body = "\n".join([story, values, page_cta("Travel With a Team You Can Trust",
                                              "Message us on WhatsApp or send an enquiry and meet the people behind your safari.")])
    write_page("about.html",
               "About Us | Seatle Tours & Travel Africa",
               "About Seatle Tours & Travel Africa: a licensed Kampala-based safari operator with 15+ years of experience across East Africa.",
               hero, body, "about", header, bottom)

    # ---------------- contact.html ----------------
    hero = page_hero("Contact Us", "Enquire About Your Safari",
                     "Send us your travel ideas and our team will reply with a tailor-made itinerary and quote, usually within a few hours.",
                     IMG["exp_culture"], [("Contact", "contact.html")])
    tour_options = "\n".join(
        '<option value="%s">%s</option>' % (t["title"], t["title"]) for t in TOURS)
    form = '''    <!-- Enquiry form + contact details -->
    <section class="page-section">
      <div class="carousel-container">
        <div class="enquiry-layout">
          <div class="enquiry-form-card">
            <form class="enquiry-form" id="enquiryForm" novalidate>
              <div class="form-row">
                <div class="form-group">
                  <label for="full-name">Full Name *</label>
                  <input type="text" id="full-name" name="name" class="form-control" required placeholder="Your full name" />
                </div>
                <div class="form-group">
                  <label for="email">Email *</label>
                  <input type="email" id="email" name="email" class="form-control" required placeholder="you@example.com" />
                </div>
              </div>
              <div class="form-row">
                <div class="form-group">
                  <label for="phone">Phone / WhatsApp *</label>
                  <input type="tel" id="phone" name="phone" class="form-control" required placeholder="+256 ..." />
                </div>
                <div class="form-group">
                  <label for="tour">Tour Interested In</label>
                  <select id="tour" name="tour" class="form-control">
                    <option value="">Not sure yet / custom safari</option>
                    %s
                  </select>
                </div>
              </div>
              <div class="form-row">
                <div class="form-group">
                  <label for="travel-date">Travel Date</label>
                  <input type="date" id="travel-date" name="date" class="form-control" />
                </div>
                <div class="form-group">
                  <label for="travellers">Number of Travellers</label>
                  <input type="number" id="travellers" name="travellers" class="form-control" min="1" max="20" value="2" inputmode="numeric" />
                </div>
              </div>
              <div class="form-group">
                <label for="message">Message</label>
                <textarea id="message" name="message" class="form-control" placeholder="Tell us about your dream safari: destinations, dates, budget, anything at all."></textarea>
              </div>
              <button type="submit" class="btn btn-primary search-submit" style="width: 100%%;">Send Enquiry</button>
              <div class="form-success" id="formSuccess" role="status">
                <strong>Thank you!</strong> Your enquiry has been received. Our team will contact you shortly with a tailor-made itinerary. For an instant reply, message us on WhatsApp below.
              </div>
            </form>
          </div>
          <aside class="contact-info-card">
            <h3>Talk to Our Team</h3>
            <ul>
              <li>WhatsApp: <a href="%s">+256 784 312741</a></li>
              <li>Phone: <a href="tel:+256700124971">+256 700 124971</a></li>
              <li>Email: <a href="mailto:info@seatletours.com">info@seatletours.com</a></li>
              <li>Office: Kampala, Uganda</li>
              <li>Hours: Mon-Sat, 8AM-6PM EAT</li>
            </ul>
            <a href="%s?text=%s" class="btn-whatsapp-cta">%s WhatsApp +256 784 312741</a>
          </aside>
        </div>
      </div>
    </section>''' % (tour_options, WA, WA,
                     urllib.parse.quote("Hello, I want to plan my safari"),
                     ICON_WA)
    body = "\n".join([form, page_cta("Prefer to Chat Right Now?",
                                     "Our WhatsApp line is open. Send your dates and we will start planning immediately.")])
    write_page("contact.html",
               "Contact & Enquiries | Seatle Tours & Travel Africa",
               "Enquire about your Seatle Tours & Travel Africa safari: WhatsApp +256 784 312741, phone +256 700 124971 or send the enquiry form.",
               hero, body, "contact", header, bottom)

    # ---------------- blog.html ----------------
    hero = page_hero("Travel Guides", "Travel Guides &amp; Tips",
                     "Essential reading for your African safari, written by our local team in Kampala.",
                     IMG["blog3"], [("Blog", "blog.html")])
    body = "\n".join([
        section_open(""),
        "        " + intro("From the Seatle Team",
                           "Planning advice, packing lists and destination comparisons to help you prepare for East Africa."),
        grid([blog_card(b) for b in BLOGS], cls="listing-grid cols-3"),
        section_close(),
        page_cta("Have a Question About Planning?",
                 "Ask us anything: permits, seasons, budgets. We answer every message personally."),
    ])
    write_page("blog.html",
               "Travel Guides | Seatle Tours & Travel Africa",
               "Safari planning guides and travel tips from the Seatle Tours & Travel Africa team.",
               hero, body, None, header, bottom)

    # ---------------- terms / privacy ----------------
    for fname, title, sections in [
        ("terms.html", "Terms & Conditions", [
            ("Bookings", "All safaris are confirmed after we receive your written approval of the itinerary and the agreed deposit. Final balances are due no later than 30 days before departure."),
            ("Prices", "Prices are quoted per person in USD and cover the services listed in your itinerary. Park fees, permits and fuel surcharges are confirmed at booking time."),
            ("Cancellations", "Gorilla and chimpanzee permits are non-refundable under Uganda Wildlife Authority and Rwanda Development Board rules. Other cancellation terms follow the schedule in your booking confirmation."),
            ("Liability", "Seatle Tours & Travel Africa holds valid operator insurance and travels with you in maintained 4x4 vehicles with licensed guides. Full terms are supplied with every booking confirmation."),
        ]),
        ("privacy.html", "Privacy Policy", [
            ("Information We Collect", "We collect only the details you send us through the enquiry form, WhatsApp, phone or email, such as your name, contact details and travel plans."),
            ("How We Use It", "Your information is used solely to plan and operate your safari, arrange permits and bookings, and reply to your enquiries."),
            ("Data Sharing", "We share only the necessary booking details with lodges, parks authorities and transport providers involved in your trip. We never sell your data."),
            ("Contact", "To review or delete the information we hold about you, email info@seatletours.com or message us on WhatsApp."),
        ]),
    ]:
        hero = page_hero("Legal", title,
                         "How we work with you and with your information.",
                         IMG["dest_zanzibar"], [(title, fname)])
        secs = "\n".join(
            '        <div class="page-intro" style="text-align: left; margin: 0 0 40px;"><h2>%s</h2><p>%s</p></div>' % (h, p)
            for h, p in sections)
        body = "\n".join([section_open(""),
                          '        <div class="article-body" style="max-width: 860px; margin: 0 auto;">',
                          secs,
                          "        </div>",
                          section_close()])
        write_page(fname, "%s | Seatle Tours & Travel Africa" % title,
                   "%s for Seatle Tours & Travel Africa." % title, hero, body, None, header, bottom)


ITINERARIES = {
    "gorilla": [("Day 1", "Arrival &amp; Transfer to Bwindi", "Meet your guide at Entebbe or Kigali and drive to the edge of the impenetrable forest, with a stop at the equator and rolling terraced hills."),
                ("Day 2", "Gorilla Trekking in Bwindi", "Early briefing at the park headquarters, then hike with trackers until you meet a habituated gorilla family and spend one hour with them."),
                ("Day 3", "Return Journey", "Scenic drive back to Entebbe or Kigali for your onward flight, with optional Batwa community visit en route.")],
    "murchison": [("Day 1", "Drive to Murchison Falls NP", "Travel northwest through tea plantations and Ziwa Rhino Sanctuary for a rhino tracking stop en route."),
                  ("Day 2", "Game Drive &amp; Nile Boat Cruise", "Morning game drive on the northern bank, then a launch trip upstream to the base of the falls."),
                  ("Day 3", "Top of the Falls &amp; Delta", "Hike to the viewpoint above the gorge and take an optional delta boat safari famous for shoebills."),
                  ("Day 4", "Return to Kampala/Entebbe", "Drive back with a lunch stop in Masindi or Nakasongola.")],
    "queen": [("Day 1", "Drive to Queen Elizabeth NP", "Journey via Fort Portal with views of the Rwenzori Mountains, arriving for an evening game drive."),
              ("Day 2", "Kazinga Channel Boat Safari", "Game drive at dawn, then cruise the channel among hippos, crocodiles and over 500 bird species."),
              ("Day 3", "Kyambura Gorge Chimpanzee Trek", "Descend into the gorge to track chimpanzees, with an afternoon drive to Ishasha."),
              ("Day 4", "Tree-Climbing Lions of Ishasha", "Search for the famous lions resting in fig trees before returning north."),
              ("Day 5", "Return Journey", "Drive back to Kampala with a stop at the equator.")],
    "serengeti": [("Day 1", "Arrival in Arusha or Kilimanjaro", "Meet your safari guide and overnight in Arusha or head straight toward the crater highlands."),
                  ("Days 2-3", "Ngorongoro Crater", "Descend into the caldera for full-day Big Five game viewing on the crater floor."),
                  ("Days 4-6", "Serengeti Plains", "Cross the Ngorongoro conservation area into the Serengeti, following migration herds and big cats with your guide."),
                  ("Day 7", "Return to Arusha", "Final morning game drive and flight or drive back to Arusha for departure.")],
    "mara": [("Day 1", "Arrival in Nairobi", "Transfer to your Nairobi hotel or fly straight to the Mara with an evening at leisure."),
             ("Days 2-4", "Maasai Mara Game Drives", "Dawn and dusk drives across the reserve, tracking lions, leopards, cheetahs and elephant herds."),
             ("Day 5", "Migration River Crossings or Maasai Village", "Seasonal migration viewing at the Mara River, plus a Maasai cultural visit."),
             ("Day 6", "Return to Nairobi", "Morning game drive and transfer for your international departure.")],
    "zanzibar": [("Days 1-2", "Stone Town Arrival", "Explore the old town's carved doors, spice market and sunset dhow cruise."),
                 ("Days 2-4", "Nungwi &amp; Kendwa Beaches", "North-coast beach days with snorkelling, diving and dhow trips."),
                 ("Day 5", "Spice Plantation &amp; Departure", "Guided spice farm tour and transfer to the airport for departure.")],
    "rwanda_gorilla": [("Day 1", "Kigali Arrival &amp; City Tour", "Arrive in Kigali, visit the Genocide Memorial and local craft markets, then drive to Musanze."),
                        ("Day 2", "Gorilla Trekking in Volcanoes NP", "Trek the volcanic slopes with park rangers for your hour with a gorilla family."),
                        ("Day 3", "Golden Monkey Trek or Dian Fossey Tomb", "A second primate experience or a hike to the research station graveside."),
                        ("Day 4", "Return to Kigali", "Scenic drive back to Kigali for departure.")],
    "uganda_complete": [("Day 1", "Arrival in Entebbe", "Airport welcome, trip briefing and overnight in Entebbe or Kampala."),
                        ("Days 2-3", "Murchison Falls NP", "Game drives and the Nile boat cruise to the base of the falls."),
                        ("Days 4-5", "Kibale &amp; Queen Elizabeth", "Chimpanzee tracking in Kibale, then the Kazinga Channel boat safari."),
                        ("Days 6-7", "Bwindi Gorilla Trek", "The safari's highlight: one hour with a mountain gorilla family."),
                        ("Days 8-9", "Lake Bunyonyi &amp; Return", "Relax on the islands of Lake Bunyonyi before returning to Entebbe."),
                        ("Day 10", "Departure", "Day-room refresh and transfer to the airport.")],
}

INCLUDES = ["All park and gorilla/chimp permit fees where applicable",
            "Ground transport in a customised 4x4 safari vehicle",
            "Professional English-speaking driver-guide",
            "Accommodation and meals as per the itinerary",
            "Boat cruises and cultural visits listed in the itinerary",
            "Bottled water throughout the safari"]
EXCLUDES = ["International flights and visa fees",
            "Travel insurance (mandatory)",
            "Personal spending such as souvenirs and laundry",
            "Optional activities not listed in the itinerary",
            "Tips for guides, trackers and lodge staff"]


def build_tour_pages(header, bottom):
    for t in TOURS:
        crumbs = [("Tours", "tours.html"), (t["title"], t["page"])]
        hero = page_hero(t["title"], "%d-Day %s" % (t["days"], t["title"]),
                         t["blurb"], IMG[t["img"]], crumbs)
        itinerary = "\n".join(
            '''            <li>
              <div class="itinerary-day">%s</div>
              <div class="itinerary-title">%s</div>
              <p class="itinerary-desc">%s</p>
            </li>''' % (d, ti, de) for d, ti, de in ITINERARIES[t["key"]])
        if t["price"][1]:
            price_html = ('<div class="detail-price"><span class="currency">USD$</span> %s - '
                          '<span class="currency">USD$</span> %s</div>'
                          '<div class="detail-price-note">Starting price per person, sharing a double room. '
                          'Final quote depends on season, group size and lodging choice.</div>' % t["price"])
        else:
            price_html = ('<div class="detail-price"><span class="currency">USD$</span> %s</div>'
                          '<div class="detail-price-note">Starting price per person. '
                          'Final quote depends on season, group size and lodging choice.</div>' % t["price"][0])
        body = "\n".join([
            '    <!-- Tour detail body -->',
            '    <section class="page-section">',
            '      <div class="carousel-container">',
            '        <div class="tour-detail-grid">',
            '          <div class="tour-main">',
            '            <div class="article-body">',
            '              <h2>Tour Overview</h2>',
            '              <p>%s</p>' % t["blurb"],
            '              <p>This departure runs as a private Seatle safari with your own guide and vehicle. Tell us your dates and preferred comfort level, from smart budget lodges to luxury tented camps, and we will adjust the itinerary and quote accordingly.</p>',
            '              <h2>Day-by-Day Itinerary</h2>',
            '              <ul class="itinerary-list">',
            itinerary,
            '              </ul>',
            '              <h2>What\u2019s Included</h2>',
            '              <ul class="check-list">%s</ul>' % "".join('<li>%s</li>' % x for x in INCLUDES),
            '              <h2>Not Included</h2>',
            '              <ul class="cross-list">%s</ul>' % "".join('<li>%s</li>' % x for x in EXCLUDES),
            '            </div>',
            '          </div>',
            '          <aside class="tour-sidebar">',
            '            <div class="detail-card">',
            '              <h3>Tour Pricing</h3>',
            price_html,
            '              <ul class="detail-spec-list">',
            '                <li><strong>Length</strong><span>%d Days / %d Nights</span></li>' % (t["days"], max(t["days"] - 1, 1)),
            '                <li><strong>Destinations</strong><span>%s</span></li>' % t["dest"],
            '                <li><strong>Group Size</strong><span>%s</span></li>' % t["group"],
            '                <li><strong>Best Time</strong><span>Year-round (permits required)</span></li>',
            '              </ul>',
            '              <a href="%s" class="btn-tour-enquire">Enquire Now</a>' % enquire_link(t["title"]),
            '              <a href="%s" class="btn-tour-view">%s WhatsApp Enquiry</a>' % (wa_link(t["title"]), ICON_WA),
            '            </div>',
            '            <div class="detail-card">',
            '              <h3>Tailor This Tour</h3>',
            '              <p style="font-size:14px; color:#4a5a52; line-height:1.7;">Add extra days, upgrade lodges or combine this safari with a beach extension in Zanzibar. Our team customises every itinerary free of charge.</p>',
            '            </div>',
            '          </aside>',
            '        </div>',
            '      </div>',
            '    </section>',
            section_open(" alt"),
            '        ' + intro("You May Also Like", "Other Seatle safaris travellers combine with this one."),
            grid([tour_card(x) for x in TOURS if x["key"] != t["key"]][:3]),
            section_close(),
            page_cta("Ready to Book the %s?" % t["title"],
                     "Permits and lodges sell out in high season. Message us today to hold your dates."),
        ])
        write_page(t["page"],
                   "%s | Seatle Tours & Travel Africa" % t["title"],
                   "%s: %d-day safari with Seatle Tours & Travel Africa. %s" % (t["title"], t["days"], t["blurb"]),
                   hero, body, "tours", header, bottom)


def build_destination_pages(header, bottom):
    for d in DESTS:
        crumbs = [("Destinations", "destinations.html"), (d["name"], d["page"])]
        hero = page_hero(d["name"], "Safaris in %s" % d["name"],
                         d["blurb"], IMG[d["img"]], crumbs)
        cards = [tour_card(TOURS_BY_KEY[k]) for k in d["tours"]]
        fillers = [tour_card(x) for x in TOURS if x["country"] == d["key"] and x["key"] not in d["tours"]]
        cards = (cards + fillers)[:4] or [tour_card(TOURS[0])]
        highlights = "\n".join(
            why_card(h, p) for h, p in d["highlights"])
        body = "\n".join([
            '    <!-- Destination body -->',
            '    <section class="page-section">',
            '      <div class="carousel-container">',
            '        <div class="article-body" style="max-width: 860px; margin: 0 auto;">',
            '          <h2>Why Visit %s</h2>' % d["name"],
            '          <p>%s</p>' % d["blurb"],
            '          <p>Best time to travel is <strong>%s</strong>. Our current range covers %s, with starting prices from USD$ %s per person.</p>' % (d["best"], d["packages"], d["price"]),
            '        </div>',
            '      </div>',
            '    </section>',
            section_open(" alt"),
            '        ' + intro("%s Highlights" % d["name"], "The experiences that draw travellers to %s." % d["name"]),
            grid([highlights], cls="listing-grid cols-3"),
            section_close(),
            section_open(""),
            '        ' + intro("Our %s Safaris" % d["name"], "Popular Seatle itineraries in and around %s. Every trip can be tailor-made." % d["name"]),
            grid(cards),
            section_close(),
            page_cta("Plan Your %s Safari" % d["name"],
                     "Our local experts will design the perfect %s itinerary for your dates and budget." % d["name"]),
        ])
        write_page(d["page"],
                   "Safaris in %s | Seatle Tours & Travel Africa" % d["name"],
                   "Safaris and tours in %s with Seatle Tours & Travel Africa. Best time: %s." % (d["name"], d["best"]),
                   hero.replace("<h2>", "<h2>"), body, "destinations", header, bottom)


EXP_WHERE = {
    "gorilla": "Bwindi Impenetrable Forest and Mgahinga Gorilla National Park in Uganda, and Volcanoes National Park in Rwanda.",
    "chimp": "Kibale Forest National Park, Kyambura Gorge in Queen Elizabeth National Park, and Nyungwe Forest in Rwanda.",
    "game": "Queen Elizabeth and Murchison Falls in Uganda, the Maasai Mara in Kenya, and the Serengeti and Ngorongoro in Tanzania.",
    "boat": "The Kazinga Channel, the Victoria Nile below Murchison Falls, Lake Bunyonyi and the Zanzibar channel.",
    "culture": "Kampala and the Buganda kingdom sites, the Mount Elgon region, Maasai villages in Kenya and Stone Town in Zanzibar.",
    "beach": "Nungwi, Kendwa, Paje and Michamvi in Zanzibar, with easy flight connections from every mainland safari.",
}


def build_experience_pages(header, bottom):
    for e in EXPS:
        crumbs = [("Experiences", "experiences.html"), (e["title"], e["page"])]
        hero = page_hero("Safari Experience", e["title"], e["blurb"], IMG[e["img"]], crumbs)
        related = [tour_card(TOURS_BY_KEY[k]) for k in e["tours"]]
        body = "\n".join([
            '    <!-- Experience body -->',
            '    <section class="page-section">',
            '      <div class="carousel-container">',
            '        <div class="article-body" style="max-width: 860px; margin: 0 auto;">',
            '          <h2>About This Experience</h2>',
            '          <p>%s</p>' % e["long"],
            '          <h2>Where You Can Do It</h2>',
            '          <p>%s</p>' % EXP_WHERE[e["key"]],
            '        </div>',
            '      </div>',
            '    </section>',
            section_open(""),
            '        ' + intro("Tours Featuring This Experience", "Seatle itineraries that include %s." % e["title"].lower()),
            grid(related),
            section_close(),
            page_cta("Add %s to Your Safari" % e["title"],
                     "Tell us which experiences you want and we will build the itinerary around them."),
        ])
        write_page(e["page"],
                   "%s | Seatle Tours & Travel Africa" % e["title"],
                   "%s with Seatle Tours & Travel Africa: %s" % (e["title"], e["blurb"]),
                   hero, body, "experiences", header, bottom)


BLOG_BODIES = {
    "gorilla_timing": [
        ("Dry Seasons: June to September and December to February",
         "These months give the clearest trails and the most comfortable trekking conditions in Bwindi and Mgahinga. Gorilla permits sell out fastest then, especially around July, August and the December holidays, so book three to six months ahead."),
        ("Wet Seasons: March to May and September to November",
         "Rain makes the forest paths steeper and muddier, but the gorillas often forage closer to the trailheads because food is abundant everywhere. Permits are easier to secure and lodges drop their rates."),
        ("Permits and Practical Planning",
         "Uganda gorilla permits are issued by the Uganda Wildlife Authority and are required for every trekker. Combine your permit booking with transport and lodging through one operator so the logistics line up. Fitness matters more than season: treks can last from one to eight hours depending on the family's location that day."),
    ],
    "packing": [
        ("Clothing That Works on Safari",
         "Pack neutral colours such as khaki, olive and brown, a warm fleece for cold park mornings, a light rain jacket and long trousers for evenings. Avoid dark blue and black, which attract tsetse flies in some parks."),
        ("For Gorilla and Chimpanzee Treks",
         "Broken-in hiking boots with grip, thick socks, gardening-style gloves for grabbing vegetation, long-sleeved shirts and gaiters all earn their space. A walking stick, usually offered at the trailhead, helps on the steeper sections."),
        ("The Small Essentials",
         "Binoculars, a head torch, sunscreen, insect repellent, a basic medical kit, spare camera batteries and a power bank. Soft duffel bags pack better into safari vehicles than hard suitcases."),
    ],
    "ug_vs_rw": [
        ("Permit Cost",
         "Uganda's gorilla permits cost USD$ 800 per trekker and Rwanda's cost USD$ 1,500. Both include the hour with the gorilla family, ranger guiding and park entry on the trek day."),
        ("Trekking Experience",
         "Bwindi's treks cross dense rainforest with big elevation changes, and drive times from Entebbe or Kigali are long but scenic. Volcanoes National Park in Rwanda usually offers shorter, steeper hikes through bamboo slopes and quicker access from Kigali, roughly three hours away."),
        ("How to Choose",
         "Choose Uganda for a lower permit price, a longer primate-focused itinerary and varied landscapes. Choose Rwanda for a shorter, logistically smoother trip, luxury lodges and a city experience in Kigali. Travellers with time often combine both."),
    ],
}


def build_blog_pages(header, bottom):
    for b in BLOGS:
        crumbs = [("Blog", "blog.html"), (b["title"], b["page"])]
        hero = page_hero(b["category"].title(), b["title"], b["excerpt"], IMG[b["img"]], crumbs)
        secs = "\n".join(
            '          <h2>%s</h2>\n          <p>%s</p>' % (h, p) for h, p in BLOG_BODIES[b["key"]])
        body = "\n".join([
            '    <!-- Article body -->',
            '    <section class="page-section">',
            '      <div class="carousel-container">',
            '        <div class="article-body" style="margin: 0 auto;">',
            secs,
            '          <p><a href="blog.html" style="color:#c79a3b; font-weight:600;">&larr; Back to all travel guides</a></p>',
            '        </div>',
            '      </div>',
            '    </section>',
            page_cta("Questions About Planning?",
                     "Our team answers every enquiry personally, usually within a few hours."),
        ])
        write_page(b["page"],
                   "%s | Seatle Tours & Travel Africa" % b["title"],
                   "%s - travel guide by Seatle Tours & Travel Africa." % b["excerpt"],
                   hero, body, None, header, bottom)


# --------------------------------------------------------------------------
# main.js patching
# --------------------------------------------------------------------------

def patch_js(js):
    # 1) Replace the blocked search handlers with a redirect to tours.html
    start_marker = "    // ===================================\n    // SEARCH FORM HANDLER"
    end_marker = "    // ===================================\n    // TESTIMONIALS SLIDER"
    i, j = js.find(start_marker), js.find(end_marker)
    assert i != -1 and j != -1 and i < j, "search handler block not found"
    new_search = '''    // ===================================
    // SEARCH FORM HANDLER - SEND FILTERS TO TOURS PAGE
    // ===================================
    const searchForm = document.querySelector('.search-form');
    const heroSearchForm = document.getElementById('heroSearchForm');

    function submitSearchFilters() {
        const destination = document.getElementById('destination')?.value || '';
        const tourType = document.getElementById('tour-type')?.value || '';
        const duration = document.getElementById('duration')?.value || '';
        const travelers = document.getElementById('travelers')?.value || '';

        const params = new URLSearchParams();
        if (destination) params.set('destination', destination);
        if (tourType) params.set('type', tourType);
        if (duration) params.set('duration', duration);
        if (travelers) params.set('travelers', travelers);

        const qs = params.toString();
        window.location.href = 'tours.html' + (qs ? '?' + qs : '');
    }

    [searchForm, heroSearchForm].filter(f => f).forEach(form => {
        form.removeAttribute('action');
        form.removeAttribute('method');
        form.addEventListener('submit', function(e) {
            e.preventDefault();
            submitSearchFilters();
        });
        const submitButton = form.querySelector('.search-submit, button[type="submit"]');
        if (submitButton) {
            submitButton.addEventListener('click', function(e) {
                e.preventDefault();
                submitSearchFilters();
            });
        }
    });

'''
    js = js[:i] + new_search + js[j:]

    # 2) Search pill now opens the tours page
    js = js.replace("// Prevent redirect - page doesn't exist yet",
                    "// Go to the tours listing page")
    js = js.replace("console.log('Search clicked - tours page not yet created');",
                    "window.location.href = 'tours.html';")

    # 3) Remove the temporary navigation blockers (steps 1-4 of the nuclear block)
    nstart = js.find("    // ===================================\n    // PREVENT TOUR CARD CLICKS")
    nend = js.find("    // STEP 5:")
    if nstart != -1 and nend != -1 and nstart < nend:
        js = js[:nstart] + js[nend:]

    # 4) Sticky mini nav links -> real pages
    for label, href in [("<a href=\"#\">Destinations</a>", "destinations.html"),
                        ("<a href=\"#\">Tours</a>", "tours.html"),
                        ("<a href=\"#\">Experiences</a>", "experiences.html"),
                        ("<a href=\"#\">Themes</a>", "tours.html"),
                        ("<a href=\"#\">Gallery</a>", "gallery.html"),
                        ("<a href=\"#travel-guides\">Guide</a>", "blog.html"),
                        ("<a href=\"#\">About Us</a>", "about.html"),
                        ("<a href=\"#\">Contact</a>", "contact.html"),
                        ("<a href=\"#\" class=\"sticky-mini-nav-cta\">Enquire Now</a>", "contact.html")]:
        old, new = label, label.replace('href="#"', 'href="%s"' % href).replace('href="#travel-guides"', 'href="%s"' % href)
        js = js.replace(old, new)
    js = js.replace('<a href="#" class="sticky-mini-nav-cta">Enquire Now</a>',
                    '<a href="contact.html" class="sticky-mini-nav-cta">Enquire Now</a>')

    # 5) Append tours-page filtering + enquiry form success handling
    js += '''
// ===================================
// TOURS PAGE FILTERING (tours.html)
// ===================================
document.addEventListener('DOMContentLoaded', () => {
    const grid = document.getElementById('toursGrid');
    const filterForm = document.getElementById('toursFilterForm');

    function applyTourFilters() {
        if (!grid) return;
        const destination = (document.getElementById('destination')?.value || '').trim();
        const tourType = (document.getElementById('tour-type')?.value || '').trim();
        const duration = (document.getElementById('duration')?.value || '').trim();

        const params = new URLSearchParams(window.location.search);
        const fromUrl = ['destination', 'type', 'duration', 'travelers'];
        const urlMap = { type: 'tour-type' };
        fromUrl.forEach(key => {
            const val = params.get(key);
            if (val) {
                const el = document.getElementById(urlMap[key] || key);
                if (el) el.value = val;
            }
        });

        let visible = 0;
        grid.querySelectorAll('.carousel-card').forEach(card => {
            const cardDest = card.getAttribute('data-destination') || '';
            const cardType = card.getAttribute('data-type') || '';
            const cardDays = parseInt(card.getAttribute('data-days') || '0', 10);

            let show = true;
            if (destination && cardDest !== destination) show = false;
            if (tourType && cardType !== tourType) show = false;
            if (duration && show) {
                const [min, max] = duration === '15+' ? [15, 9999] : duration.split('-').map(Number);
                if (cardDays < min || cardDays > max) show = false;
            }
            card.style.display = show ? '' : 'none';
            if (show) visible++;
        });

        const empty = grid.querySelector('.listing-empty');
        if (empty) empty.style.display = visible === 0 ? 'block' : 'none';
    }

    if (filterForm) {
        filterForm.addEventListener('submit', function(e) {
            e.preventDefault();
            const params = new URLSearchParams();
            const d = document.getElementById('destination')?.value;
            const t = document.getElementById('tour-type')?.value;
            const du = document.getElementById('duration')?.value;
            if (d) params.set('destination', d);
            if (t) params.set('type', t);
            if (du) params.set('duration', du);
            const qs = params.toString();
            window.history.replaceState({}, '', 'tours.html' + (qs ? '?' + qs : ''));
            applyTourFilters();
        });
    }

    applyTourFilters();

    // ===================================
    // ENQUIRY FORM SUCCESS MESSAGE
    // ===================================
    const enquiryForm = document.getElementById('enquiryForm');
    if (enquiryForm) {
        enquiryForm.addEventListener('submit', function(e) {
            e.preventDefault();
            const required = enquiryForm.querySelectorAll('[required]');
            let valid = true;
            required.forEach(f => {
                if (!f.value.trim()) {
                    valid = false;
                    f.style.borderColor = '#dc3545';
                    f.addEventListener('input', function() { this.style.borderColor = ''; }, { once: true });
                }
            });
            if (!valid) return;
            const success = document.getElementById('formSuccess');
            if (success) {
                success.classList.add('show');
                success.scrollIntoView({ behavior: 'smooth', block: 'center' });
            }
            enquiryForm.reset();
        });
    }
});
'''
    return js


# --------------------------------------------------------------------------
# Run
# --------------------------------------------------------------------------

def main():
    with open(IDX, encoding="utf-8") as f:
        index = f.read()
    index = fix_index(index)
    with open(IDX, "w", encoding="utf-8") as f:
        f.write(index)
    print("index.html links fixed")

    # Extract shared chrome slices from the fixed homepage
    h_start = index.index("    <!-- Site Header:")
    h_end = index.index("    <!-- Hero Section -->")
    header = index[h_start:h_end].rstrip() + "\n"

    b_start = index.index("    <!-- Footer -->")
    b_end = index.index("    <!-- Scripts -->")
    bottom = index[b_start:b_end].rstrip() + "\n"

    build_listing_pages(header, bottom)
    build_destination_pages(header, bottom)
    build_tour_pages(header, bottom)
    build_experience_pages(header, bottom)
    build_blog_pages(header, bottom)

    with open(JS, encoding="utf-8") as f:
        js = f.read()
    with open(JS, "w", encoding="utf-8") as f:
        f.write(patch_js(js))
    print("main.js patched")


if __name__ == "__main__":
    main()

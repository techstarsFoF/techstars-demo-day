"""Builds index.html and companies/*.html from the data below.

Edit company info in COMPANIES, then run from the project folder:
    python3 tools/build.py
"""
import html
import os
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

EVENT = {
    "name": "Techstars Future of Food",
    "event": "Demo Day Showcase",
    "eyebrow": "Demo Day Showcase · December 2026",
    "headline": "Meet the companies",
    "intro": "Eight startups building the future of food. Tap a logo to meet the founders and learn what they’re working on.",
}

# Google Form for "I'd like to help". Responses go to the Sheet linked to the form.
# url: the form's viewform address. company_entry: the number from "entry.NNN" in a pre-filled link
# for the form's company question, so each company page opens the form with that company chosen.
# While url is empty the button is left off every page.
INTEREST_FORM = {
    "url": "https://docs.google.com/forms/d/e/1FAIpQLScv8YI0UDhokZo1EUtNNruSLtksvUJROPzMU_mHKKIy98Q7Vg/viewform",
    "company_entry": "611366011",
}

# Leave a field out (or empty) to show a placeholder on the page.
# colors: (brand, dark ink for text/borders, soft tint for backgrounds) — sampled from each logo.
COMPANIES = [
    dict(slug="shelflife", name="Shelflife", colors=("#D4694B", "#8F3B24", "#FCEEE8"),
         linkedin="https://www.linkedin.com/company/shelflifeai/",
         about=("Shelflife is the expiration intelligence platform for grocery retail. By automating expiration "
                "date tracking, Shelflife gives retailers real-time visibility into their perishable inventory, "
                "reducing labor, cutting shrink, and capturing margin that would otherwise expire. Shelflife is the "
                "first system to capture the expiration date of every product from receiving through sale, and is "
                "turning that industry-first dataset into a new generation of AI-powered optimization that boosts "
                "margin and cuts food waste."),
         team=[("Samhita Karnati", "CEO")],
         ask=False),  # no ask: the How You Can Help section is left off
    dict(slug="2daloop", name="2DaLoop", colors=("#2E4A9A", "#0B0B3D", "#E9EDF8"),
         linkedin="https://www.linkedin.com/company/2daloop/",
         about=("U.S. retailers lose an average of $1 million in revenue per store due to mistakes and outright "
                "fraud at self-checkout—all because they rely on barcodes as the sole product identifier. While "
                "legacy loss-prevention solutions track the shopper, 2DaLoop’s visual AI compares the actual "
                "product in a customer’s hands to the scanned barcode in real time. Using existing store hardware, "
                "2DaLoop eliminates shrink at the point of sale before the receipt prints and inventory walks out "
                "the door."),
         team=[("George Mitri", "CEO"), ("Miguel Ortiz", "CAIO"), ("Mitchell Foster", "COO")],
         ask=("Connections at a Retailer OR contacts who manage Inventory/Warehouse Management System (IMS/WMS) "
              "as we would love to connect with them!"),),
    dict(slug="greazly", name="Greazly", colors=("#2B2B2B", "#111111", "#F0EFEC"),
         linkedin="https://www.linkedin.com/company/greazly/",
         about=("Greazly helps manufacturers prevent unplanned downtime by verifying that grease reaches critical "
                "machine components on schedule. Its wireless sensors alert maintenance teams when greasing is "
                "missed, and about 1,300 are in use across six industries, detecting greasing events with 99.3% "
                "accuracy. One customer saved $1.2 million in the first year after investing $160,000 to deploy "
                "roughly 350 sensors. Greazly holds two U.S. patents, serves Intel in Israel, and recently signed "
                "Phillips 66 as its first U.S. customer ahead of a planned U.S. office opening in early 2027."),
         team=[("Amir Schwartz", "CEO"), ("Aviv Kienen", "CTO"), ("Aviran Yaacov", "Advisor")],
         ask=False),  # no ask: the How You Can Help section is left off
    dict(slug="skyacres", name="SkyAcres", colors=("#5E9443", "#355D22", "#EEF5E8"),
         linkedin="https://www.linkedin.com/company/skyacres-agrotechnologies-inc/",
         about=("SkyAcres builds Drop-In indoor farms for the cold storage rooms, packhouses, and barns farmers "
                "already own. Our growing modules roll in on wheels and plug into a standard outlet, with no "
                "plumbing, no pumps and no HVAC retrofit, while computer vision releases beneficial insects "
                "automatically in place of chemical sprays. We sell the hardware upfront, the customer owns and "
                "operates the farm, and we earn a recurring royalty on the produce. With over a million dollars in "
                "equipment sold in the last 12 months, we are expanding from farms into grocery stores in rural "
                "Alaska, with cities and greenhouses next."),
         team=[("Ishaan Kohli", "CEO"), ("Asmehar “Asi” Singh", "CTO"), ("Daanish Arora", "COO")],
         ask=("If you know a fruit packer, grocer or greenhouse operator with space sitting idle, I’d love an "
              "introduction.")),
    dict(slug="verde", name="VERDE Biomaterials", colors=("#1F4D25", "#122E17", "#E7F0E8"),
         linkedin="https://www.linkedin.com/company/verde-biomaterials/",
         about=("VERDE Biomaterials transforms agricultural residues into biodegradable ingredients that replace "
                "petroleum-based materials without compromising performance or cost. We’re starting with personal "
                "care and cosmetics, where growing concerns about microplastics and new European regulations are "
                "driving demand for sustainable alternatives. VERDE’s simple, scalable process and low-cost "
                "feedstocks allow us to offer cost-competitive solutions, and we’re currently working with three "
                "global ingredient manufacturers testing our materials. As we scale, our technology has the "
                "potential to replace fossil-based materials across several industries, from packaging and "
                "coatings to construction."),
         team=[("Danielle Pascoli", "Founder and CEO")],
         ask="Scale-up partners and customer introductions in the personal care space."),
    dict(slug="nanofreeze", name="NanoFreeze", colors=("#22385C", "#142338", "#E8EDF4"),
         linkedin="https://www.linkedin.com/company/nanofreeze/",
         # Company page uses the exact supplied file (square, lots of empty canvas), shown 3x larger.
         page_logo="home/nanofreeze.png", page_logo_scale=3,
         about=("NanoFreeze makes cooling use less energy. For many businesses, cooling is the single biggest line "
                "on the electricity bill. Our patented bio-nanotechnology helps water stay frozen longer and move "
                "heat faster, so cooling equipment works less. Our first product line retrofits the commercial "
                "refrigerators that stores and restaurants already use. It has delivered verified savings of up to "
                "44% in hundreds of refrigerators for companies like AB InBev and Postobón, PepsiCo’s regional "
                "distributor in Latin America. Our second product line, currently in development, is an additive "
                "for industrial chillers in factories, buildings and data centers, where a single machine can use "
                "$400K of electricity a year. We expect it to cut that by around 30%."),
         team=[("Isabel Pulido", "CEO"), ("Santiago Saenz Ariza", "CRO"), ("Paola Sarmiento", "COO")],
         ask=("We’re looking for introductions to strengthen our chiller pipeline, and connections in Latin "
              "America’s food and beverage industry.")),
    dict(slug="pinto", name="Pinto Robotics", colors=("#C42020", "#2E2E2E", "#FBEAEA"),
         linkedin="https://www.linkedin.com/company/pinto-robotics/",
         about=("Restaurants in the US spend $5 billion every year manually packing sauce cups. At Pinto, we "
                "created PODS, a patented countertop device that automates the entire process by dispensing, filling, and "
                "sealing sauce cups, saving restaurants up to 80% off their prep time. We’re currently in our pilot "
                "phase with 14 active deployments across multiple national restaurant brands who combined have over "
                "10s of thousands of locations. We are starting with sauce packing and building towards a future of "
                "automated kitchen prep."),
         team=[("Gustavo Castillo", "CEO"), ("Violet Gillespie", "CTO"), ("Hayden Clay", "Head of Ops")],
         ask="Intros to restaurant operators."),
    dict(slug="oscar", name="Oscar AI", colors=("#1F3F72", "#152C52", "#E6EFF8"),
         linkedin="https://www.linkedin.com/company/oscaraidata/",
         about=("Oscar AI is the first AI-native operating system for quick-service restaurant owners. Multi-unit "
                "operators juggle 5-25 point solutions and hundreds of daily reports. Oscar connects that data, from "
                "POS to accounting, and tells every owner, operator and field team what to act on in real time. "
                "Customers see a 5-7% lift in store-level profit across thousands of locations, including "
                "franchisees of Burger King, Popeyes, Jimmy John’s, Sonic, Dunkin’ and many more."),
         team=[("Quratul-Ann Malik", "CEO"), ("Adam Kelemen", "Head of Growth")],
         ask=False),  # no ask: the How You Can Help section is left off
]

e = html.escape

LINKEDIN_SVG = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M4.98 3.5a2.5 2.5 0 1 1 0 5 '
                '2.5 2.5 0 0 1 0-5zM3 9.75h4v11H3zM9.5 9.75h3.8v1.6h.06c.53-.95 1.83-1.95 3.77-1.95 4.03 0 4.77 '
                '2.5 4.77 5.75v5.6h-4v-4.96c0-1.18-.02-2.7-1.7-2.7-1.7 0-1.96 1.28-1.96 2.6v5.06h-4z"/></svg>')
HELP_SVG = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" '
            'stroke-linecap="round" stroke-linejoin="round" d="M12 20.5s-7.5-4.6-7.5-10.2A4.3 4.3 0 0 1 12 7.6a4.3 '
            '4.3 0 0 1 7.5 2.7c0 5.6-7.5 10.2-7.5 10.2z"/></svg>')
ARROW = '<span class="arrow" aria-hidden="true">→</span>'


def head(title, desc, up):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#ffffff">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fira+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{up}styles.css">
</head>
"""


def topbar(up, current):
    links = "\n".join(
        f'      <li><a href="{up}companies/{c["slug"]}.html"{" aria-current=" + chr(34) + "page" + chr(34) if c["slug"] == current else ""}>'
        f'<img src="{up}assets/logos/{c["slug"]}.png" alt="">{e(c["name"])}</a></li>'
        for c in COMPANIES)
    home_cur = ' aria-current="page"' if current == "home" else ""
    return f"""<header class="topbar">
  <a class="wordmark" href="{up}index.html">
    <span class="wm-main">techstars<span class="wm-us">_</span></span>
    <span class="wm-sub">Future of Food</span>
  </a>
  <span class="pill">{e(EVENT['event'])}</span>
  <button class="menu-btn" aria-label="Open menu" aria-expanded="false" aria-controls="menu"><span></span><span></span><span></span></button>
</header>
<div class="menu-scrim"></div>
<nav class="menu" id="menu" aria-label="Site">
  <div class="menu-head">
    <span class="menu-title">{e(EVENT['event'])}</span>
    <button class="close" aria-label="Close menu">&times;</button>
  </div>
  <ul class="menu-home"><li><a href="{up}index.html"{home_cur}>All companies</a></li></ul>
  <p class="menu-label">Companies</p>
  <ul class="menu-list">
{links}
  </ul>
</nav>
"""


def footer(up):
    links = "\n".join(f'        <li><a href="{up}companies/{c["slug"]}.html">{e(c["name"])}</a></li>' for c in COMPANIES)
    return f"""<footer class="site-footer">
  <div class="wrap footer-grid">
    <div>
      <p class="f-brand">techstars<span class="wm-us">_</span> Future of Food</p>
      <p class="f-sub">{e(EVENT['event'])} · Powered by Ecolab</p>
    </div>
    <nav aria-label="Companies">
      <ul class="f-links">
{links}
      </ul>
    </nav>
  </div>
</footer>
<script src="{up}menu.js"></script>
</body>
</html>
"""


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def initials(name):
    # Skip quoted nicknames like “Asi”, so Asmehar “Asi” Singh becomes AS
    words = [p for p in name.split() if p[0].isalpha()]
    return "".join(p[0] for p in words[:2]).upper()


# ---------- Landing page ----------
# Home page logo boxes use the companies' original files exactly as supplied (assets/logos/home/).
HOME_LOGOS = {
    "shelflife": "shelflife.png", "2daloop": "2daloop.png", "greazly": "greazly.png",
    "skyacres": "skyacres.png", "verde": "verde.png", "nanofreeze": "nanofreeze.png",
    "pinto": "pinto.png", "oscar": "oscar.webp",
}
cards = "\n".join(
    f"""    <li class="logo-box logo-{c['slug']}" style="--i:{i}">
      <a href="companies/{c['slug']}.html" style="--brand-soft:{c['colors'][2]}">
        <img src="assets/logos/home/{HOME_LOGOS[c['slug']]}" alt="{e(c['name'])}">
      </a>
    </li>"""
    for i, c in enumerate(COMPANIES))

# Hero: clean photo with the white Techstars / Ecolab lockup on top.
HERO = """  <figure class="hero hero-layered">
    <img class="hero-photo" src="assets/hero-photo.jpg" alt="">
    <img class="hero-lockup" src="assets/hero-lockup.png" alt="Techstars Future of Food, powered by Ecolab">
  </figure>"""

index = head(f"{EVENT['name']} {EVENT['event']}", e(EVENT["intro"]), "")
index += '<body class="home">\n' + topbar("", "home")
index += f"""<main>
{HERO}

  <section class="intro wrap">
    <p class="eyebrow">{e(EVENT['eyebrow'])}</p>
    <h1>{e(EVENT['headline'])}</h1>
    <p class="lede">{e(EVENT['intro'])}</p>
  </section>

  <section class="wrap" aria-label="Companies">
    <ul class="logo-grid">
{cards}
    </ul>
  </section>
</main>
"""
index += footer("")
write(os.path.join(ROOT, "index.html"), index)

# ---------- Company pages ----------
for i, c in enumerate(COMPANIES):
    name = e(c["name"])
    up = "../"

    about = (f'<p>{e(c["about"])}</p>' if c.get("about") else
             f'<p class="placeholder">Add a 2–4 sentence description of what {name} does.</p>')

    # The CEO is always listed first; everyone else keeps the order given.
    team = sorted(c.get("team") or [], key=lambda p: "CEO" not in p[1])
    if team:
        people = "\n".join(
            f"""      <li class="person">
        <span class="avatar" aria-hidden="true">{e(initials(n))}</span>
        <span><span class="p-name">{e(n)}</span>{f'<span class="p-role">{e(r)}</span>' if r else ''}</span>
      </li>""" for n, r in team)
    else:
        people = "\n".join(
            """      <li class="person is-placeholder">
        <span class="avatar" aria-hidden="true">?</span>
        <span><span class="p-name">Founder Name</span><span class="p-role">Title</span></span>
      </li>""" for _ in range(2))

    ask = (f'<p>{e(c["ask"])}</p>' if c.get("ask") else
           f'<p class="placeholder">Add what {name} is looking for at {e(EVENT["event"])}.</p>')
    ask_section = "" if c.get("ask") is False else f"""
    <section class="block ask">
      <h2>How You Can Help</h2>
      <div class="ask-card">
        {ask}
      </div>
    </section>
"""

    btns = []
    if c.get("linkedin"):
        btns.append(f'<a class="btn btn-li" href="{e(c["linkedin"])}" target="_blank" rel="noopener">{LINKEDIN_SVG}LinkedIn</a>')
    else:
        btns.append(f'<span class="btn btn-li is-placeholder" title="LinkedIn link coming soon">{LINKEDIN_SVG}LinkedIn</span>')
    if INTEREST_FORM["url"]:
        form_url = INTEREST_FORM["url"]
        if INTEREST_FORM["company_entry"]:
            form_url += f'?usp=pp_url&entry.{INTEREST_FORM["company_entry"]}={quote(c["name"])}'
        btns.append(f'<a class="btn btn-help" href="{e(form_url)}" target="_blank" rel="noopener">'
                    f'{HELP_SVG}I’d like to help</a>')
    btn_html = "\n        ".join(btns)

    prev_c = COMPANIES[i - 1]
    next_c = COMPANIES[(i + 1) % len(COMPANIES)]

    def pager_card(p, label, cls):
        return (f'<a class="pager-card {cls}" href="{p["slug"]}.html"><span class="pager-label">{label}</span>'
                f'<span class="pager-name">{e(p["name"])}</span></a>')

    if c.get("page_logo"):
        brand_img = (f'<img class="scaled" src="../assets/logos/{c["page_logo"]}" alt="" '
                     f'style="--k:{c.get("page_logo_scale", 1)}">')
    else:
        brand_img = f'<img src="../assets/logos/{c["slug"]}.png" alt="">'

    prev_html = pager_card(prev_c, "← Previous", "prev")
    next_html = pager_card(next_c, "Next →", "next")

    page = head(f"{name} · {EVENT['name']}", f"{name} at {EVENT['name']} {EVENT['event']}.", up)
    brand, brand_ink, brand_soft = c["colors"]
    page += (f'<body class="company-page" style="--brand:{brand};--brand-ink:{brand_ink};--brand-soft:{brand_soft}">\n'
             + topbar(up, c["slug"]))
    page += f"""<div class="company-bar">
  <div class="wrap narrow bar-inner">
    <a class="bar-back" href="../index.html"><span aria-hidden="true">←</span> All companies</a>
    <h1 class="bar-name">{name}</h1>
  </div>
</div>
<main>
  <section class="company-hero">
    <div class="wrap narrow">
      <div class="brand-logo" role="img" aria-label="{name} logo">
        {brand_img}
      </div>
    </div>
  </section>

  <div class="wrap narrow company-body">
    <section class="block what">
      <h2>What We Do</h2>
      <div class="what-card">
        {about}
      </div>
    </section>

    <section class="block who">
      <h2>Who We Are</h2>
      <p class="block-sub">Find us at {e(EVENT['event'])}</p>
      <ul class="team">
{people}
      </ul>
    </section>
{ask_section}
    <section class="block connect">
      <h2>Connect With Us</h2>
      <div class="btn-row">
        {btn_html}
      </div>
    </section>

    <nav class="pager" aria-label="More companies">
      {prev_html}
      {next_html}
    </nav>
  </div>
</main>
"""
    page += footer(up)
    write(os.path.join(ROOT, "companies", c["slug"] + ".html"), page)

print("Built index.html and", len(COMPANIES), "company pages")

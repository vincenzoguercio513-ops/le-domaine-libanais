# -*- coding: utf-8 -*-
"""Génère les pages HTML statiques du site (index, carte, crédits).

Usage : python tools/build.py   (depuis la racine du dépôt)
Les fichiers générés sont commités : aucun build n'est nécessaire sur Render.
"""
import json
import os
import re
from html import escape

from menu_data import SECTIONS, LUNCH

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://le-domaine-libanais.onrender.com"

SITE = {
    "name": "Le Domaine Libanais",
    "phone": "01 82 38 01 06",
    "phone_href": "tel:+33182380106",
    "email": "ledomainelibanais@gmail.com",
    "street": "13 rue du Rocher",
    "complement": "Centre commercial du Domaine",
    "city": "94440 Santeny",
    "facebook": "https://www.facebook.com/domainelibanais",
    "instagram": "https://www.instagram.com/ledomainelibanais/",
    "maps": "https://www.google.com/maps/search/?api=1&query=Le+Domaine+Libanais+13+rue+du+Rocher+94440+Santeny",
    "pdf": "assets/docs/carte-le-domaine-libanais.pdf",
}

# --------------------------------------------------------------------------
# Icônes (tracés Lucide, licence ISC)
# --------------------------------------------------------------------------
ICONS = {
    "phone": '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/>',
    "menu": '<path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/>',
    "pin": '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/>',
    "mail": '<rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>',
    "clock": '<circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/>',
    "truck": '<path d="M14 18V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v11a1 1 0 0 0 1 1h2"/><path d="M15 18H9"/><path d="M19 18h2a1 1 0 0 0 1-1v-3.65a1 1 0 0 0-.22-.624l-3.48-4.35A1 1 0 0 0 17.52 8H14"/><circle cx="17" cy="18" r="2"/><circle cx="7" cy="18" r="2"/>',
    "bag": '<path d="M6 2 3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4Z"/><path d="M3 6h18"/><path d="M16 10a4 4 0 0 1-8 0"/>',
    "utensils": '<path d="M3 2v7c0 1.1.9 2 2 2h4a2 2 0 0 0 2-2V2"/><path d="M7 2v20"/><path d="M21 15V2a5 5 0 0 0-5 5v6c0 1.1.9 2 2 2h3Zm0 0v7"/>',
    "leaf": '<path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.48 19 2c1 2 2 4.18 2 8 0 5.5-4.78 10-10 10Z"/><path d="M2 21c0-3 1.85-5.36 5.08-6C9.5 14.52 12 13 13 12"/>',
    "chef": '<path d="M17 21a1 1 0 0 0 1-1v-5.35c0-.457.316-.844.727-1.041a4 4 0 0 0-2.134-7.589 5 5 0 0 0-9.186 0 4 4 0 0 0-2.134 7.588c.411.198.727.585.727 1.041V20a1 1 0 0 0 1 1Z"/><path d="M6 17h12"/>',
    "download": '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" x2="12" y1="15" y2="3"/>',
    "calendar": '<rect width="18" height="18" x="3" y="4" rx="2"/><path d="M16 2v4"/><path d="M8 2v4"/><path d="M3 10h18"/>',
    "chat": '<path d="M7.9 20A9 9 0 1 0 4 16.1L2 22Z"/>',
    "heart": '<path d="M19 14c1.49-1.46 3-3.21 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z"/>',
    "info": '<circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/>',
    "instagram": '<rect width="20" height="20" x="2" y="2" rx="5" ry="5"/><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"/><line x1="17.5" x2="17.51" y1="6.5" y2="6.5"/>',
    "facebook": '<path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/>',
    "arrow": '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
    "car": '<path d="M19 17h2c.6 0 1-.4 1-1v-3c0-.9-.7-1.7-1.5-1.9C18.7 10.6 16 10 16 10s-1.3-1.4-2.2-2.3c-.5-.4-1.1-.7-1.8-.7H5c-.6 0-1.1.4-1.4.9l-1.4 2.9A3.7 3.7 0 0 0 2 12v4c0 .6.4 1 1 1h2"/><circle cx="7" cy="17" r="2"/><path d="M9 17h6"/><circle cx="17" cy="17" r="2"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2"/><path d="M12 20v2"/><path d="m4.93 4.93 1.41 1.41"/><path d="m17.66 17.66 1.41 1.41"/><path d="M2 12h2"/><path d="M20 12h2"/><path d="m6.34 17.66-1.41 1.41"/><path d="m19.07 4.93-1.41 1.41"/>',
    "ticket": '<path d="M2 9a3 3 0 0 1 0 6v2a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-2a3 3 0 0 1 0-6V7a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2Z"/><path d="M13 5v2"/><path d="M13 17v2"/><path d="M13 11v2"/>',
}
STAR = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01z"/></svg>'


def icon(name):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">'
            f'{ICONS[name]}</svg>')


def leaf_mark(uid, cls="brand-mark", color="#8a9a83"):
    """Feuille segmentée inspirée du logo (lignes découpées via un masque)."""
    return (f'<svg class="{cls}" viewBox="0 0 34 42" aria-hidden="true" focusable="false"><defs><mask id="lm-{uid}">'
            '<rect width="34" height="42" fill="#fff"/><g stroke="#000" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round">'
            '<path d="M9 9l7.5 7L25 8"/><path d="M2 21l15 8 15-9"/><path d="M16.5 16v13"/><path d="M3 34l14-5"/></g></mask></defs>'
            f'<path mask="url(#lm-{uid})" fill="{color}" d="M17 1c9 7.5 16 16.5 16 25.5C33 35 26 41 17 41S1 35 1 26.5C1 17.5 8 8.5 17 1z"/></svg>')


def price(p, euro=True):
    return f'<span class="price">{p}<small>{" €" if euro else ""}</small></span>'


VEG_BADGE = f'<span class="veg-badge" title="Végétarien">{icon("leaf")}<span class="visually-hidden">Végétarien</span></span>'

# --------------------------------------------------------------------------
# Gabarit commun
# --------------------------------------------------------------------------
NAV = [
    ("index.html#maison", "La maison", "home"),
    ("index.html#formules", "Formules", "home"),
    ("index.html#traiteur", "Traiteur", "home"),
    ("index.html#infos", "Horaires et accès", "home"),
]


THEME_JS = "<script>document.documentElement.classList.replace('no-js','js');</script>"


def head(title, desc, canonical, extra=""):
    return f"""<!doctype html>
<html lang="fr" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<meta name="theme-color" content="#f7f1e6">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="restaurant">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:site_name" content="Le Domaine Libanais">
<meta property="og:image" content="{BASE}/assets/img/site/hero-mezzes.webp">
<meta property="og:image:alt" content="Table de mezzes libanais">
<meta property="og:locale" content="fr_FR">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="assets/fonts/rakkas.woff2" as="font" type="font/woff2" crossorigin>
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/css/fonts.css?v=3">
<link rel="stylesheet" href="assets/css/style.css?v=20">
{THEME_JS}
{extra}
</head>
"""


def header(page):
    links = []
    for href, label, _ in NAV:
        if page == "home":
            href = href.replace("index.html", "")
        links.append(f'<li><a href="{href}">{label}</a></li>')
    current = ' aria-current="page"' if page == "carte" else ""
    return f"""<a class="skip-link" href="#contenu">Aller au contenu</a>
<header class="site-header" id="top">
  <div class="container header-inner">
    <a class="brand" href="index.html" aria-label="Le Domaine Libanais, accueil">
      {leaf_mark("h")}
      <span class="brand-text"><span class="brand-name">Le Domaine Libanais</span><span class="brand-sub">Restaurant &amp; traiteur libanais · Santeny</span></span>
    </a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="menu-principal" aria-label="Ouvrir le menu"><span></span></button>
    <nav class="main-nav" id="menu-principal" aria-label="Navigation principale">
      <ul>
        {''.join(links)}
        <li><a class="btn btn-primary" href="carte.html"{current}>{icon("menu")}Voir la carte</a></li>
      </ul>
    </nav>
  </div>
</header>
"""


def footer():
    return f"""<footer class="site-footer">
  <div class="container">
    <div class="footer-main">
      <a class="brand" href="index.html" aria-label="Le Domaine Libanais, accueil">
        {leaf_mark("f", color="#b9c5b2")}
        <span class="brand-text"><span class="brand-name">Le Domaine Libanais</span><span class="brand-sub">Restaurant &amp; Traiteur</span></span>
      </a>
      <p class="footer-address">
        <a href="{SITE['maps']}" target="_blank" rel="noopener">{SITE['street']}, {SITE['complement']}, {SITE['city']}</a><br>
        <a href="{SITE['phone_href']}">{SITE['phone']}</a> · <a href="mailto:{SITE['email']}">{SITE['email']}</a><br>
        Du lundi au samedi, 11h à 14h et 18h à 22h. Fermé le dimanche.
      </p>
      <div class="socials">
        <a href="{SITE['instagram']}" target="_blank" rel="noopener" aria-label="Instagram (nouvel onglet)">{icon("instagram")}</a>
        <a href="{SITE['facebook']}" target="_blank" rel="noopener" aria-label="Facebook (nouvel onglet)">{icon("facebook")}</a>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© <span data-year>2026</span> Le Domaine Libanais · Santeny</span>
      <span><a href="mentions-legales.html">Mentions légales</a> · <a href="credits.html#confidentialite">Cookies et confidentialité</a> · <a href="credits.html">Crédits photos</a></span>
    </div>
  </div>
</footer>
<div class="mobile-bar" aria-label="Actions rapides">
  <a class="btn btn-ghost" href="{SITE['phone_href']}">{icon("phone")}Appeler</a>
  <a class="btn btn-primary" href="carte.html">{icon("menu")}La carte</a>
</div>
<script src="assets/js/main.js?v=9" defer></script>
</body>
</html>
"""


def img(src, alt, w, h, cls="", eager=False):
    loading = ('loading="eager"' if eager == "soon" else 'fetchpriority="high"') if eager else 'loading="lazy"'
    c = f' class="{cls}"' if cls else ""
    return f'<img{c} src="{src}" alt="{escape(alt)}" width="{w}" height="{h}" {loading} decoding="async">'


def find_item(name):
    for s in SECTIONS:
        for it in s.get("items", []):
            if it["name"] == name:
                return it
    raise KeyError(name)


# --------------------------------------------------------------------------
# Page d'accueil
# --------------------------------------------------------------------------
def build_index():
    jsonld = {
        "@context": "https://schema.org",
        "@type": "Restaurant",
        "@id": BASE + "/#restaurant",
        "name": SITE["name"],
        "url": BASE + "/",
        "image": [BASE + "/assets/img/site/hero-mezzes.webp", BASE + "/assets/img/site/salle.webp"],
        "logo": BASE + "/assets/img/site/logo-full.webp",
        "servesCuisine": ["Libanaise", "Méditerranéenne"],
        "priceRange": "€€",
        "telephone": "+33182380106",
        "email": SITE["email"],
        "address": {"@type": "PostalAddress", "streetAddress": "13 rue du Rocher, Centre commercial du Domaine",
                    "postalCode": "94440", "addressLocality": "Santeny", "addressCountry": "FR"},
        "geo": {"@type": "GeoCoordinates", "latitude": 48.7274, "longitude": 2.5739},
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "opens": "11:00", "closes": "14:00"},
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "opens": "18:00", "closes": "22:00"},
        ],
        "hasMenu": BASE + "/carte.html",
        "areaServed": [{"@type": "City", "name": c} for c in
                       ["Santeny", "Marolles-en-Brie", "Servon", "Lésigny", "Mandres-les-Roses", "Villecresnes"]],
        "foundingDate": "2021",
        "sameAs": [SITE["facebook"], SITE["instagram"]],
    }
    extra = f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>'

    def card(name, image, tag, wide=False, alt=None, title=None):
        it = find_item(name)
        cls = "dish-card is-wide reveal" if wide else "dish-card reveal"
        w, h = (800, 600)
        return f"""<a class="{cls}" href="carte.html">
          <div class="dish-media">{img(f"assets/img/plats/{image}.webp", alt or it["name"], w, h)}</div>
          <div class="dish-body">
            <span class="dish-tag">{tag}</span>
            <h3>{title or it["name"].rstrip("*")}</h3>
            <p>{escape(it["desc"])}</p>
            <div class="dish-meta"><span class="visually-hidden">Prix</span>{price(it["price"])}</div>
          </div>
        </a>"""

    peek_items = [("Hommos", "houmous"), ("Taboulé", "taboule"), ("Kébbé boulette", "kebbe"),
                  ("Falafel", "falafel"), ("Assiette du Domaine*", "brochettes"), ("Knéfé", "knefe"), ("Baklawa", "baklawa")]
    peek = "\n            ".join(
        f'<li><a href="carte.html">{img(f"assets/img/plats/{im}.webp", "", 800, 600, eager="soon")}'
        f'<span class="peek-name">{escape(n.rstrip("*"))}</span>{price(find_item(n)["price"])}</a></li>'
        for n, im in peek_items)

    dishes = "\n".join([
        card("Hommos", "houmous", "Mezze froide", wide=True, alt="Hommos nappé d'huile d'olive, persil et paprika"),
        card("Taboulé", "taboule", "Mezze froide", alt="Taboulé au persil frais et blé concassé"),
        card("Kébbé boulette", "kebbe", "Mezze chaude · 2 pièces", alt="Boulettes de kébbé dorées et menthe fraîche"),
        card("Falafel", "falafel", "Mezze chaude · 2 pièces", alt="Falafels croustillants"),
        card("Knéfé", "knefe", "Dessert", alt="Knéfé au fromage fondu et éclats de pistache"),
        card("Fatayer", "fatayer", "Mezze chaude · 2 pièces", alt="Fatayer, chaussons aux épinards citronnés"),
        card("Assiette du Domaine*", "brochettes", "L'assiette signature", wide=True, alt="Brochettes grillées", title="Assiette du Domaine"),
    ])

    formulas = f"""
      <article class="formula reveal">
        <p class="when">À partager</p>
        <h3>Formule pour 2</h3>
        <ul><li>4 mezzes froides</li><li>3 paires de mezzes chaudes</li></ul>
        {price("35")}
      </article>
      <article class="formula reveal">
        <p class="when">À partager</p>
        <h3>Formule pour 4</h3>
        <ul><li>6 mezzes froides</li><li>6 paires de mezzes chaudes</li></ul>
        {price("60")}
      </article>
      <article class="formula reveal">
        <p class="when">Midi en semaine</p>
        <h3>Menu sandwich</h3>
        <ul><li>1 sandwich</li><li>1 mezze chaude ou froide</li><li>1 baklawa ou 1 boisson</li></ul>
        <span class="price"><small>dès </small>12<small> €</small></span>
      </article>
      <article class="formula reveal">
        <p class="when">Midi en semaine</p>
        <h3>Menu assiette</h3>
        <ul><li>1 assiette kafta, taouk ou mixte</li><li>1 mezze chaude</li><li>1 boisson</li></ul>
        <span class="price"><small>dès </small>16,5<small> €</small></span>
      </article>"""

    # --- Vitrine : plateaux de la vitrine réfrigérée, avec étiquette de prix ---
    trays = [("Hommos", "houmous"), ("Taboulé", "taboule"), ("Moutabal batenjen", "moutabal"),
             ("Kébbé boulette", "kebbe"), ("Fatayer", "fatayer"), ("Baklawa", "baklawa")]
    tray_html = "\n".join(
        f'''<li class="tray"><a href="carte.html#{"desserts" if n == "Baklawa" else ("mezzes-chaudes" if n in ("Kébbé boulette", "Fatayer") else "mezzes-froides")}">
              {img(f"assets/img/plats/{im}.webp", n, 800, 600, eager="soon")}
              <span class="tray-label"><span class="tray-name">{escape(n)}</span>{price(find_item(n)["price"])}</span>
            </a></li>'''
        for n, im in trays)

    # --- Index de la carte : une ligne par rubrique, avec le prix de départ ---
    def to_f(p):
        return float(p.replace(",", "."))
    rows = []
    for s in SECTIONS:
        if s.get("lunch"):
            rows.append((s["id"], s["title"], len(LUNCH), min(to_f(m["price"]) for m in LUNCH)))
            continue
        rows.append((s["id"], s["title"], len(s["items"]), min(to_f(i["price"]) for i in s["items"])))
    def fmt(v):
        return (f"{v:.1f}".rstrip("0").rstrip(".")).replace(".", ",")
    tile_img = {"mezzes-froides": "houmous", "mezzes-chaudes": "kebbe", "sandwichs": "chawarma", "plats": "brochettes",
                "viandes": "kafta", "formules": "mezzes-table", "menu-midi": "taouk", "desserts": "baklawa"}

    TILE_ALT = {"mezzes-froides": "Hommos à l'huile d'olive", "mezzes-chaudes": "Boulettes de kébbé",
                "sandwichs": "Chawarma", "plats": "Brochettes grillées", "viandes": "Brochettes de kafta",
                "formules": "Mezzes à partager sur une table", "menu-midi": "Brochettes de taouk", "desserts": "Baklawa"}

    def tile(sid, t, n, v):
        pic = (f'<span class="idx-pic">{img(f"assets/img/plats/{tile_img[sid]}.webp", TILE_ALT[sid], 800, 600)}</span>'
               if sid in tile_img else "")
        cls = "idx-tile" + ("" if sid in tile_img else " idx-tile--small")
        return (f'<li class="{cls}"><a href="carte.html#{sid}">{pic}<span class="idx-body">'
                f'<span class="idx-title">{escape(t)}</span><span class="idx-meta">{n} choix</span>'
                f'<span class="idx-price">dès {fmt(v)} €</span></span></a></li>')
    rows.sort(key=lambda r: 0 if r[0] in tile_img else 1)
    index_html = "\n        ".join(tile(*r) for r in rows)

    # --- Grille de la carte : tailles variées, la rubrique phare en grand ---
    rows_by_id = {r[0]: r for r in rows}
    bento_order = [("mezzes-froides", "big"), ("mezzes-chaudes", ""), ("sandwichs", ""), ("plats", "wide"),
                   ("viandes", ""), ("desserts", ""), ("menu-midi", ""), ("formules", "")]

    def bento(sid, size):
        _, t, n, v = rows_by_id[sid]
        cls = "bento-tile" + (f" bento-tile--{size}" if size else "")
        return (f'<li class="{cls}"><a href="carte.html#{sid}">'
                f'{img(f"assets/img/plats/{tile_img[sid]}.webp", TILE_ALT[sid], 800, 600)}'
                f'<span class="bento-body"><span class="bento-title">{escape(t)}</span>'
                f'<span class="bento-meta">{n} choix</span><span class="bento-price">dès {fmt(v)} €</span></span></a></li>')
    bento_html = "\n        ".join(bento(sid, size) for sid, size in bento_order)
    more_html = "\n        ".join(
        f'<li><a href="carte.html#{sid}"><span class="more-title">{escape(t)}</span><span class="more-meta">{n} choix</span>'
        f'<span class="bento-price">dès {fmt(v)} €</span></a></li>'
        for sid, t, n, v in rows if sid not in tile_img)

    # --- Ardoise : formules à partager et menus du midi (données de la carte) ---
    def slate_row(name, desc, p, prefix=""):
        return (f'<li><div class="slate-line"><span class="slate-name">{escape(name)}</span><span class="slate-dots" aria-hidden="true"></span>'
                f'<span class="slate-price">{prefix}{p} €</span></div><p>{escape(desc)}</p></li>')
    share = "".join(slate_row(i["name"].rstrip("*"), i["desc"], i["price"])
                    for s in SECTIONS if s["id"] == "formules" for i in s["items"])
    midi = "".join(slate_row(m["title"], ", ".join(m["items"]), m["price"]) for m in LUNCH)

    html = head(
        "Le Domaine Libanais · Restaurant et traiteur à Santeny",
        "Restaurant et traiteur libanais à Santeny (94) : mezzes, grillades, chawarma et pâtisseries orientales. Sur place, à emporter ou en livraison. Du lundi au samedi.",
        BASE + "/",
        extra,
    ) + "<body>\n" + header("home") + f"""
<main id="contenu">
  <section class="hero" aria-labelledby="hero-titre">
    <div class="hero-media">{img("assets/img/site/salle.webp", "La salle du Domaine Libanais à Santeny : vitrine de mezzes, tables blanches et suspensions", 1379, 1400, eager=True)}</div>
    <div class="container hero-inner">
      <p class="pill">Restaurant et traiteur libanais · Santeny</p>
      <h1 id="hero-titre">Le Domaine Libanais</h1>
      <p class="hero-lead">Mezzes, grillades et pâtisseries du Liban, préparés par un chef qui cuisine depuis plus de trente ans. Sur place, à emporter ou livrés chez vous.</p>
      <div class="hero-actions">
        <a class="btn btn-primary" href="carte.html">{icon("menu")}Voir la carte</a>
        <a class="btn btn-outline-light" href="{SITE['phone_href']}">{icon("phone")}{SITE['phone']}</a>
      </div>
    </div>
  </section>

  <div class="facts">
    <ul class="container facts-list">
      <li><span class="status-dot" data-open-status aria-live="polite">Du lundi au samedi, 11h à 14h et 18h à 22h</span></li>
      <li><span class="stars" aria-hidden="true">{STAR * 5}</span><span>4,8 sur plus de 200 avis Google</span></li>
      <li>{icon("pin")}<span>13 rue du Rocher, centre commercial du Domaine</span></li>
      <li>{icon("truck")}<span>Livraison dans 6 communes</span></li>
    </ul>
  </div>

  <section class="block carte-block" id="signatures" aria-labelledby="index-titre">
    <div class="container">
      <div class="block-head block-head--split">
        <div>
          <h2 id="index-titre">La carte, rubrique par rubrique</h2>
          <p>Près de 60 plats, du mezze au dessert, et une large part végétarienne.</p>
        </div>
        <a class="btn btn-ghost" href="{SITE['pdf']}" download>{icon("download")}Carte en PDF</a>
      </div>
      <ul class="bento">
        {bento_html}
      </ul>
      <ul class="bento-more">
        {more_html}
      </ul>
    </div>
  </section>

  <section class="block story" id="maison" aria-labelledby="maison-titre">
    <div class="container story-grid">
      <figure class="story-photo">
        {img("assets/img/site/batroun-port.webp", "Le vieux port de Batroun, sur la côte nord du Liban, au coucher du soleil", 960, 640)}
        <blockquote class="story-quote">
          <p>« Citronnade de Batroun, la citronnade de ma ville »</p>
          <cite>Sur la carte, rubrique boissons</cite>
        </blockquote>
      </figure>
      <div class="story-text">
        <p class="pill">À Santeny depuis 2021</p>
        <h2 id="maison-titre">Une cuisine du Liban</h2>
        <p class="lead">Notre chef cuisine depuis plus de trente ans, d'abord au Liban puis en France, dans des maisons prestigieuses.</p>
        <p>Sa carte mêle authenticité et originalité : mezzes à partager, brochettes marinées, chawarma rôti à la broche et pâtisseries à la fleur d'oranger.</p>
      </div>
    </div>
    <ul class="container stats">
      <li><strong>30 ans</strong><span>de cuisine, au Liban puis en France</span></li>
      <li><strong>2021</strong><span>ouverture au centre commercial du Domaine</span></li>
      <li><strong>60 plats</strong><span>à la carte, du mezze au dessert</span></li>
    </ul>
  </section>

  <section class="block room" aria-labelledby="salle-titre">
    <div class="container room-grid">
      <div class="room-photos">
        <figure class="room-main">{img("assets/img/plats/mezzes.webp", "Assortiment de mezzes libanais : hommos, moutabal, taboulé et fatayer", 800, 600)}</figure>
        <figure class="room-side">{img("assets/img/site/mouhallabieh-maison.webp", "Mouhallabieh maison aux éclats de pistache", 800, 1000)}</figure>
        <div class="room-tiles" aria-hidden="true"></div>
      </div>
      <div class="room-text">
        <p class="pill">Au centre commercial du Domaine</p>
        <h2 id="salle-titre">Sur place, à emporter ou livré</h2>
        <p>Une salle claire aux murs vert d'eau, des photos anciennes du Liban et la vitrine des mezzes au centre.</p>
        <ul class="ways">
          <li><a href="#infos"><span class="way-icon">{icon("utensils")}</span><span><strong>Sur place</strong>Salle et terrasse, du lundi au samedi</span></a></li>
          <li><a href="{SITE['phone_href']}"><span class="way-icon">{icon("bag")}</span><span><strong>À emporter</strong>Commandez par téléphone, c'est prêt à votre arrivée</span></a></li>
          <li><a href="#infos"><span class="way-icon">{icon("truck")}</span><span><strong>Livraison</strong>Santeny et cinq communes voisines</span></a></li>
        </ul>
      </div>
    </div>
  </section>

  <section class="block slate-block" id="formules" aria-labelledby="formules-titre">
    <div class="container">
      <div class="block-head">
        <h2 id="formules-titre">Formules et menus du midi</h2>
        <p>Les menus du midi sont servis du lundi au vendredi, hors jours fériés.</p>
      </div>
      <div class="slate">
        <div class="slate-col">
          <h3>À partager</h3>
          <ul>{share}</ul>
        </div>
        <div class="slate-col">
          <h3>Le midi, en semaine</h3>
          <ul>{midi}</ul>
        </div>
      </div>
      <p class="slate-note"><a href="carte.html#formules">Voir le détail dans la carte</a></p>
    </div>
  </section>

  <section class="block caterer" id="traiteur" aria-labelledby="traiteur-titre">
    <div class="container caterer-grid">
      <div class="caterer-text">
        <p class="pill pill--light">Traiteur</p>
        <h2 id="traiteur-titre">Vos événements, nos mezzes</h2>
        <p class="lead">Anniversaire, repas de famille, fête d'entreprise ou buffet : nous composons avec vous un menu à votre goût, du plateau de mezzes au buffet complet.</p>
        <p>Appelez-nous avec le nombre d'invités et la date, on s'occupe du reste.</p>
        <div class="hero-actions">
          <a class="btn btn-light" href="{SITE['phone_href']}">{icon("phone")}Appeler le traiteur</a>
          <a class="btn btn-outline-light" href="mailto:{SITE['email']}?subject=Demande%20traiteur">{icon("mail")}Demander un devis</a>
        </div>
      </div>
      <figure class="caterer-photo">{img("assets/img/plats/mezzes-table.webp", "Plusieurs mezzes servis ensemble sur une table", 800, 600)}</figure>
    </div>
  </section>

  <section class="block faq" id="questions" aria-labelledby="faq-titre">
    <div class="container faq-grid">
      <div class="faq-head">
        <h2 id="faq-titre">Questions fréquentes</h2>
        <p>Une autre question ? Appelez-nous, on vous répond avec plaisir.</p>
        <a class="btn btn-ghost" href="{SITE['phone_href']}">{icon("phone")}{SITE['phone']}</a>
      </div>
      <div class="faq-list">
        <details open><summary>Êtes-vous ouverts le dimanche ?</summary><p>Non, le restaurant est fermé le dimanche. Il est ouvert du lundi au samedi, de 11h à 14h et de 18h à 22h.</p></details>
        <details><summary>Livrez-vous à domicile ?</summary><p>Oui, sur commande par téléphone au {SITE['phone']}, à Santeny, Marolles-en-Brie, Servon, Lésigny, Mandres-les-Roses et Villecresnes.</p></details>
        <details><summary>Peut-on commander à emporter ?</summary><p>Oui. Appelez le {SITE['phone']} et passez récupérer votre commande au 13 rue du Rocher, dans le centre commercial du Domaine, où vous pouvez vous garer.</p></details>
        <details><summary>Y a-t-il des plats végétariens ?</summary><p>Oui. Toutes les mezzes froides sont végétariennes, comme le falafel, les fatayer, le samboussek fromage et les rikakat, et un menu végétarien est proposé le midi à 16,5 €. La carte en ligne a un filtre « Végétarien ».</p></details>
        <details><summary>Combien coûte un repas ?</summary><p>Les mezzes vont de 2,5 à 6,5 €, les sandwichs commencent à 7 €, les assiettes à 9 €, les menus du midi à 12 € et la formule de mezzes pour deux coûte 35 €.</p></details>
        <details><summary>Faites-vous traiteur pour les événements ?</summary><p>Oui : anniversaires, repas de famille, fêtes d'entreprise et buffets. Appelez-nous avec le nombre d'invités et la date pour composer le menu.</p></details>
        <details><summary>Acceptez-vous les titres-restaurant ?</summary><p>Oui, les titres-restaurant sont acceptés.</p></details>
      </div>
    </div>
  </section>

  <section class="block visit" id="infos" aria-labelledby="infos-titre">
    <div class="container visit-grid">
      <div class="visit-hours">
        <h2 id="infos-titre">Horaires et accès</h2>
        <p class="pill pill--status"><span class="status-dot" data-open-status aria-live="polite">Du lundi au samedi, 11h à 14h et 18h à 22h</span></p>
        <table class="hours" data-hours>
          <caption class="visually-hidden">Horaires d'ouverture</caption>
          <tbody>
            <tr data-day="1"><th scope="row">Lundi</th><td>11h à 14h, 18h à 22h</td></tr>
            <tr data-day="2"><th scope="row">Mardi</th><td>11h à 14h, 18h à 22h</td></tr>
            <tr data-day="3"><th scope="row">Mercredi</th><td>11h à 14h, 18h à 22h</td></tr>
            <tr data-day="4"><th scope="row">Jeudi</th><td>11h à 14h, 18h à 22h</td></tr>
            <tr data-day="5"><th scope="row">Vendredi</th><td>11h à 14h, 18h à 22h</td></tr>
            <tr data-day="6"><th scope="row">Samedi</th><td>11h à 14h, 18h à 22h</td></tr>
            <tr data-day="0"><th scope="row">Dimanche</th><td>Fermé</td></tr>
          </tbody>
        </table>
        <p class="visit-note">Titres-restaurant acceptés. Parking du centre commercial.</p>
      </div>
      <div class="visit-side">
        <div class="visit-card">
          <h3>Nous trouver</h3>
          <ul class="contact-list">
            <li><a href="{SITE['maps']}" target="_blank" rel="noopener">{icon("pin")}<span>{SITE['street']}, {SITE['complement']}<br>{SITE['city']}</span></a></li>
            <li><a href="{SITE['phone_href']}">{icon("phone")}<span>{SITE['phone']}</span></a></li>
            <li><a href="mailto:{SITE['email']}">{icon("mail")}<span>{SITE['email']}</span></a></li>
          </ul>
          <div class="map-frame" data-map
            data-src="https://www.openstreetmap.org/export/embed.html?bbox=2.5659%2C48.7234%2C2.5819%2C48.7314&amp;layer=mapnik&amp;marker=48.7274%2C2.5739">
            <div class="map-consent">
              <p><strong>Plan interactif</strong><br>Le plan est fourni par OpenStreetMap, un service externe qui recevra votre adresse IP. Il ne s'affiche qu'avec votre accord.</p>
              <button class="btn btn-primary" type="button" data-map-accept>Accepter et afficher le plan</button>
              <a class="map-link" href="{SITE['maps']}" target="_blank" rel="noopener">Ou ouvrir l'itinéraire dans Google Maps</a>
            </div>
          </div>
        </div>
        <div class="visit-card">
          <h3>Livraison</h3>
          <p>Commandez par téléphone, nous livrons à :</p>
          <ul class="chip-list">
            <li>Santeny</li><li>Marolles-en-Brie</li><li>Servon</li><li>Lésigny</li><li>Mandres-les-Roses</li><li>Villecresnes</li>
          </ul>
          <a class="btn btn-primary" href="{SITE['phone_href']}">{icon("phone")}Commander</a>
        </div>
      </div>
    </div>
  </section>
</main>
""" + footer()
    return html


# --------------------------------------------------------------------------
# Page carte
# --------------------------------------------------------------------------
def menu_item(it, badge=True):
    veg = " data-veg" if it.get("veg") else ""
    qty = f'<span class="qty">{it["qty"]}</span>' if it.get("qty") else ""
    vb = VEG_BADGE if (it.get("veg") and badge) else ""
    desc = f'<p>{escape(it["desc"])}</p>' if it["desc"] else ""
    text = (f'<div class="row"><h3>{escape(it["name"])}{qty}{vb}</h3><span class="dots" aria-hidden="true"></span>'
            f'{price(it["price"])}</div>{desc}')
    if it.get("img"):
        thumb = img(f"assets/img/plats/{it['img']}.webp", it["name"].rstrip("*"), 800, 600, cls="thumb")
        return f'<li class="menu-item has-thumb"{veg}>{thumb}<div>{text}</div></li>'
    return f'<li class="menu-item"{veg}>{text}</li>'


def featured_card(name, image):
    it = find_item(name)
    veg = " data-veg" if it.get("veg") else ""
    w, h = (720, 720) if image in ("fatayer", "mouhallabieh-maison") else (800, 600)
    if image == "mouhallabieh-maison":
        w, h = 800, 1000
    vb = VEG_BADGE if it.get("veg") else ""
    return f"""<article class="featured reveal"{veg}>
          <figure>{img(f"assets/img/{'site' if image == 'mouhallabieh-maison' else 'plats'}/{image}.webp", it["name"].rstrip("*"), w, h)}</figure>
          <div class="body">
            <div class="row"><h3>{escape(it["name"].rstrip("*"))}{vb}</h3>{price(it["price"])}</div>
            <p>{escape(it["desc"])}</p>
          </div>
        </article>"""


def menu_jsonld():
    def offer(p):
        return {"@type": "Offer", "price": p.replace(",", "."), "priceCurrency": "EUR"}
    sections = []
    for s in SECTIONS:
        if s.get("lunch"):
            items = [{"@type": "MenuItem", "name": m["title"], "description": ", ".join(m["items"]), "offers": offer(m["price"]),
                      **({"suitableForDiet": "https://schema.org/VegetarianDiet"} if m.get("veg") else {})} for m in LUNCH]
        else:
            items = [{"@type": "MenuItem", "name": i["name"].rstrip("*"), **({"description": i["desc"]} if i["desc"] else {}),
                      "offers": offer(i["price"]),
                      **({"suitableForDiet": "https://schema.org/VegetarianDiet"} if i.get("veg") else {})} for i in s["items"]]
        sections.append({"@type": "MenuSection", "name": s["title"], "hasMenuItem": items})
    data = {"@context": "https://schema.org", "@type": "Menu", "@id": BASE + "/carte.html#menu", "name": "Carte du Domaine Libanais",
            "url": BASE + "/carte.html", "inLanguage": "fr", "hasMenuSection": sections,
            "isPartOf": {"@type": "Restaurant", "@id": BASE + "/#restaurant", "name": SITE["name"]}}
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>'


def build_carte():
    nav = "".join(f'<li><a href="#{s["id"]}">{s["title"]}</a></li>' for s in SECTIONS)
    blocks = []
    for s in SECTIONS:
        intro = f'<p>{s["intro"]}</p>' if s.get("intro") else ""
        if s.get("lunch"):
            cards = []
            for m in LUNCH:
                cls = "formula"
                veg = " data-veg" if m.get("veg") else ""
                lis = "".join(f"<li>{escape(x)}</li>" for x in m["items"])
                cards.append(f'<article class="{cls} reveal"{veg}><p class="when">Menu midi</p><h3>{m["title"]}</h3><ul>{lis}</ul>{price(m["price"])}</article>')
            body = f'<div class="lunch-grid">{"".join(cards)}</div><p class="note">*Servie avec deux accompagnements au choix. Accompagnement supplémentaire : 2,5 €.</p>'
            blocks.append(f"""<section class="menu-section no-veg-hide" id="{s["id"]}" aria-labelledby="{s["id"]}-t">
      <div class="container menu-grid">
        <div class="menu-aside"><div class="menu-aside-inner"><h2 id="{s["id"]}-t">{s["title"]}</h2>{intro}
          <figure class="menu-photo">{img("assets/img/plats/taouk.webp", "Brochettes de taouk", 800, 600)}</figure></div></div>
        <div class="menu-main">{body}</div>
      </div>
    </section>""")
            continue
        items = s["items"]
        has_veg = any(i.get("veg") for i in items)
        photo = ""
        if s.get("featured"):
            fn, fim = s["featured"][0]
            folder = "site" if fim == "mouhallabieh-maison" else "plats"
            fw, fh = (800, 1000) if fim == "mouhallabieh-maison" else (720, 720) if fim == "fatayer" else (800, 600)
            photo = f'<figure class="menu-photo">{img(f"assets/img/{folder}/{fim}.webp", fn.rstrip("*"), fw, fh)}</figure>'

        badge = s["id"] not in ("boissons", "bieres-alcools", "sauces")
        lis = "\n        ".join(menu_item(i, badge) for i in items)
        wines = ""
        if s.get("wines"):
            rows = "".join(f'<tr><th scope="row">{n} <span class="qty">{c}</span></th><td class="num">{price(a)}</td><td class="num">{price(b)}</td></tr>' for n, c, a, b in s["wines"])
            wines = f"""<h3 class="wine-title">Vins libanais</h3>
        <table class="wine-table"><caption class="visually-hidden">Vins libanais du domaine Ksara</caption>
          <thead><tr><th scope="col">Domaine Ksara, vallée de la Bekaa</th><th scope="col" class="num">37,5 cl</th><th scope="col" class="num">75 cl</th></tr></thead>
          <tbody>{rows}</tbody></table>"""
        note = f'<div class="callout">{icon("info")}<p>{s["note"]}</p></div>' if s.get("note") else ""
        cls = "menu-section" + ("" if has_veg else " no-veg")
        blocks.append(f"""<section class="{cls}" id="{s["id"]}" aria-labelledby="{s["id"]}-t">
      <div class="container menu-grid">
        <div class="menu-aside"><div class="menu-aside-inner"><h2 id="{s["id"]}-t">{s["title"]}</h2>{intro}<p class="menu-count">{len(items)} choix</p>{photo}</div></div>
        <div class="menu-main">
          <ul class="menu-list">
          {lis}
          </ul>
          {wines}
          {note}
        </div>
      </div>
    </section>""")

    html = head(
        "La carte du Domaine Libanais à Santeny",
        "La carte du Domaine Libanais à Santeny : mezzes froides et chaudes, sandwichs, assiettes, grillades, menus midi, desserts orientaux et vins libanais.",
        BASE + "/carte.html",
        menu_jsonld(),
    ) + '<body class="page-carte">\n' + header("carte") + f"""
<main id="contenu">
  <section class="menu-hero">
    <div class="container menu-hero-grid">
      <div>
        <p class="kicker">Restaurant libanais à Santeny</p>
        <h1>La carte : mezzes, grillades et douceurs</h1>
        <p>Une carte évolutive qui mêle authenticité et originalité. Sur place, à emporter ou en livraison. Prix nets en euros.</p>
      </div>
      <div class="menu-hero-actions">
        <a class="btn btn-ghost" href="{SITE['pdf']}" download>{icon("download")}Télécharger en PDF</a>
        <a class="btn btn-primary" href="{SITE['phone_href']}">{icon("phone")}Commander</a>
      </div>
    </div>
  </section>

  <div class="menu-toolbar">
    <div class="container menu-toolbar-inner">
      <nav class="cat-nav" aria-label="Rubriques de la carte"><ul>{nav}</ul></nav>
      <button class="veg-toggle" type="button" aria-pressed="false" data-veg-toggle>{icon("leaf")}<span>Végétarien<span class="label-long"> uniquement</span></span></button>
    </div>
  </div>

  <div class="menu-sections">
    {"".join(blocks)}
  </div>
  <div class="container"><p class="note" style="margin:48px 0 0">Les photos sont présentées à titre d'illustration. Pour toute allergie ou intolérance, n'hésitez pas à nous demander la composition de nos plats.</p></div>
  <div style="height:64px"></div>
</main>
""" + footer()
    return html


# --------------------------------------------------------------------------
# Crédits
# --------------------------------------------------------------------------
def build_credits():
    credits = json.load(open(os.path.join(ROOT, "assets", "credits.json"), encoding="utf-8"))
    lis = []
    for c in credits:
        lis.append(f"""<li>{img(f"assets/img/{c.get('folder', 'plats')}/{c['name']}.webp", "", 72, 72)}
          <div><strong>{escape(c['title'])}</strong><br>{escape(c['artist'])} · {escape(c['license'])}<br>
          <a href="{escape(c['page'])}" target="_blank" rel="noopener">Source Wikimedia Commons</a></div></li>""")
    html = head("Crédits photos du Domaine Libanais", "Crédits et licences des photographies utilisées sur le site.", BASE + "/credits.html") + "<body>\n" + header("credits") + f"""
<main id="contenu" class="section">
  <div class="container">
    <div class="section-head">
      <p class="kicker">Crédits</p>
      <h1 style="font-size:clamp(2.4rem,5vw,3.6rem)">Crédits photos</h1>
      <p>Les photos de la salle et du mouhallabieh appartiennent au Domaine Libanais. Les photos d'illustration des plats et du port de Batroun proviennent de Wikimedia Commons et sont utilisées conformément à leurs licences (CC0, domaine public, CC BY, CC BY-SA), recadrées et compressées pour le web. Icônes : Lucide (licence ISC).</p>
    </div>
    <ul class="credits-list">
      {"".join(lis)}
    </ul>
    <div class="section-head" id="confidentialite" style="margin-top:64px">
      <h2>Cookies et confidentialité</h2>
      <p>Ce site ne dépose aucun cookie et n'utilise aucun outil de mesure d'audience. Les polices sont hébergées sur le site lui-même. Le plan interactif de la page d'accueil est fourni par OpenStreetMap : il ne se charge que si vous cliquez sur « Accepter et afficher le plan », et cet accord ne vaut que pour la page affichée. Le lien « Itinéraire » ouvre Google Maps dans un nouvel onglet, soumis à la politique de Google.</p>
    </div>
  </div>
</main>
""" + footer()
    return html


def build_mentions():
    html = head("Mentions légales du Domaine Libanais", "Mentions légales du site du Domaine Libanais, restaurant et traiteur libanais à Santeny : éditeur, hébergeur, propriété intellectuelle.",
                BASE + "/mentions-legales.html") + "<body>\n" + header("mentions") + f"""
<main id="contenu" class="section legal">
  <div class="container">
    <div class="section-head">
      <h1 style="font-size:clamp(2.4rem,5vw,3.6rem)">Mentions légales</h1>
    </div>
    <h2>Éditeur du site</h2>
    <p>Le Domaine Libanais, société par actions simplifiée (SAS)<br>
    Siège : 13 rue du Rocher, Centre commercial du Domaine, 94440 Santeny<br>
    SIREN 894 774 041, RCS Créteil<br>
    Téléphone : <a href="{SITE['phone_href']}">{SITE['phone']}</a> · E-mail : <a href="mailto:{SITE['email']}">{SITE['email']}</a><br>
    Directeur de la publication : le président de la société.</p>
    <h2>Hébergeur</h2>
    <p>Render Services, Inc.<br>525 Brannan Street, Suite 300, San Francisco, CA 94107, États-Unis<br>render.com</p>
    <h2>Propriété intellectuelle</h2>
    <p>Les textes, le logo et les photos de la salle appartiennent au Domaine Libanais. Les photos d'illustration des plats proviennent de Wikimedia Commons, sous les licences indiquées sur la page <a href="credits.html">Crédits photos</a>.</p>
    <h2>Données personnelles et cookies</h2>
    <p>Ce site ne dépose aucun cookie et ne collecte aucune donnée. Le détail figure dans la rubrique <a href="credits.html#confidentialite">Cookies et confidentialité</a>.</p>
  </div>
</main>
""" + footer()
    return html


def build_404():
    html = head("Page introuvable · Le Domaine Libanais", "Cette page n'existe pas ou a été déplacée.", BASE + "/").replace(
        '<meta name="theme-color"', '<meta name="robots" content="noindex">\n<meta name="theme-color"') + "<body>\n" + header("404") + f"""
<main id="contenu" class="section">
  <div class="container">
    <div class="section-head">
      <h1 style="font-size:clamp(2.4rem,5vw,3.6rem)">Cette page n'existe pas</h1>
      <p>Elle a peut-être été déplacée. Vous pouvez revenir à l'accueil ou consulter la carte.</p>
    </div>
    <div class="hero-actions" style="display:flex;gap:12px;flex-wrap:wrap">
      <a class="btn btn-primary" href="/carte.html">{icon("menu")}Voir la carte</a>
      <a class="btn btn-ghost" href="/">Retour à l'accueil</a>
    </div>
  </div>
</main>
""" + footer()
    # liens absolus : la page 404 peut être servie depuis n'importe quel chemin
    return re.sub(r'(href|src)="(?!https?:|tel:|mailto:|/|#)', r'\1="/', html)


if __name__ == "__main__":
    for name, fn in [("index.html", build_index), ("carte.html", build_carte), ("credits.html", build_credits),
                     ("mentions-legales.html", build_mentions), ("404.html", build_404)]:
        with open(os.path.join(ROOT, name), "w", encoding="utf-8", newline="\n") as f:
            f.write(fn())
        print("écrit", name)

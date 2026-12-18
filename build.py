#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Ryouken contributors
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Website von Ryōken (猟犬) – Angaben der Website; der Generator ist der gemeinsame Kern site-kit (kit/sitekit.py).

Aufruf:  python3 build.py            # baut nach docs/
         python3 build.py --out DIR  # anderes Zielverzeichnis
Aufbau der Inhalte, Kopffelder und Prüfungen: README.md und tools/INHALTSREGELN.md.
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "kit"))
import sitekit  # noqa: E402  (Kopie aus site-kit, siehe kit/README.md)

SITE_NAME = "Ryōken"
SITE_SHORT = "Cloud-Sicherheitsgraph"
# Öffentliche Adresse (nur für Open-Graph-Angaben; alle Links der Seiten bleiben relativ)
SITE_URL = "https://mupf-dev.github.io/ryouken-site/"
# Der Quellcode von Ryōken ist noch nicht öffentlich – deshalb kein Link auf ein Code-Repository.
# Pfad der Website auf dem Server (nur für die 404-Seite, die GitHub Pages unter beliebigen Pfaden ausliefert).
BASE_PATH = "/ryouken-site/"

LANGS = {
    "de": {
        "dir": "",
        "docs": "doku",
        "search": "suche.html",
        "index_json": "suche-index.json",
        "nav": [
            ("index.html", "Start"),
            ("funktionen.html", "Funktionen"),
            ("architektur.html", "Architektur"),
            ("fahrplan.html", "Fahrplan"),
            ("doku/index.html", "Doku"),
            ("mitmachen.html", "Mitmachen"),
        ],
        "groups": [("konzept", "Konzept"), ("betrieb", "Sicherheit & Betrieb")],
        "t": {
            "skip": "Zum Inhalt springen", "menu": "Menü", "mainnav": "Hauptnavigation",
            "search": "Suche", "search_ph": "Suchen …", "home_label": "Startseite",
            "toc_label": "Inhalt dieser Seite", "toc_title": "Auf dieser Seite",
            "anchor": "Link zu diesem Abschnitt", "crumbs": "Brotkrumen", "start": "Start",
            "docs": "Dokumentation", "pager": "Weitere Seiten", "source": "Aufbereitet aus",
            "switch": "English", "switch_short": "EN", "switch_label": "English version of this page",
            "tagline": "Selbst gehostete Cloud-Sicherheitsplattform in Rust: ein Sicherheitsgraph statt Befundlisten.",
            "og_title": "Ryōken – selbst gehostete Cloud-Sicherheit mit Sicherheitsgraph",
            "foot_license": 'Texte dieser Website unter <a href="https://creativecommons.org/licenses/by/4.0/deed.de" rel="license noopener">CC BY 4.0</a>. Ryōken selbst steht unter FSL-1.1-ALv2 (source-available). Keine Cookies, kein Tracking, keine externen Ressourcen.',
            "foot_links": [("mitmachen.html#lizenz", "Lizenz"), ("mitmachen.html#sicherheit", "Sicherheitslücke melden"),
                           ("suche.html", "Suche"), ("impressum.html", "Impressum"), ("datenschutz.html", "Datenschutz")],
            "foot_nav": "Rechtliches und Service",
            "prefix_note": "",
            "docs_lead": "Begriffe, Sicherheitsmodell und Betrieb von Ryōken.",
            "docs_desc": "Konzept, Sicherheitsmodell und Betrieb von Ryōken.",
            "docs_index_s": "Übersicht über Konzept, Sicherheit und Betrieb",
            "pages": "Seiten",
            "search_label": "Suchbegriff", "search_btn": "Suchen", "search_desc": "Volltextsuche",
            "search_noscript": 'Die Suche benötigt JavaScript. Alternativ: <a href="doku/index.html">Dokumentationsübersicht</a>.',
            "nf_title": "Seite nicht gefunden",
        },
    },
    "en": {
        "dir": "en/",
        "docs": "docs",
        "search": "search.html",
        "index_json": "search-index.json",
        "nav": [
            ("index.html", "Home"),
            ("features.html", "Features"),
            ("architecture.html", "Architecture"),
            ("roadmap.html", "Roadmap"),
            ("docs/index.html", "Docs"),
            ("contribute.html", "Contribute"),
        ],
        "groups": [("konzept", "Concept"), ("betrieb", "Security & operations")],
        "t": {
            "skip": "Skip to content", "menu": "Menu", "mainnav": "Main navigation",
            "search": "Search", "search_ph": "Search …", "home_label": "Home",
            "toc_label": "Contents of this page", "toc_title": "On this page",
            "anchor": "Link to this section", "crumbs": "Breadcrumb", "start": "Home",
            "docs": "Docs", "pager": "More pages", "source": "Adapted from",
            "switch": "Deutsch", "switch_short": "DE", "switch_label": "Deutsche Fassung dieser Seite",
            "tagline": "Self-hosted cloud security platform in Rust: a security graph instead of finding lists.",
            "og_title": "Ryōken – self-hosted cloud security with a security graph",
            "foot_license": 'Website texts under <a href="https://creativecommons.org/licenses/by/4.0/deed.en" rel="license noopener">CC BY 4.0</a>. Ryōken itself is licensed under FSL-1.1-ALv2 (source-available). No cookies, no tracking, no third-party resources.',
            "foot_links": [("contribute.html#license", "License"), ("contribute.html#security", "Report a vulnerability"),
                           ("search.html", "Search"), ("legal-notice.html", "Legal notice"), ("privacy.html", "Privacy policy")],
            "foot_nav": "Legal and service",
            "prefix_note": "",
            "docs_lead": "Concepts, security model and operations of Ryōken.",
            "docs_desc": "Concept, security model and operations of Ryōken.",
            "docs_index_s": "Overview of concept, security and operations",
            "pages": "Pages",
            "search_label": "Search term", "search_btn": "Search", "search_desc": "Full-text search",
            "search_noscript": 'Search needs JavaScript. Alternatively, browse the <a href="docs/index.html">documentation overview</a>.',
            "nf_title": "Page not found",
        },
    },
}

# Logo (Inline-SVG, 32×32): Graph-Knoten mit Spur – der Spürhund folgt einem Pfad durch den Graphen bis zum Ziel (Ring).
# Klassen logo-bg (Akzentfläche), logo-cloud (Kontur), logo-wire (Linien), logo-dots (Punkte) färben sich über das Theme.
LOGO_SVG = (
    '<svg class="logo" viewBox="0 0 32 32" width="28" height="28" aria-hidden="true" focusable="false">'
    '<rect width="32" height="32" rx="6" class="logo-bg"/>'
    '<path d="M7.5 24L13 18.5L19 21L22.9 14M13 18.5L10.5 10M19 21L25 24.5" class="logo-wire" fill="none" '
    'stroke-linecap="round" stroke-linejoin="round" style="stroke-width:1.7"/>'
    '<circle cx="7.5" cy="24" r="2" class="logo-dots"/><circle cx="13" cy="18.5" r="2.3" class="logo-dots"/>'
    '<circle cx="19" cy="21" r="2" class="logo-dots"/><circle cx="10.5" cy="10" r="1.6" class="logo-dots"/>'
    '<circle cx="25" cy="24.5" r="1.6" class="logo-dots"/>'
    '<circle cx="24.5" cy="10.5" r="3.7" class="logo-cloud"/><circle cx="24.5" cy="10.5" r="1.3" class="logo-dots"/></svg>'
)

# Umbruchstellen der Kopfzeile (px): kompakt, enger, Menü-Schalter – abhängig von der Länge der Navigation.
# Werte so wählen, dass die Kopfzeile bis zur dritten Stelle einzeilig bleibt (im Browser schmaler ziehen).
NAV_BREAKPOINTS = (1100, 990, 900)

sitekit.configure(
    root=ROOT, site_name=SITE_NAME, site_short=SITE_SHORT, base_path=BASE_PATH,
    site_url=SITE_URL, og_image="assets/img/vorschau.png",  # 1200×630, Startseite dunkel
    nav_breakpoints=NAV_BREAKPOINTS, langs=LANGS, logo_svg=LOGO_SVG,
)

if __name__ == "__main__":
    sys.exit(sitekit.run())

#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Ryouken contributors
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Prüft die generierte Website (und die Quellen) auf verbotene Inhalte – Muster dieser Website.

Die Prüflogik und die gemeinsamen Muster stehen im Kern site-kit (kit/leakcheck.py).
Endet mit Code 1, wenn etwas gefunden wird. Nur Standardbibliothek.

Aufruf:  python3 check-leaks.py [VERZEICHNIS ...]   (Standard: docs content)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "kit"))
import leakcheck as lc  # noqa: E402  (Kopie aus site-kit, siehe kit/README.md)

lc.PATTERNS += [
    ("Ticketschlüssel", re.compile(r"\bRYOU-\d+", re.I)),  # Schlüssel des Projekts im internen Projektmanagement
    # Die Betriebs-Instanz ist privat: keine internen Domains/Hosts, keine Subscription-/Tenant-IDs
    ("Interne Domains/Instanzen", re.compile(r"miefda\.(org|ai)\b|[a-z0-9-]+\.miefda\.|\bforgejo\b|\bzoraxy\b", re.I)),
    ("UUID (Subscription-/Tenant-ID)", re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b", re.I)),
    # Der Code-Repository-Link ist noch privat
    ("Link auf privates Code-Repo", re.compile(r"github\.com/mupf-dev/ryouken(?!-site)\b", re.I)),
]
lc.PATTERNS += lc.RUST_PATTERNS

lc.ALLOW_LINES += [
    # öffentliche Adressen des Projekts (Repository und diese Website); sonst bleibt der Accountname verboten
    re.compile(r"mupf-dev\.github\.io/ryouken-site/"),
    # „Hetzner“ (großgeschrieben) als künftig unterstützter Cloud-Anbieter ist öffentlicher Inhalt;
    # kleingeschriebene Fundstellen und hcloud/Build-Infrastruktur bleiben verboten.
    re.compile(r"\bHetzner\b"),
]

if __name__ == "__main__":
    sys.exit(lc.run(ROOT, sys.argv[1:]))

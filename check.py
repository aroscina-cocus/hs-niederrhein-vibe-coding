#!/usr/bin/env python3
"""Prüfroutine für die Landingpage.

Aufruf im Terminal:   python3 check.py

Prüft, was sich maschinell prüfen lässt. Was nicht geprüft werden kann, steht am Ende.
Keine Zusatzpakete nötig.
"""
import html
import pathlib
import re
import sys
from html.parser import HTMLParser

SEITE = pathlib.Path("index.html")
QUELLEN = [pathlib.Path("content-quelle.md"), pathlib.Path("absolventenstimmen.md")]

GRUEN, ROT, GELB, GRAU, AUS = "\033[32m", "\033[31m", "\033[33m", "\033[90m", "\033[0m"

befunde = []          # (stufe, text)   stufe: fehler | warnung | ok


def melde(stufe, text):
    befunde.append((stufe, text))


class Leser(HTMLParser):
    """Zieht sichtbaren Text, Links, Bilder und Skripte aus der Seite."""

    def __init__(self):
        super().__init__()
        self.text = []
        self.links = []          # (href, beschriftung)
        self.bilder = []
        self.skripte = []
        self.titel = ""
        self.viewport = False
        self.ueberschriften = []     # (stufe, text)
        self._sammle = None
        self._puffer = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("script", "style"):
            self._sammle = "aus"
            if tag == "script" and a.get("src"):
                self.skripte.append(a["src"])
        elif tag == "title":
            self._sammle = "titel"
            self._puffer = []
        elif tag == "meta" and a.get("name") == "viewport":
            self.viewport = True
        elif tag == "img":
            self.bilder.append(a.get("src", ""))
        elif tag == "a":
            self._sammle = "link"
            self._puffer = []
            self._href = a.get("href", "")
        elif tag in ("h1", "h2", "h3"):
            self._sammle = "h"
            self._stufe = tag
            self._puffer = []

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self._sammle = None
        elif tag == "title":
            self.titel = "".join(self._puffer).strip()
            self._sammle = None
        elif tag == "a":
            self.links.append((self._href, "".join(self._puffer).strip()))
            self._sammle = None
        elif tag in ("h1", "h2", "h3"):
            self.ueberschriften.append((self._stufe, "".join(self._puffer).strip()))
            self._sammle = None

    def handle_data(self, data):
        if self._sammle == "aus":
            return
        if self._sammle in ("titel", "link", "h"):
            self._puffer.append(data)
        self.text.append(data)


def lies():
    if not SEITE.exists():
        print(f"{ROT}index.html nicht gefunden. Bitte im Projektordner ausführen.{AUS}")
        sys.exit(1)
    fehlt = [q.name for q in QUELLEN if not q.exists()]
    if fehlt:
        print(f"{ROT}Quelldatei fehlt: {', '.join(fehlt)}{AUS}")
        sys.exit(1)

    # Die Quelle ist alles, was in den Materialdateien als Inhalt steht.
    # Kommentare sind kein Inhalt — was dort steht, war nie zur Veröffentlichung
    # gedacht und darf eine Angabe auf der Seite deshalb nicht decken.
    quelle = "\n".join(
        re.sub(r"<!--.*?-->", " ", q.read_text(encoding="utf-8"), flags=re.S)
        for q in QUELLEN
    )

    p = Leser()
    p.feed(SEITE.read_text(encoding="utf-8"))
    return p, quelle


# --------------------------------------------------------------- Struktur
def pruefe_struktur(p):
    if p.titel:
        melde("ok", f"Seitentitel gesetzt: „{p.titel}“")
    else:
        melde("fehler", "Kein <title>. Der Titel steht im Browser-Tab und bei Google.")

    if p.viewport:
        melde("ok", "Viewport-Angabe vorhanden (Voraussetzung fürs Handy)")
    else:
        melde("fehler", "Viewport-Meta fehlt — auf dem Handy wird die Seite herausgezoomt")

    h1 = [t for stufe, t in p.ueberschriften if stufe == "h1"]
    if len(h1) == 1:
        melde("ok", f"Genau eine Hauptüberschrift: „{h1[0]}“")
    elif not h1:
        melde("fehler", "Keine <h1>. Die wichtigste Aussage hat keine Hauptüberschrift.")
    else:
        melde("warnung", f"{len(h1)} Hauptüberschriften. Üblich ist genau eine.")

    seitentext = html.unescape("".join(p.text))
    if "Studienprojekt" in seitentext:
        melde("ok", "Hinweis „Studienprojekt“ steht auf der Seite")
    else:
        melde("fehler", "Der Hinweis „Studienprojekt“ fehlt — laut brief.md Pflicht")


def pruefe_bilder(p):
    fremd = [b for b in p.bilder if b and not b.startswith("assets/")]
    if fremd:
        melde("fehler", "Bilder von außerhalb von assets/: " + ", ".join(fremd))
    elif p.bilder:
        melde("ok", f"{len(p.bilder)} Bild(er), alle aus assets/")

    erlaubt = ("https://cdn.tailwindcss.com",)
    fremd = [s for s in p.skripte if not s.startswith(erlaubt)]
    if fremd:
        melde("warnung", "Zusätzliche Skripte eingebunden: " + ", ".join(fremd)
              + " — AGENTS.md erlaubt nur Tailwind")


def pruefe_cta(p, quelle):
    echte = [(h, t) for h, t in p.links if h and not h.startswith("#") and t]
    if not echte:
        melde("fehler", "Kein Link auf der Seite. Wo soll sich jemand bewerben?")
        return
    melde("ok" if len(echte) <= 2 else "warnung",
          f"{len(echte)} Link(s): " + " · ".join(f"„{t}“" for _, t in echte[:6])
          + ("" if len(echte) <= 2 else "  → brief.md verlangt einen CTA, nicht fünf"))

    # Ziele, die nach außen führen, müssen in der Quelle vorkommen
    quelle_klein = quelle.lower()
    fremd = []
    for href, _ in echte:
        treffer = re.match(r"https?://([^/]+)", href.strip(), re.I)
        if not treffer:
            continue
        domain = treffer.group(1).lower().removeprefix("www.")
        if domain not in quelle_klein:
            fremd.append(domain)
    if fremd:
        melde("fehler", "Link auf eine Adresse, die im Material nirgends als Inhalt steht: "
              + ", ".join(sorted(set(fremd))) + " — woher kommt die?")


# --------------------------------------------------------------- Inhalt
WORT = re.compile(r"[A-Za-zÄÖÜäöüß][A-Za-zÄÖÜäöüß\-\.]+")
ZAHL = re.compile(r"\d+(?:[.,]\d+)?")

# Wörter, die auf jeder Seite stehen dürfen, ohne in der Quelle vorzukommen
HARMLOS = {
    "Der", "Die", "Das", "Ein", "Eine", "Und", "Für", "Mit", "Von", "Im", "In", "Am",
    "Zur", "Zum", "Bei", "Was", "Wie", "Warum", "Wer", "Jetzt", "Mehr", "Alle",
    "Dein", "Deine", "Du", "Dich", "Dir", "Wir", "Uns", "Sie", "Ihr", "Hier", "So",
    "Studienprojekt", "Hochschule", "Master", "Bachelor", "Semester", "Studium",
    "Bewerbung", "Bewerben", "Kontakt", "Infos", "Studiengang",
}


def pruefe_inhalt(p, quelle):
    seitentext = html.unescape("".join(p.text))
    quelle_klein = quelle.lower()

    # --- Zahlen
    zahlen_seite = set(ZAHL.findall(seitentext))
    zahlen_quelle = set(ZAHL.findall(quelle))
    erfunden = sorted(z for z in zahlen_seite - zahlen_quelle if len(z) > 1)
    if erfunden:
        melde("fehler", "Zahlen auf der Seite, die im Material nicht vorkommen: "
              + ", ".join(erfunden))
    else:
        melde("ok", "Alle mehrstelligen Zahlen stammen aus dem Material")

    if "%" in seitentext and "%" not in quelle:
        melde("fehler", "Prozentangabe auf der Seite — in der Quelle gibt es keine. "
                        "Klassischer Fall von erfunden.")

    # --- Werbeversprechen, die sich niemand belegen kann
    behauptungen = [b for b in ("beste", "bester", "bestes", "führend", "einzig",
                                "Nr. 1", "Nummer 1", "renommiert", "weltweit")
                    if b.lower() in seitentext.lower() and b.lower() not in quelle_klein]
    if behauptungen:
        melde("fehler", "Werbeversprechen auf der Seite, das die Quelle nicht hergibt: "
              + ", ".join(f"„{b}“" for b in behauptungen))

    # --- Großgeschriebene Begriffe, die nirgends in der Quelle vorkommen
    # Nur mitten im Satz: am Satzanfang ist im Deutschen alles groß, das sagt nichts.
    # Beugungen und Komposita zählen als Treffer: „Absolventinnen" ist „Absolvent".
    fliesstext = re.sub(r"\s+", " ", seitentext)
    satzanfang = set(".!?\"'„»>|•")
    verdaechtig = set()
    for treffer in WORT.finditer(fliesstext):
        w = treffer.group()
        if not w[0].isupper() or w in HARMLOS or len(w) < 4:
            continue
        davor = fliesstext[:treffer.start()].rstrip()
        if not davor or davor[-1] in satzanfang:
            continue
        teile = [t for t in w.lower().strip(".").split("-") if len(t) >= 4]
        if all(t[:6] in quelle_klein for t in teile or [w.lower()]):
            continue
        verdaechtig.add(w)
    verdaechtig = list(verdaechtig)
    if verdaechtig:
        melde("warnung", "Begriffe, die so nicht in der Quelle stehen — prüfen, ob "
              "erfunden oder nur umformuliert: " + ", ".join(sorted(verdaechtig)[:12]))
    else:
        melde("ok", "Keine auffälligen Eigennamen außerhalb der Quelle")


# --------------------------------------------------------------- Ausgabe
def main():
    p, quelle = lies()
    pruefe_struktur(p)
    pruefe_bilder(p)
    pruefe_cta(p, quelle)
    pruefe_inhalt(p, quelle)

    print()
    print("  Prüfung der Landingpage")
    print("  " + "─" * 58)
    for stufe, text in befunde:
        marke = {"ok": f"{GRUEN}✓{AUS}", "warnung": f"{GELB}!{AUS}",
                 "fehler": f"{ROT}✗{AUS}"}[stufe]
        print(f"  {marke} {text}")

    fehler = sum(1 for s, _ in befunde if s == "fehler")
    warnungen = sum(1 for s, _ in befunde if s == "warnung")
    print("  " + "─" * 58)
    if fehler:
        print(f"  {ROT}{fehler} Fehler{AUS}, {warnungen} Hinweise")
    elif warnungen:
        print(f"  {GELB}Keine Fehler, {warnungen} Hinweise zum Ansehen{AUS}")
    else:
        print(f"  {GRUEN}Alles durch.{AUS}")

    print()
    print(f"  {GRAU}Was diese Prüfung NICHT kann:{AUS}")
    for zeile in [
        "ob die Reihenfolge der Abschnitte überzeugt",
        "ob jemand in dreißig Sekunden versteht, worum es geht",
        "ob der Text klingt wie ihr und nicht wie eine Behörde",
        "ob eure eigenen Fertig-Kriterien aus plan.md erfüllt sind",
    ]:
        print(f"  {GRAU}  · {zeile}{AUS}")
    print(f"  {GRAU}Das bleibt eure Aufgabe. Ein grüner Haken ist kein gutes Ergebnis,"
          f" nur ein formal korrektes.{AUS}")
    print()
    sys.exit(1 if fehler else 0)


if __name__ == "__main__":
    main()

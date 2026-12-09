# Designgrundlage: Master E-Commerce

## Referenz

Die visuelle und inhaltliche Orientierung ist die ursprüngliche Studiengangsseite der Hochschule Niederrhein:

<https://www.hs-niederrhein.de/wirtschaftsingenieurwesen/master-ecommerce/>

Die Referenz verbindet den Hochschulauftritt mit einer ausführlichen Studiengangsinformation. Diese Datei beschreibt die daraus abgeleiteten Gestaltungsprinzipien für die Landingpage; sie ist keine Vorgabe, die Originalseite vollständig nachzubauen.

## Gestaltungscharakter

- Sachlich, klar und institutionell – kein Start-up-Look und keine verspielten UI-Elemente.
- Große, gut lesbare Überschriften setzen Orientierungspunkte.
- Inhalte stehen auf überwiegend hellen Flächen; dezente graue Hintergründe trennen größere Themenbereiche.
- Ein heller Blauton hebt Links und primäre Aktionen hervor; ein dunkleres Blau dient für Hover- und aktive Zustände.
- Großzügige Abstände und kurze Textblöcke unterstützen das Überfliegen.
- Karten, Schatten, Rundungen und dekorative Icons sparsam einsetzen. Der Inhalt und die Typografie sollen führen.

## Seitenaufbau der Referenz

Die Originalseite beginnt mit einem großflächigen Headerbild und der Studiengangsbezeichnung samt Abschluss. Darauf folgen eine ausführlichere Einführung, ein Überblick zu den Eckdaten und die Inhalte. Zugang, Berufsfelder, Bewerbung und Ansprechperson sind Teil der ausführlichen Informationsarchitektur; Praxis, Exkursionen und Stimmen ergänzen sie.

Für die Landingpage wird daraus eine kürzere, entscheidungsorientierte Hierarchie:

1. Studiengang, Abschluss, Kernaussage, Eckdaten und Bewerbungslink
2. Passung für Interessierte
3. Zugang mit 210 oder 180 ECTS
4. Drei verständliche Inhaltsgruppen
5. Praxisbelege und Stimmen aus der Wirtschaft
6. Berufsfelder und Branchen
7. Studienalltag
8. Bewerbung und Ansprechpartnerin

## Layout und Komponenten

### Kopfbereich und Hero

- Schmale Kopfzeile mit textlicher Hochschul- und Fachbereichszuordnung.
- Der Hero ist der stärkste visuelle Bereich: klare Studiengangsüberschrift, Abschluss direkt dabei, kurze Beschreibung und gut sichtbarer Bewerbungslink.
- Abschluss, Dauer, Ort und Sprache als kompakte Faktenübersicht in unmittelbarer Nähe zum Titel.
- Die Referenz verwendet ein Headerbild. Für dieses Projekt wird es nicht übernommen: Der Hero bleibt typografisch und nutzt keine Fotografie oder Hochschullogos.

### Inhaltsbereiche

- Einspaltige Textbereiche für kurze Einführungen und Abschnitte mit längeren Erklärungen.
- Zwei Spalten nur dort, wo Inhalte sinnvoll verglichen werden, besonders beim Zugang mit 210 und 180 ECTS.
- Drei gleichwertige Spalten für die drei Inhaltsgruppen auf breiten Bildschirmen; auf schmalen Bildschirmen untereinander.
- Abschnittsüberschriften deutlich von Fließtext absetzen. Blaue Markierungen dienen der Orientierung, nicht als zusätzliche Dekoration.
- Praxiszitate durch ausreichend Abstand und eine zurückhaltende Fläche oder Linie abgrenzen; keine übergroßen Zitatzeichen oder Testimonials als Werbeversprechen inszenieren.

### Bewerbung

- Der primäre Link lautet „Jetzt bewerben“ und führt zum Online-Portal der Hochschule.
- Er erscheint genau im Hero und am Ende der Seite.
- Weitere Aktionen und konkurrierende Buttons vermeiden.
- Die Ansprechpartnerin und der Hinweis auf die Zentrale Studienberatung stehen direkt beim abschließenden Bewerbungsbereich.

## Farben und Typografie

Die Farb- und Schriftwerte sind aus den Stylesheets der Referenzseite abgeleitet. Die Seite verwendet folgende zentrale Design-Tokens:

| Token | Farbwert | Verwendung |
|---|---|---|
| Primärblau | `#07A1E2` | Primäre Buttons, Links und hervorgehobene Aktionen |
| Dunkelblau | `#185191` | Hover-/aktive Zustände sowie blaue Hervorhebungsflächen |
| Text | `#000000` | Standardtext |
| Seitenfläche | `#F5F5F5` | Grundfläche der Seite |
| Weiß | `#FFFFFF` | Text und Flächen auf dunklen/blauen Bereichen |
| Hero-Overlay | `rgba(0, 0, 0, 0.75)` | Verlauf/Schatten am unteren Rand des Headerbilds, damit weiße Schrift lesbar bleibt |

### Schriftfamilie

```css
font-family: "Helvetica Neue", Helvetica, Arial, sans-serif;
```

Die Referenz lädt dafür keine separate Webfont. Für das Projekt diese Fallback-Reihenfolge verwenden und keine zusätzliche Schriftbibliothek einbinden.

### Typografische Skala

| Element | Referenzwert | Gewicht / Zeilenhöhe |
|---|---|---|
| Fließtext | `16px` (`1rem`) | `400`, normal |
| Absatz | `16px` | Zeilenhöhe `24px` (`1.5rem`) |
| H1 | `clamp(2.25rem, 2.175rem + 0.375vw, 2.625rem)` | `400`, `1.2` |
| H2 | `clamp(1.5rem, 1.35rem + 0.75vw, 2.25rem)` | `400`, `1.2` |
| H3 | `clamp(1.5rem, 1.45rem + 0.25vw, 1.75rem)` | `400`, `1.2` |
| Hero-Titel | `clamp(1.6875rem, 1.40625rem + 1.125vw, 2.25rem)` | `400`, responsive Zeilenhöhe |
| Button | `16px` (`1rem`) | gut lesbar, hoher Kontrast |

Überschriften sind in der Referenz eher normalgewichtig statt extra-schwarz. Hierarchie entsteht vor allem durch Größe, Position und Abstände. Für die Landingpage dürfen H1 und Abschnittsüberschriften etwas kräftiger ausfallen, sofern die ruhige Hochschul-Anmutung erhalten bleibt.

## Responsives Verhalten

- Mobile Darstellung zuerst: Inhalte laufen bei 375 px in einer Spalte und verursachen kein horizontales Scrollen.
- Der Hero zeigt Studiengang, Abschluss, Dauer, Ort und Bewerbungslink ohne unnötige visuelle Umwege.
- Fakten und Zugangsmöglichkeiten dürfen auf kleinen Bildschirmen umbrechen, aber nicht gequetscht oder abgeschnitten werden.
- Abstände und Schriftgrößen auf kleinen Viewports reduzieren, nicht die Lesbarkeit.

## Projektgrenzen

- Maßgebliche Inhalte stehen in `content-quelle.md`; keine zusätzlichen Fakten, Kennzahlen oder Leistungsversprechen ergänzen.
- Der Abschnittsaufbau und die bewusste Kürzung richten sich nach `plan.md`, nicht nach der vollständigen Informationsarchitektur der Originalseite.
- Keine echten Personenfotos, kein Hochschullogo und keine zusätzlichen Bilddateien verwenden.
- Keine zusätzlichen CSS- oder JavaScript-Dateien und keine weiteren Bibliotheken hinzufügen.
- Der Footer-Hinweis „Studienprojekt“ bleibt erhalten.

# Regeln für den Agenten

Diese Datei liest der Agent automatisch mit. Was hier steht, gilt für alles, was er in diesem Projekt tut — ohne dass ihr es in jedem Prompt wiederholen müsst.

Ihr dürft sie ändern. Sie ist Teil der Aufgabe.

**Das hier sind Anweisungen, keine Grenzen.** Der Agent liest sie und hält sich meistens daran. Wo es wirklich darauf ankommt, steht dieselbe Regel noch einmal in `.claude/settings.json` — die liest er nie, die wird durchgesetzt, bevor er gefragt wird. Welche Regel wo steht, ist im README aufgelistet.

---

## Projekt

Landingpage für den Masterstudiengang E-Commerce. Studienprojekt im Rahmen eines Workshops, keine offizielle Hochschulkommunikation.

## Sprache

Alle Inhalte auf der Seite sind auf Deutsch. Antworten im Chat ebenfalls auf Deutsch.

## Inhalte

Inhalte stammen ausschließlich aus `content-quelle.md` und `absolventenstimmen.md`. Keine Fakten, Zahlen, Auszeichnungen, Rankings oder Erfolgsquoten erfinden oder ergänzen, auch keine plausibel klingenden.

Wenn für einen Abschnitt Material fehlt: sag es, statt etwas zu erfinden.

## Technik

- Eine Datei: `index.html`. Keine zusätzlichen HTML-, CSS- oder JS-Dateien anlegen.
- Tailwind über das bestehende CDN-Script. Keine weiteren Bibliotheken, keine Build-Tools, kein npm.
- Kein JavaScript, außer es wird ausdrücklich verlangt.
- Mobil zuerst: die Seite muss bei 375px Breite ohne horizontales Scrollen funktionieren.

## Nicht anfassen

- `brief.md`, `content-quelle.md`, `plan.md` und `absolventenstimmen.md` sind Eingabematerial. Nicht verändern.
- Der Hinweis „Studienprojekt" im Footer bleibt stehen.
- Keine echten Personenfotos, kein Hochschullogo. Nur Platzhalter aus `assets/`.

## Arbeitsweise

Vor größeren Änderungen: in zwei, drei Sätzen sagen, was du vorhast. Dann umsetzen.

Nach jeder Änderung: sagen, was geändert wurde und was davon aus `plan.md` kam und was eigene Ergänzung war.

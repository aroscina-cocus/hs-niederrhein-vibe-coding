# Workshop: Vibe Coding

Ihr baut heute eine Landingpage für euren eigenen Studiengang. Ohne Programmierkenntnisse, ohne Installation, alles im Browser.

## Was hier liegt

| Datei | Wofür |
|---|---|
| `index.html` | Die Seite. Das ist die Datei, die der Agent ändert. |
| `brief.md` | Die Aufgabe. Zuerst lesen. |
| `content-quelle.md` | Das Inhaltsmaterial. Daraus wählt ihr aus. |
| `plan.md` | Euer Plan. Den schreibt ihr, bevor der Agent loslegt. |
| `absolventenstimmen.md` | Zitate, die der Fachbereich geschickt hat. |
| `AGENTS.md` | Regeln, an die sich der Agent hält. |
| `check.py` | Prüfroutine für die fertige Seite. |
| `assets/` | Platzhalterbilder. |
| `.devcontainer/` | Beschreibt die Umgebung, in der ihr arbeitet. |
| `.claude/settings.json` | Beschreibt, was ein Agent darf. Siehe unten. |

Die letzten beiden tragen über den Workshop hinaus: **eine Umgebung kennt nur, was in einer Datei steht.** Der Codespace hat `python3` nicht, weil es irgendwo installiert war, sondern weil es in `devcontainer.json` steht. Wer eine Erweiterung vermisst, sucht nicht auf dem Rechner, sondern in dieser Datei.

## So läuft es

**1. Repo forken.** Oben rechts **Fork** → **Create fork**. Ihr bekommt eine eigene Kopie unter eurem Namen. Ab jetzt arbeitet ihr nur noch darin — so bleibt euch das Ergebnis nach dem Workshop erhalten.

**2. Codespace starten.** In eurem Fork: grüner Button **Code** → Reiter **Codespaces** → **Create codespace on main**. Dauert ein, zwei Minuten. Danach habt ihr einen Editor im Browser.

**3. Vorschau öffnen.** Rechtsklick auf `index.html` → **Show Preview**.

Die Seite erscheint als Reiter neben dem Editor und lädt nach jeder Änderung von selbst neu. Kein Terminal, kein zweiter Tab, kein Popup — das ist der Weg, der am wenigsten schiefgeht.

Wer die Seite lieber in einem richtigen Browser-Tab sieht, startet im Terminal einen kleinen Webserver:

```
python3 -m http.server 8000
```

Es erscheint ein Hinweis mit **Open in Browser**. Kommt der Hinweis nicht oder passiert beim Klick nichts, blockiert euer Browser Popups: Reiter **Ports** neben „Terminal" → Rechtsklick auf Port 8000 → *Open in Browser*.

**4. Lesen.** `brief.md`, dann `content-quelle.md`.

**5. Planen.** `plan.md` ausfüllen. Das ist der Teil, der über das Ergebnis entscheidet.

Claude hilft dabei — aber als Fragensteller, nicht als Autor. In claude.ai:

> Ich fülle eine Datei `plan.md` für eine Landingpage aus. Stelle mir nacheinander Fragen, bis du jeden Abschnitt mit meinen Antworten füllen kannst. Eine Frage pro Nachricht. Schlag keine Inhalte vor, die ich nicht genannt habe — frag stattdessen nach. Wenn eine Antwort zu vage ist, um danach zu bauen, sag mir das.

Wenn ihr durch seid:

> Schreib jetzt meine Antworten in der Struktur von `plan.md` auf. Nur das, was ich gesagt habe. Wo etwas fehlt, schreib FEHLT hin statt es auszudenken.

Das Ergebnis in `plan.md` einfügen. Die FEHLT-Stellen füllt ihr selbst.

**6. Plan gegenlesen lassen.** Tauscht den Plan mit dem Nachbartisch. Die Aufgabe für die anderen ist nicht „gib Feedback", sondern:

> Lies den Plan und beschreib uns, wie die Seite aussehen wird. Abschnitt für Abschnitt.

Wo sie ins Raten kommen, ist eine Lücke. Notieren, zurückgeben, eigene Lücken füllen. Fünf Minuten, und sie ersparen euch eine halbe Stunde Nachbessern.

**7. Sichern, bevor der Agent loslegt.** Im Terminal:

```
git add plan.md
git commit -m "Plan steht"
```

Damit habt ihr einen Punkt, zu dem ihr jederzeit zurückkönnt — egal was der Agent gleich anstellt.

**8. Übergeben — in zwei Stufen.** Copilot-Chat öffnen (Seitenleiste oder Strg+Alt+I), Agent-Modus wählen.

Zuerst das Gerüst:

> Lies `plan.md`, `brief.md` und `content-quelle.md`. Baue in `index.html` zuerst nur das Grundgerüst: alle Abschnitte aus dem Plan in der richtigen Reihenfolge, mit Überschriften und kurzem Platzhaltertext. Lege dabei Typografie, Farben und Abstände fest. Noch keine ausformulierten Inhalte.

Anschauen. Stimmt die Reihenfolge? Trägt die Gestaltung? Das ist die Marketing-Entscheidung — jetzt ist sie noch billig zu ändern.

Dann fragen, was ihr vergessen habt:

> Welche Entscheidungen hast du getroffen, die nicht in `plan.md` standen? Liste sie auf, ohne sie zu rechtfertigen.

Das ist die Liste eurer Lücken. Tragt sie in `plan.md` nach, bevor ihr weitermacht — sonst entscheidet der Agent sie beim nächsten Mal wieder selbst, nur anders.

Dann Abschnitt für Abschnitt:

> Fülle Abschnitt 1 mit dem Inhalt aus `plan.md`. Nur diesen Abschnitt, sonst nichts ändern.

Nach jedem Abschnitt prüfen, dann den nächsten. Das dauert länger als alles auf einmal und ist der Grund, warum am Ende etwas Brauchbares dasteht.

**9. Prüfen.** Vorschau anschauen. Dann im Terminal:

```
python3 check.py
```

Die Prüfung vergleicht die Seite mit `content-quelle.md` und `absolventenstimmen.md` und meldet Zahlen, Namen, Links und Versprechen, die dort nicht stehen. Sie schreibt selbst dazu, was sie nicht prüfen kann — das ist der interessantere Teil.

Danach die vier Fragen, die kein Skript beantwortet:

- Läuft es überhaupt?
- Stimmt der Inhalt, oder hat der Agent etwas dazuerfunden?
- Ergibt das Ergebnis fachlich Sinn?
- Kann der Agent die Lösung begründen?

Was die Prüfung meldet, repariert ihr nicht selbst, sondern gebt es weiter: *„`python3 check.py` meldet Folgendes. Behebe es, ohne Inhalte zu erfinden."*

**10. Nachschärfen.** Einzelne Änderungen, eine nach der anderen. Nicht fünf Dinge in einem Prompt.

## Ergebnis sichern

Am Ende im Terminal:

```
git add .
git commit -m "Workshop-Ergebnis"
git push
```

Oder über die Seitenleiste: drittes Symbol von oben (**Quellcodeverwaltung**), Nachricht eintippen, **Commit**, dann **Sync Changes**.

Das funktioniert nur in eurem eigenen Fork. Ohne Push bleibt alles im Codespace — und der läuft irgendwann ab.

## Seite veröffentlichen

Eure Seite kann unter eurer eigenen Adresse im Netz stehen. In eurem Fork: **Settings** → links **Pages** → unter *Branch* `main` und `/ (root)` wählen → **Save**.

Nach ein bis zwei Minuten liegt sie unter `euer-name.github.io/hs-niederrhein-vibe-coding/`.

Vorher pushen, sonst veröffentlicht ihr den Stand von vor euren Änderungen.

## Was den Agenten eigentlich bremst

Vier Dinge in diesem Repo sollen dafür sorgen, dass der Agent nicht tut, was er nicht soll. Nur zwei davon sind Grenzen. Der Unterschied ist der Punkt.

| | Was es ist | Gilt für |
|---|---|---|
| `.devcontainer/devcontainer.json` | **Grenze.** Was hier nicht steht, existiert in der Umgebung nicht. | alle |
| `AGENTS.md` | **Bitte.** Der Agent liest sie und hält sich meistens daran. | Copilot und Claude Code |
| `.claude/settings.json` | **Grenze.** Wird durchgesetzt, bevor der Agent gefragt wird. | nur Claude Code |
| `check.py` | **Nachweis.** Findet hinterher, was durchgerutscht ist. | alle |

Ihr arbeitet heute mit Copilot. Für euch gilt also Zeile 1, 2 und 4 — die eine echte Regel in Zeile 3 ist nicht eure.

**Und das ist kein Versehen, sondern der Stand der Technik.** Copilot kennt keine Einstellung, die festlegt, welche Dateien ein Agent ändern darf. Für Terminal-Befehle gibt es eine Liste, aber die gehört in die persönlichen Einstellungen und lässt sich nicht mit dem Projekt ausliefern — und „nicht freigegeben" heißt dort „es fragt nach", nicht „es geht nicht".

Praktisch heißt das: Zwischen „der Agent soll das Eingabematerial nicht ändern" und „der Agent kann das Eingabematerial nicht ändern" liegt bei euch heute nur ein Satz in einer Textdatei. Deshalb steht `check.py` am Ende dieses Ablaufs und nicht als Beiwerk daneben.

### Was in `.claude/settings.json` steht

Zum Vergleich, und weil ihr es in der Demo seht:

- **Gesperrt:** Zugangsdaten lesen (`~/.ssh`, `~/.config/gh`, `.env`), Inhalte aus dem Netz holen (`curl`, `wget`, WebFetch), Eingabematerial ändern — `content-quelle.md`, `brief.md`, `plan.md`, `absolventenstimmen.md`, `AGENTS.md`, `check.py`
- **Mit Rückfrage:** `git push`, `rm`, `mv`, `git reset`, `git checkout`
- **Ohne Rückfrage:** `index.html` ändern, `git status`/`diff`/`log`/`add`/`commit`, `python3 check.py`

`plan.md` steht bewusst bei den gesperrten Dateien. Euer Plan ist eure Entscheidung — der Agent liest ihn, er schreibt ihn nicht.

Die Sperre fürs Nachladen trägt den Rest: Wenn der Agent nichts aus dem Netz holen kann, ist **alles auf der Seite, was nicht in `content-quelle.md` steht, erfunden.** Aus einer Vermutung wird eine prüfbare Aussage.

Ein Satz aus der Dokumentation lohnt sich zu merken: *Permission rules are enforced by Claude Code, not by the model.* Eine eingeschleuste Anweisung kann den Agenten dazu bringen, etwas zu versuchen. Die Regel ändern kann sie nicht — sie steht an einer Stelle, die der Agent nie zu sehen bekommt.

## Neue Dateien holen

Im Original-Repo kann sich auch nach dem Workshop noch etwas ändern. Wenn ihr den neuen Stand haben wollt, geht ihr am besten so vor. Die Reihenfolge ist dabei wichtiger, als sie aussieht.

1. **Eigene Arbeit sichern:** `git add .` und `git commit -m "Zwischenstand"`
2. **Fork aktualisieren:** auf der Startseite eures Forks **Sync fork** → **Update branch**. Steht dort *Discard commits*: nicht anklicken, das löscht eure Arbeit.
3. **In den Codespace holen:** `git pull` — Schritt 2 ändert nur GitHub, nicht euren Editor.
4. **Container neu bauen:** `Cmd/Strg + Shift + P` → *Codespaces: Rebuild Container*. Ohne das liegt eine neue `devcontainer.json` zwar auf der Platte, läuft aber nicht.

Bietet GitHub in Schritt 2 nur *Discard commits* an: nicht anklicken, das löscht eure Arbeit. Stattdessen einmalig `git remote add upstream https://github.com/aroscina-cocus/hs-niederrhein-vibe-coding.git`, dann `git fetch upstream` und `git merge upstream/main`.

**Konflikt?** Git nennt die betroffenen Dateien (`CONFLICT … in <datei>`, später wieder sichtbar mit `git status`). Welche Fassung gewinnt, hängt davon ab, wem die Datei gehört:

- `index.html` und `plan.md` — **immer eure Fassung.** Das ist eure Arbeit, die Vorlage hat dort nur den leeren Ausgangszustand. Dafür reicht `git checkout --ours index.html plan.md` und `git add index.html plan.md`; in `plan.md` verzichtet ihr damit auf den neuen Abschnitt *Gestaltung*, den ihr bei Bedarf von Hand ergänzen könnt.
- `AGENTS.md` — eure Fassung, aber eine Zeile angleichen. Öffnet sie, entscheidet an der markierten Stelle, was stehen bleibt, und löscht die Zeilen mit `<<<<<<<`, `=======` und `>>>>>>>` mit weg. Die Zeile, auf die es ankommt, muss am Ende lauten:

```
Inhalte stammen ausschließlich aus `content-quelle.md` und `absolventenstimmen.md`.
```

Fehlt `absolventenstimmen.md` dort, bleiben die Zitate unangetastet — der Agent hält sich an eure Regel. Danach `git add .` und `git commit -m "Konflikt geloest"`.

Verheddert? `git merge --abort` setzt alles auf den Stand vor dem Pull zurück. Es geht nichts verloren.

## Wenn etwas kaputtgeht

Alles ist versioniert. Ihr könnt nichts endgültig zerstören. Wenn eine Änderung das Ergebnis verschlimmert: dem Agenten sagen, dass er sie rückgängig machen soll.

Wenn die Vorschau weiß bleibt: Reiter schließen und über Rechtsklick → *Show Preview* neu öffnen. Beim Weg über den Webserver stattdessen im Terminal Strg+C und den Befehl aus Schritt 3 erneut starten.

Wenn der Agent nicht antwortet: Copilot ist auf eurem Konto noch nicht aktiv. Kurz auf github.com/copilot nachsehen.

## Danach

Euer Fork bleibt euch. Ihr könnt jederzeit einen neuen Codespace darauf starten und weiterarbeiten.

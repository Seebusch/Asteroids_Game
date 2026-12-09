# Asteroids Game

Ein kleines Asteroids-Spiel in Python mit Pygame: Steuere ein Raumschiff, zerstöre Asteroiden, sammle Punkte und überstehe immer schwierigere Wellen.

## Game Preview

<p align="center">
  <img src="assets/showcase/game_screen_2.png" alt="Asteroids (game preview)" width="520">
</p>

## Funktionen in v1.0.0

- Asteroiden in drei Größen: Große und mittlere Asteroiden zerfallen beim Treffer jeweils in zwei kleinere.
- Punkte je zerstörtem Asteroiden: groß **20**, mittel **50**, klein **100**.
- Aufeinanderfolgende Level mit mehr und schnelleren Asteroiden.
- Fenstergröße zur Laufzeit änderbar; auch Vollbild wird unterstützt. Sprites und Bewegungen passen sich der Anzeigegröße an.
- Pause und Neustart nach Game Over.
- Grafiken für Schiff, Asteroiden, Laser und Weltraumhintergrund sowie ein Lasersound.

## Voraussetzungen und Start

- Python 3 mit `pip`
- Eine grafische Desktop-Umgebung mit Audioausgabe für Pygame

```bash
git clone https://github.com/Seebusch/Asteroids_Game.git
cd Asteroids_Game
python -m venv .venv
```

Virtuelle Umgebung aktivieren:

| System | Befehl |
| --- | --- |
| Windows PowerShell | `.venv\Scripts\Activate.ps1` |
| macOS / Linux | `source .venv/bin/activate` |

Anschließend:

```bash
python -m pip install -r requirements.txt
python -m asteroids
```

Unter Windows kann `py` anstelle von `python` nötig sein. Der Startbefehl wird im Repository-Verzeichnis ausgeführt.

## Steuerung

| Taste | Funktion |
| --- | --- |
| `←` / `→` | Raumschiff drehen |
| `↑` | Beschleunigen |
| `Leertaste` | Einen Laserschuss abgeben |
| `B` | Eine gesammelte Bombe zünden |
| `P` | Pausieren / fortsetzen |
| `R` | Nach Game Over neu starten |
| `F11` oder `Alt` + `Enter` | Vollbild umschalten |
| `Esc` | Spiel beenden |

Schiff und Asteroiden erscheinen nach dem Verlassen des Bildschirmrands auf der gegenüberliegenden Seite. Laserschüsse verschwinden am Bildschirmrand oder nach Ablauf ihrer Reichweite. Eine Kollision zwischen Schiff und Asteroid beendet den Durchlauf. Nach einer vollständig geräumten Welle beginnt das nächste Level.

## Projektstruktur

| Pfad | Inhalt |
| --- | --- |
| `asteroids/` | Spielschleife, Eingaben, Level, Punkte und Hilfsfunktionen |
| `models/` | Schiff, Asteroiden, Laser und gemeinsame Objektbasis |
| `assets/sprites/` | Bilddateien |
| `assets/sounds/` | Audiodateien |
| `ROADMAP.md` | Geplante Boni und weitere Verbesserungen |

## Bonus im Entwicklungsstand

Ein zerstörter Asteroid hinterlässt mit 12 % Wahrscheinlichkeit ein türkisfarbenes Multishot-Symbol. Es können bis zu drei Symbole auf dem Spielfeld liegen. Fliege über ein Symbol, um mit der Leertaste acht Spielsekunden lang drei Laser in einem Fächer (Mitte und ±15°) abzufeuern. Das HUD zeigt die Restdauer. Erneutes Einsammeln setzt sie auf acht Sekunden zurück.

Pause und Wellenübergang frieren die Restdauer ein. Beim Levelwechsel bleibt der aktive Effekt erhalten, herumliegende Symbole verschwinden. Bei Spielende und Neustart verfällt der Bonus.

Orangefarbene Bomben erscheinen mit 4 % Wahrscheinlichkeit pro zerstörtem Asteroiden. Das Schiff kann zwei Ladungen mitnehmen. Bei vollem Vorrat bleibt das Symbol liegen. Mit **B** zündest du eine Ladung an der aktuellen Schiffsposition. Der orange Ring zeigt die Reichweite (150 Pixel bei 720 Pixeln kurzer Fensterseite). Jeder berührte Asteroid zählt und zerfällt wie bei einem Lasertreffer. Seine Bruchstücke überstehen dieselbe Explosion. Ladungen bleiben bis zum Spielende über Levelwechsel hinweg erhalten.

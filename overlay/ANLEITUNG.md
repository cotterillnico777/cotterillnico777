# Slotentdecker OBS-Overlay

Schwarz-Weiß wie slotentdecker.com, Auflösung 1920×1080. Logo und Schrift werden online geladen.

## In OBS einbinden (pro Szene einmal)
1. Ordner `overlay` auf deinen Mac kopieren (z. B. nach `Dokumente/OBS-Overlay`).
2. In OBS: Szene wählen → **Quellen +** → **Browser**.
3. Haken bei **„Lokale Datei“** → Datei wählen:
   - Live-Szene: `live.html` (über Spiel- und Kameraquelle legen, ganz oben in der Liste)
   - Startszene: `start.html`
   - Pause-Szene: `pause.html`
4. Breite **1920**, Höhe **1080** → OK.
5. Kamera-Quelle in den Rahmen unten rechts ziehen (480×300).

## Bilanz und Countdown ändern
Rechtsklick auf die Browserquelle → **Interagieren** →
- auf die **Stream-Bilanz** klicken → Startbudget und aktuellen Stand eingeben,
- in der Startszene auf den **Countdown** klicken → Minuten eingeben.
Die Werte bleiben gespeichert, bis du sie wieder änderst.

## Texte anpassen
- Laufband-Nachrichten: oben in `overlay.js` (`NACHRICHTEN`).
- Farben: oben in `overlay.css` (`:root`).
Nach Änderungen: Rechtsklick auf die Quelle → **Aktualisieren**.

#!/usr/bin/env python3
"""Rendert die SlotEntdecker-Reels als Hochformat-Videos (1080×1920, 30 fps, ohne Ton).

Musik bitte erst in Instagram/TikTok/YouTube aus der jeweiligen Audio-Bibliothek hinzufügen –
so bleibt alles lizenzfrei.

Aufruf:  python3 make_reels.py            # alle Reels
         python3 make_reels.py rtp mythen # nur bestimmte
"""
import math
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HIER = Path(__file__).parent
AUSGABE = HIER / "videos"
B, H, FPS = 1080, 1920, 30
RAND = 96                     # seitlicher Abstand – hält Text aus der Reels-Bedienoberfläche
TEXT_BREITE = B - 2 * RAND

# Farben wie auf der Linkseite
HINTERGRUND = (11, 10, 18)
LILA = (109, 40, 217)
ORANGE = (180, 83, 9)
GOLD = (251, 191, 36)
WEISS = (245, 243, 255)
GRAU = (168, 163, 194)
KARTE = (255, 255, 255, 18)
ROT = (239, 68, 68)

HANDLE = "@slotentdecker"
FUSSZEILE = "18+ · Glücksspiel kann süchtig machen · check-dein-spiel.de"


def schrift(gewicht, groesse):
    return ImageFont.truetype(str(HIER / "fonts" / f"Outfit-{gewicht}.ttf"), groesse)


def umbrechen(text, font, breite):
    # Zahl und Einheit nie trennen: „96 €“, „4 %“
    text = text.replace(" €", "\u00a0€").replace(" %", "\u00a0%")
    zeilen = []
    for absatz in text.split("\n"):
        aktuell = ""
        for wort in filter(None, absatz.split(" ")):
            probe = f"{aktuell} {wort}".strip()
            if font.getlength(probe) <= breite or not aktuell:
                aktuell = probe
            else:
                zeilen.append(aktuell)
                aktuell = wort
        zeilen.append(aktuell)
    return zeilen


def textblock(text, font, farbe, breite=TEXT_BREITE, zeilenabstand=1.15, zentriert=True):
    zeilen = umbrechen(text, font, breite)
    hoehe_zeile = int(font.size * zeilenabstand)
    img = Image.new("RGBA", (breite, hoehe_zeile * len(zeilen) + int(font.size * 0.3)), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for i, z in enumerate(zeilen):
        x = (breite - font.getlength(z)) / 2 if zentriert else 0
        d.text((x, i * hoehe_zeile), z, font=font, fill=farbe)
    return img


# ---------- Bausteine ----------

def kicker(text):
    return textblock(text.upper(), schrift(600, 40), GOLD)


def titel(text, groesse=96, farbe=WEISS):
    return textblock(text, schrift(800, groesse), farbe, zeilenabstand=1.08)


def text(t, groesse=50, farbe=GRAU):
    return textblock(t, schrift(400, groesse), farbe, zeilenabstand=1.3)


def riesig(t, farbe=GOLD, groesse=300):
    return textblock(t, schrift(800, groesse), farbe, zeilenabstand=1.0)


def karte(nummer, ueberschrift, beschreibung="", akzent=GOLD, symbol=None):
    """Abgerundete Karte mit Nummernkreis links."""
    innen = TEXT_BREITE - 200
    k = textblock(ueberschrift, schrift(600, 52), WEISS, breite=innen, zentriert=False)
    b = textblock(beschreibung, schrift(400, 40), GRAU, breite=innen, zentriert=False) if beschreibung else None
    hoehe = max(150, 48 + k.height + (b.height + 6 if b else 0) + 36)
    img = Image.new("RGBA", (TEXT_BREITE, hoehe), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((0, 0, TEXT_BREITE - 1, hoehe - 1), radius=36, fill=KARTE, outline=(255, 255, 255, 40), width=2)
    cx, cy, r = 84, hoehe // 2, 46
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=akzent)
    zeichen = symbol or str(nummer)
    f = schrift(800, 52)
    d.text((cx - f.getlength(zeichen) / 2, cy - 34), zeichen, font=f, fill=HINTERGRUND)
    y = (hoehe - k.height - (b.height + 6 if b else 0)) // 2 + 6
    img.alpha_composite(k, (170, y))
    if b:
        img.alpha_composite(b, (170, y + k.height + 6))
    return img


def balken(beschriftung, wert, farbe):
    """Horizontaler Balken (0–1) mit Beschriftung."""
    img = Image.new("RGBA", (TEXT_BREITE, 130), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.text((0, 0), beschriftung, font=schrift(600, 44), fill=WEISS)
    d.rounded_rectangle((0, 70, TEXT_BREITE, 118), radius=24, fill=(255, 255, 255, 25))
    d.rounded_rectangle((0, 70, max(48, int(TEXT_BREITE * wert)), 118), radius=24, fill=farbe)
    return img


def stempel(t, farbe=ROT):
    """Schräger „FALSCH“/„MYTHOS“-Stempel."""
    f = schrift(800, 88)
    w = int(f.getlength(t)) + 80
    img = Image.new("RGBA", (w, 150), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((4, 4, w - 4, 146), radius=20, outline=farbe, width=10)
    d.text((40, 18), t, font=f, fill=farbe)
    return img.rotate(-8, expand=True, resample=Image.BICUBIC)


def abstand(h=40):
    return Image.new("RGBA", (1, h), (0, 0, 0, 0))


# ---------- Reels ----------
# Jede Szene: (Dauer in s, [(Element, Einblendzeitpunkt in s), ...])

def reel_rtp():
    return [
        (3.2, [(kicker("Slot-Wissen"), 0), (titel("96 % RTP heißt NICHT, dass du 96 € zurückbekommst."), 0.25)]),
        (4.0, [(kicker("RTP = Return to Player"), 0), (riesig("96 %"), 0.2),
               (text("ist ein Durchschnitt über Millionen von Spins – gerechnet auf alle Spieler zusammen."), 0.7)]),
        (4.6, [(kicker("Was das für dich bedeutet"), 0),
               (karte(1, "Kurzfristig ist alles möglich", "Auch 100 € weg in 10 Minuten."), 0.3),
               (karte(2, "Die Bank hat immer den Vorteil", "Bei 96 % RTP: im Schnitt 4 % pro Einsatz."), 1.0),
               (karte(3, "Kein Slot ist „fällig“", "Jeder Spin ist zufällig und unabhängig."), 1.7)]),
        (3.6, [(titel("Spiel zur Unterhaltung – nie, um Geld zu verdienen.", 82), 0),
               (abstand(30), 0), (text("Mehr Slot-Wissen jede Woche", 46, GOLD), 0.6)]),
    ]


def reel_volatilitaet():
    return [
        (3.0, [(kicker("In 15 Sekunden erklärt"), 0), (titel("Was bedeutet Volatilität bei Slots?"), 0.25)]),
        (4.4, [(kicker("Niedrige Volatilität"), 0), (balken("Gewinnhäufigkeit", 0.85, (52, 211, 153)), 0.2),
               (balken("Gewinnhöhe", 0.25, (52, 211, 153)), 0.45),
               (text("Oft kleine Gewinne – das Guthaben schwankt wenig."), 0.9)]),
        (4.4, [(kicker("Hohe Volatilität"), 0), (balken("Gewinnhäufigkeit", 0.2, ROT), 0.2),
               (balken("Gewinnhöhe", 0.9, ROT), 0.45),
               (text("Lange Durststrecken – selten, dafür größere Treffer."), 0.9)]),
        (3.8, [(titel("Wichtig:", 90, GOLD), 0),
               (titel("Keine Volatilität macht dich langfristig zum Gewinner.", 72), 0.3),
               (abstand(30), 0), (text("Sie bestimmt nur, WIE du verlierst oder gewinnst.", 46), 0.9)]),
    ]


def reel_mythen():
    def mythos(nr, behauptung, wahrheit):
        return (4.6, [(kicker(f"Mythos {nr}/3"), 0), (titel(f"„{behauptung}“", 80), 0.2),
                      (stempel("FALSCH"), 0.9), (abstand(20), 0), (text(wahrheit, 46, WEISS), 1.4)])
    return [
        (3.0, [(kicker("Slot-Mythen"), 0), (titel("3 Mythen, die fast jeder Spieler glaubt"), 0.25)]),
        mythos(1, "Der Slot ist gerade heiß!", "Ein Zufallsgenerator entscheidet. Jeder Spin ist neu – ohne Gedächtnis."),
        mythos(2, "Nach so vielen Verlusten muss jetzt ein Gewinn kommen.",
               "Das ist der Spielerfehlschluss. Der Slot „schuldet“ dir nichts."),
        mythos(3, "Nachts zahlen Slots besser aus.", "Die Auszahlungsquote ist fest eingestellt – egal zu welcher Uhrzeit."),
        (3.2, [(titel("Welchen Mythos kanntest du?", 84), 0), (abstand(30), 0),
               (text("Schreib's in die Kommentare 👇".replace(" 👇", ""), 48, GOLD), 0.5)]),
    ]


def reel_regeln():
    return [
        (3.0, [(kicker("Spielerschutz"), 0), (titel("Meine 4 festen Regeln, bevor ich spiele"), 0.25)]),
        (6.4, [(karte(1, "Budget vorher festlegen", "Was weg ist, ist weg – kein Nachladen."), 0.1),
               (karte(2, "Zeitlimit setzen", "Wecker stellen und aufhören, wenn er klingelt."), 0.8),
               (karte(3, "Verluste niemals jagen", "Wer zurückholen will, verliert meist mehr."), 1.5),
               (karte(4, "Gewinne sind Bonus", "Kein Einkommen, keine Geldanlage."), 2.2)]),
        (4.2, [(titel("Wenn Spielen keinen Spaß mehr macht:", 72), 0),
               (abstand(20), 0), (titel("0800 1 37 27 00", 88, GOLD), 0.4),
               (text("BZgA-Hotline · kostenlos & anonym\ncheck-dein-spiel.de", 44), 0.8)]),
    ]


def reel_score():
    return [
        (3.0, [(kicker("Neu: Entdecker-Score"), 0), (titel("So bewerte ich jeden neuen Slot"), 0.25)]),
        (5.6, [(balken("Spielspaß", 0.9, GOLD), 0.1), (balken("Features", 0.75, GOLD), 0.5),
               (balken("Optik & Sound", 0.8, GOLD), 0.9), (balken("Volatilität (Info)", 0.6, LILA), 1.3),
               (balken("Community-Vote", 0.7, (88, 101, 242)), 1.7)]),
        (3.8, [(kicker("Ergebnis"), 0), (riesig("8,1", GOLD, 320), 0.2), (text("von 10 – Beispiel", 44), 0.6)]),
        (3.6, [(titel("Welchen Slot soll ich als Nächstes testen?", 80), 0), (abstand(30), 0),
               (text("Live: Mo · Mi · Fr ab 21 Uhr", 48, GOLD), 0.6)]),
    ]


def reel_deutschland():
    return [
        (3.2, [(kicker("Gut zu wissen"), 0), (titel("Warum Slots in Deutschland anders laufen"), 0.25)]),
        (6.0, [(karte(1, "Max. 1 € pro Spin", "Gesetzliches Einsatzlimit.", symbol="€"), 0.1),
               (karte(2, "Mind. 5 Sekunden pro Spin", "Kein Turbo-Modus."), 0.7),
               (karte(3, "Kein Autoplay", "Jeder Spin wird einzeln gestartet."), 1.3),
               (karte(4, "Kein Bonus-Kauf", "Freispiele musst du erspielen."), 1.9)]),
        (4.0, [(titel("Das ist Spielerschutz – und gut so.", 84), 0), (abstand(30), 0),
               (text("Ich spiele nur bei Anbietern mit deutscher Lizenz (GGL-Whitelist).", 46, WEISS), 0.5)]),
        (3.4, [(titel("Wusstest du das?", 90, GOLD), 0), (abstand(20), 0),
               (text("Folge für mehr Slot-Wissen", 48), 0.4)]),
    ]


def reel_discord():
    return [
        (3.0, [(kicker("Community"), 0), (titel("Du schaust gern Slot-Streams? Dann komm in den Discord!", 84), 0.25)]),
        (5.6, [(karte(1, "Bonus-Hunt-Tippspiel", "Tipp aufs Endergebnis – ohne Einsatz."), 0.1),
               (karte(2, "Live-Ping", "Nie wieder einen Stream verpassen."), 0.8),
               (karte(3, "Clips & Big Wins", "Die besten Momente der Community."), 1.5),
               (karte(4, "Giveaways", "Kostenlos mitmachen."), 2.2)]),
        (3.6, [(titel("Link in der Bio", 100, GOLD), 0), (abstand(20), 0),
               (text("Nur ab 18 · Wir sehen uns!", 48), 0.4)]),
    ]


REELS = {
    "rtp": reel_rtp, "volatilitaet": reel_volatilitaet, "mythen": reel_mythen, "regeln": reel_regeln,
    "entdecker-score": reel_score, "deutschland": reel_deutschland, "discord": reel_discord,
}


# ---------- Rendering ----------

def hintergrund():
    """Großes Hintergrundbild mit Leucht-Flecken; wird langsam verschoben für Bewegung."""
    w, h = B + 240, H + 240
    img = Image.new("RGB", (w, h), HINTERGRUND)
    glow = Image.new("RGB", (w, h), (0, 0, 0))
    d = ImageDraw.Draw(glow)
    d.ellipse((-250, -250, 750, 650), fill=LILA)
    d.ellipse((w - 650, h // 2 - 300, w + 250, h // 2 + 450), fill=ORANGE)
    d.ellipse((-200, h - 600, 600, h + 200), fill=(70, 20, 140))
    glow = glow.filter(ImageFilter.GaussianBlur(220))
    return Image.blend(img, glow, 0.55)


def rahmen(fortschritt):
    """Feste Ebene: Fortschrittsbalken oben, Handle und Hinweis unten."""
    img = Image.new("RGBA", (B, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((RAND, 120, B - RAND, 128), radius=4, fill=(255, 255, 255, 40))
    d.rounded_rectangle((RAND, 120, RAND + max(8, int((B - 2 * RAND) * fortschritt)), 128), radius=4, fill=GOLD)
    f = schrift(800, 44)
    d.text(((B - f.getlength(HANDLE)) / 2, 170), HANDLE, font=f, fill=WEISS)
    f2 = schrift(400, 30)
    d.text(((B - f2.getlength(FUSSZEILE)) / 2, H - 300), FUSSZEILE, font=f2, fill=(168, 163, 194, 200))
    return img


def ease(t):
    t = min(max(t, 0.0), 1.0)
    return 1 - (1 - t) ** 3


def szene_layout(elemente):
    hoehen = [e.height for e, _ in elemente]
    luecke = 34
    gesamt = sum(hoehen) + luecke * (len(elemente) - 1)
    y = 250 + (H - 250 - 360 - gesamt) // 2   # vertikal zentriert im sicheren Bereich
    positionen = []
    for (e, _), hh in zip(elemente, hoehen):
        positionen.append(((B - e.width) // 2, y))
        y += hh + luecke
    return positionen


def render(name, szenen):
    AUSGABE.mkdir(exist_ok=True)
    ziel = AUSGABE / f"{name}.mp4"
    dauer = sum(s[0] for s in szenen)
    frames = int(dauer * FPS)
    bg = hintergrund()
    ffmpeg = subprocess.Popen([
        "ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
        "-s", f"{B}x{H}", "-r", str(FPS), "-i", "-",
        "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
        "-movflags", "+faststart", str(ziel),
    ], stdin=subprocess.PIPE)

    layouts = [szene_layout(el) for _, el in szenen]
    start = 0.0
    szenen_start = []
    for d, _ in szenen:
        szenen_start.append(start)
        start += d

    for f in range(frames):
        t = f / FPS
        i = max(k for k, s in enumerate(szenen_start) if s <= t)
        lokal = t - szenen_start[i]
        sdauer, elemente = szenen[i]
        # Hintergrund langsam kreisen lassen
        ox = 120 + int(100 * math.sin(t * 0.35))
        oy = 120 + int(100 * math.cos(t * 0.27))
        frame = bg.crop((ox, oy, ox + B, oy + H)).convert("RGBA")
        ausblenden = 1 - ease((lokal - (sdauer - 0.3)) / 0.3) if lokal > sdauer - 0.3 and i < len(szenen) - 1 else 1
        for (elem, verz), (x, y) in zip(elemente, layouts[i]):
            p = ease((lokal - verz) / 0.45)
            if p <= 0:
                continue
            a = p * ausblenden
            ebene = elem if a >= 1 else elem.copy()
            if a < 1:
                ebene.putalpha(ebene.getchannel("A").point(lambda v, a=a: int(v * a)))
            frame.alpha_composite(ebene, (x, int(y + (1 - p) * 60)))
        frame.alpha_composite(rahmen(t / dauer))
        ffmpeg.stdin.write(frame.convert("RGB").tobytes())
    ffmpeg.stdin.close()
    ffmpeg.wait()
    print(f"  ✓ {ziel.name}  ({dauer:.1f} s)")


def main():
    auswahl = sys.argv[1:] or list(REELS)
    for name in auswahl:
        render(name, REELS[name]())


if __name__ == "__main__":
    main()

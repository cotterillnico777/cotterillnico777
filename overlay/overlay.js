// Slotentdecker Overlay: Laufband, Bilanz (per OBS „Interagieren“ bearbeitbar) und Countdown.
(() => {
  const NACHRICHTEN = [
    ["DISCORD", "Community, Tippspiel & Live-Ping", "!discord"],
    ["YOUTUBE", "Highlights & Videos", "@slotentdeckerde"],
    ["STREAMPLAN", "Live: Mo · Mi · Fr ab 21 Uhr", ""],
    ["SPIELERSCHUTZ", "Glücksspiel kann süchtig machen – Hilfe:", "check-dein-spiel.de · 0800 1 37 27 00"],
    ["INSTAGRAM", "Reels & Behind the Scenes", "@slotentdecker"],
  ];
  const WECHSEL_MS = 9000;

  // ----- Laufband -----
  const label = document.querySelector(".band .label"), text = document.querySelector(".band .text");
  if (label && text) {
    let i = 0;
    const zeigen = () => {
      const [l, t, z] = NACHRICHTEN[i++ % NACHRICHTEN.length];
      text.classList.add("weg");
      setTimeout(() => {
        label.textContent = l;
        text.innerHTML = "";
        text.append(t + " ");
        if (z) { const em = document.createElement("em"); em.textContent = z; text.append(em); }
        text.classList.remove("weg");
      }, 500);
    };
    zeigen();
    setInterval(zeigen, WECHSEL_MS);
  }

  // ----- Bilanz: Klick in OBS „Interagieren“ öffnet die Eingabe -----
  const bilanz = document.querySelector(".bilanz");
  const speicher = {
    lesen(k, std) { try { const v = localStorage.getItem("se-" + k); return v === null ? std : Number(v); } catch { return std; } },
    schreiben(k, v) { try { localStorage.setItem("se-" + k, String(v)); } catch {} },
  };
  const euro = n => n.toLocaleString("de-DE", { minimumFractionDigits: 2, maximumFractionDigits: 2 }) + " €";
  if (bilanz) {
    const anzeigen = () => {
      const start = speicher.lesen("start", 100), stand = speicher.lesen("stand", 100), diff = stand - start;
      bilanz.querySelector("[data-start]").textContent = euro(start);
      bilanz.querySelector("[data-stand]").textContent = euro(stand);
      const e = bilanz.querySelector("[data-bilanz]");
      e.textContent = (diff > 0 ? "+" : diff < 0 ? "−" : "±") + euro(Math.abs(diff));
      e.classList.toggle("negativ", diff < 0);
    };
    const zahl = (frage, alt) => {
      const v = prompt(frage, String(alt).replace(".", ","));
      if (v === null) return alt;
      const n = Number(v.replace(/\./g, "").replace(",", "."));
      return Number.isFinite(n) ? n : alt;
    };
    bilanz.addEventListener("click", () => {
      speicher.schreiben("start", zahl("Startbudget in €", speicher.lesen("start", 100)));
      speicher.schreiben("stand", zahl("Aktueller Stand in €", speicher.lesen("stand", 100)));
      anzeigen();
    });
    anzeigen();
  }

  // ----- Countdown (Startszene): Klick setzt die Minuten neu -----
  const countdown = document.querySelector(".countdown");
  if (countdown) {
    let ende = Date.now() + speicher.lesen("minuten", 5) * 60000;
    const tick = () => {
      const rest = Math.max(0, Math.round((ende - Date.now()) / 1000));
      countdown.textContent = rest ? `${String(Math.floor(rest / 60)).padStart(2, "0")}:${String(rest % 60).padStart(2, "0")}` : "Gleich live!";
    };
    countdown.addEventListener("click", () => {
      const m = Number(prompt("Countdown in Minuten", String(speicher.lesen("minuten", 5))));
      if (Number.isFinite(m) && m > 0) { speicher.schreiben("minuten", m); ende = Date.now() + m * 60000; tick(); }
    });
    tick();
    setInterval(tick, 1000);
  }
})();

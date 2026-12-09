# Krypto-Schatten-Depot

**Separates Beobachtungs-Experiment, nicht Teil des YouTube-Projekts.** Ziel:
über längere Zeit beobachten, ob der Ausbruch nach Kosten bei Krypto wirkt.

Eigenes Depot mit **1.000 $ Spielgeld**, getrennt von der Aktien-Challenge.
Kein Broker, keine echten Orders, **keine Anlageberatung**. Kurse von Yahoo
Finance (kostenlos, leicht verzögert), 5-Minuten-Kerzen.

## Regeln (gespiegelt von den Aktien)

| Regel | Wert |
| --- | --- |
| Coins | BTC, ETH, SOL, BNB, LINK, AVAX, LTC, BCH (alle über 5 $) |
| Eröffnungsspanne | 9:30 bis 9:45 Uhr New York (15:30 bis 15:45 Uhr bei uns) |
| Einstieg Long | erste fertige 5-Minuten-Kerze, die über dem Hoch der Spanne schließt, Kurs hält noch |
| Einstieg Short | erste fertige 5-Minuten-Kerze, die unter dem Tief der Spanne schließt, Kurs hält noch |
| Stop | Mitte der Spanne, mindestens 0,2 % vom Einstieg entfernt |
| Ziel | 1× oder 2× Risiko |
| Trade nur wenn | Time Machine: Erwartungswert **nach Kosten** positiv (Simulation, bevorzugt auch Rückblick) |
| Max. Verlust pro Trade | 10 $ inklusive Kosten |
| Max. Position | 900 $, 10 % Bargeld-Reserve |
| Menge | Bruchteile erlaubt (z. B. 0,0058 BTC) |
| Pro Tag | max. 3 Trades, max. 30 $ Verlust |
| Einstiege | 9:45 bis 15:30 Uhr New York |
| Glattstellen | spätestens 15:55 Uhr New York |
| Richtung | Long und Short (ab 07.11.2026), eine Position gleichzeitig |
| Handelstage | täglich, auch am Wochenende |

## Kosten (ab dem ersten Tag eingerechnet)

Umgesetzt würde über **Bitget USDT-M Perpetual-Futures mit 1x Hebel** (Long und
Short möglich). Vorsichtig gerechnet, alle Orders als Taker:

| Posten | je Seite |
| --- | --- |
| Taker-Gebühr | 0,06 % |
| Halber Spread + Slippage | 0,02 % (BTC, ETH), 0,05 % (übrige) |
| Funding (pauschal, einmal) | 0,01 % |

Hin und zurück also etwa **0,17 % (BTC, ETH) bis 0,23 %**, rund dreimal so viel
wie bei den Aktien. Der Scan zieht die Kosten in R vom Erwartungswert ab, die
Menge ist so bemessen, dass der Verlust am Stop inklusive Kosten höchstens
10 $ beträgt, und jede Buchung zeigt brutto, Kosten und netto.

Rückblick 3. bis 6.11.: Ohne Kosten hätte es mehrere Trades gegeben (z. B. BTC,
ETH, SOL, BNB short am 5.11.), **nach Kosten kein einziger**. Die Vorteile
waren kleiner als die Gebühren.

Werkzeug: `python3 tools/crypto.py scan`, Buchungen in
`experimente/krypto-portfolio.json`.

## Logbuch

| Tag | Datum | Trades | Ergebnis netto | Kontostand netto |
| --- | --- | --- | --- | --- |
| 0 | Start | – | – | 1.000,00 $ |
| 1 | Sa, 07.11.2026 | 0 (8 Shorts ab 10:00 NY, alle nach Kosten negativ; bestes: AVAX 2R netto −0,145 R. Ruhiger Wochenendmarkt, Kosten 0,2 bis 1,1 R) | 0,00 $ | 1.000,00 $ |
| 2 | So, 08.11.2026 | 0 (Long-Ausbrüche um 9:50 NY bei BTC, ETH, SOL, AVAX, BCH: Stops zu eng oder netto −0,39 bis −0,68 R; bis 11:45 alle zurückgefallen. Bestes Signal: BCH Short 2R netto −0,362 R) | 0,00 $ | 1.000,00 $ |
| 3 | Mo, 09.11.2026 | 0 (8 Long-Ausbrüche um 9:50 NY, 4 zurückgefallen, Rest Kosten 0,44 bis 0,75 R; bis 11:45 bestes Signal BTC Long 2R netto −0,469 R) | 0,00 $ | 1.000,00 $ |
| 4 | Di, 10.11.2026 | 1 (Longs um 10:05 NY alle nach Kosten negativ und danach zurückgefallen; ab 10:30 brachen alle 8 Coins nach unten aus, nur AVAX Short 2R netto knapp positiv; AVAX glattgestellt) | −7,04 $ | 992,96 $ |
| 5 | Mi, 11.11.2026 | 0 (Long-Ausbrüche ab 10:05 NY bei allen 8 Coins, Shorts von SOL, BNB, LTC, BCH zurückgefallen; Kosten 0,16 bis 0,57 R. Bis 11:45 bestes Signal LINK Long 2R netto −0,061 / Rückblick +0,015 R, Simulation negativ) | 0,00 $ | 992,96 $ |
| 6 | Do, 12.11.2026 | 0 (um 9:53 NY kein Ausbruch; Shorts ab 9:55 und Longs ab 11:00 NY fielen fast alle zurück. Bestes Signal: BCH Short 2R netto −0,221 / Rückblick +0,006 R; Kosten 0,23 bis 0,34 R) | 0,00 $ | 992,96 $ |
| 7 | Fr, 13.11.2026 | 0 (ab 9:50 NY brachen alle 8 Coins nach unten aus und hielten; Simulation nach Kosten überall knapp negativ. Bestes Signal: AVAX Short 2R netto −0,007 / Rückblick +0,149 R um 10:58; später lief der Kurs schon weit, Stop zu weit weg) | 0,00 $ | 992,96 $ |
| 8 | Sa, 14.11.2026 | 0 (um 9:53 NY nur AVAX Short, danach alle 8 Coins nach unten; Kosten anfangs 0,27 bis 0,33 R, bis 11:45 Simulation überall negativ. Bestes Signal: AVAX Short 2R netto −0,025 / Rückblick +0,130 R. Der Markt fiel danach weiter, BCH und BNB rund 2 % – verpasster Gewinn durch die Regel) | 0,00 $ | 992,96 $ |
| 9 | So, 15.11.2026 | 0 (ruhiger Sonntag: bis 10:46 NY nur ein LTC-Short, sofort zurückgefallen; um 11:25–11:30 kurze Ausbrüche bei BTC, ETH, BNB, LTC, BCH in beide Richtungen, alle wieder in der Spanne. Kein Signal mit Kostenrechnung übrig) | 0,00 $ | 992,96 $ |
| 10 | Mo, 16.11.2026 | 0 (um 9:53 NY kein Ausbruch; ab 10:05 brachen alle 8 Coins nach unten aus, nach Kosten überall negativ. Bestes Signal: AVAX Short 2R netto −0,017 / Rückblick +0,287 R um 10:46; bis 11:45 fielen 5 Coins zurück in die Spanne) | 0,00 $ | 992,96 $ |
| 11 | Di, 17.11.2026 | 1 (ETH Short 2R um 9:55 NY, netto knapp positiv +0,014 / +0,100 R; Ziel um 10:40 NY erreicht) | +10,93 $ | 1.003,89 $ |
| 12 | Mi, 18.11.2026 | 0 (um 9:53 NY kein Ausbruch; ab 10:40 brachen alle 8 Coins nach unten aus und fielen weiter, nach Kosten aber überall negativ. Bestes Signal: AVAX Short 2R netto −0,015 / Rückblick +0,260 R um 10:46) | 0,00 $ | 1.003,89 $ |
| 13 | Do, 19.11.2026 | 1 (ab 9:55 NY brachen alle 8 Coins nach unten aus; AVAX Short 2R um 10:45 netto knapp positiv +0,060 / +0,351 R; weder Stop noch Ziel, glattgestellt um 15:55) | −2,06 $ | 1.001,83 $ |
| 14 | Fr, 20.11.2026 | 1 (AVAX Short 2R um 9:53 NY, netto knapp positiv +0,057 / +0,268 R; Ziel in der Kerze 10:15 NY erreicht) | +14,57 $ | 1.016,40 $ |
| 15 | Sa, 21.11.2026 | 0 (um 9:53 NY nur SOL und LTC Long, Kosten 0,68 bis 0,93 R; ab 10:20 Shorts bei BTC, LINK, LTC, nach Kosten überall negativ. Bestes Signal: LTC Short 2R netto −0,187 / Rückblick −0,272 R um 11:46) | 0,00 $ | 1.016,40 $ |
| 16 | So, 22.11.2026 | 0 (um 9:53 NY kein Ausbruch; ab 10:30 Long-Ausbrüche, bis 11:45 bei 7 Coins, nach Kosten überall negativ. Bestes Signal: LINK Long 2R netto −0,151 / Rückblick −0,105 R um 11:45) | 0,00 $ | 1.016,40 $ |
| 17 | Mo, 23.11.2026 | 1 (5 Coins brachen um 9:50 NY nach unten aus, alle netto positiv; AVAX Short 2R am besten, +0,160 / +0,344 R. Weder Stop noch Ziel, um 15:55 glattgestellt. Überwachung fiel durch einen Neustart aus; Ausstieg nachträglich aus den 5-Minuten-Kerzen ermittelt) | +11,61 $ | 1.028,01 $ |
| 18 | Di, 24.11.2026 | 1 (um 9:53 NY kein Ausbruch; ab 10:10 brachen alle 8 Coins nach unten aus, AVAX Short 2R am besten, +0,079 / +0,264 R; Stop in der Kerze 12:30 NY) | −9,73 $ | 1.018,28 $ |
| 19 | Mi, 25.11.2026 | 0 (um 9:53 NY kein Ausbruch; ab 10:00 Long-Ausbrüche bei allen 8 Coins, nach Kosten überall negativ. Bestes Signal: LINK Long 1R netto −0,155 / Rückblick −0,277 R um 11:46) | 0,00 $ | 1.018,28 $ |
| 20 | Do, 26.11.2026 | 0 (ab 9:50 NY brachen alle 8 Coins nach unten aus, nach Kosten überall negativ; Kurse liefen kaum weiter. Bestes Signal: ETH Short 2R netto −0,022 / Rückblick +0,299 R um 10:46) | 0,00 $ | 1.018,28 $ |
| 21 | Fr, 27.11.2026 | 1 (NYSE-Halbtag: Time Machine nur bis 12:55 simuliert, Werkzeug angepasst; alle 7 gelisteten Coins Short JA, bestes Signal AVAX Short 2R netto +0,118 / Rückblick +0,292 R; seitwärts knapp unter dem Stop, um 15:55 glattgestellt) | −6,86 $ | 1.011,42 $ |
| 22 | Sa, 28.11.2026 | 0 (enge Spannen, Ausbrüche fielen zurück oder waren nach Kosten negativ; Kosten 0,37–0,79 R. Bestes Signal: AVAX Short 2R netto −0,389 / Rückblick +0,165 R um 11:46) | 0,00 $ | 1.011,42 $ |
| 23 | So, 29.11.2026 | 0 (bis 9:53 kein Ausbruch; später LINK Short und BCH Long, nach Kosten negativ. Bestes Signal: BCH Long 2R netto −0,239 / Rückblick −0,403 R um 11:45) | 0,00 $ | 1.011,42 $ |
| 24 | Mo, 30.11.2026 | 1 (ETH Short 2R netto +0,033 / Rückblick +0,180 R um 10:00; erst Richtung Ziel bis 1.619,82 $, dann Stop um 12:20 gerissen) | −7,43 $ | 1.003,99 $ |
| 25 | Di, 01.12.2026 | 0 (alle 8 Coins um 9:50 Long ausgebrochen, BTC/ETH/SOL/LINK später zurückgefallen; nach Kosten überall negativ. Bestes Signal: BCH Long 2R netto −0,129 / Rückblick −0,236 R um 11:45) | 0,00 $ | 1.003,99 $ |
| 26 | Mi, 02.12.2026 | 0 (Ausbrüche in beide Richtungen, viele fielen zurück; enge Spannen, Kosten 0,26–0,91 R. Bestes Signal: AVAX Short 2R netto −0,135 / Rückblick +0,283 R um 10:46) | 0,00 $ | 1.003,99 $ |
| 27 | Do, 03.12.2026 | 1 (ETH Short 2R netto +0,120 / Rückblick +0,070 R um 9:53, gleich in der ersten Kerze ausgestoppt; danach drehte der Markt nach oben, Long-Signale nach Kosten negativ, bestes ETH Long 1R −0,087 R um 11:46) | −9,05 $ | 994,94 $ |
| 28 | Fr, 04.12.2026 | 1 (Nachscan 10:45 AVAX Short 2R netto +0,002 / Rückblick +0,436 R; Spanne 5,844–6,028 $, weder Stop noch Ziel, um 15:55 glattgestellt) | +6,45 $ | 1.001,39 $ |
| 29 | Sa, 05.12.2026 | 2 (AVAX Short 2R netto +0,077 / Rückblick +0,344 R um 9:52, Ziel um 11:15; danach BTC Short 2R +0,057 / +0,066 R um 11:15, Stop um 12:00; Nachscan 12:00 ohne JA) | +5,94 $ | 1.007,33 $ |
| 30 | So, 06.12.2026 | 0 (9:52 kein Ausbruch; ab 10:15 nur Long-Ausbrüche, alle nach Kosten negativ; bestes Signal um 11:45 BCH Long 2R netto −0,072 / Rückblick −0,154 R) | 0,00 $ | 1.007,33 $ |
| 31 | Mo, 07.12.2026 | 0 (9:53 kein Ausbruch; um 10:05 Long-Ausbruch aller Coins, nach Kosten alle negativ; bestes Signal um 10:45 BCH Long 2R netto −0,057 / Rückblick −0,024 R, um 11:45 BCH Long 2R −0,120 R) | 0,00 $ | 1.007,33 $ |
| 32 | Di, 08.12.2026 | 1 (ETH Short 2R netto +0,072 / Rückblick +0,206 R um 9:52; erst bis 1.405,80 $ Richtung Ziel, dann Stop um 13:10; Nachscan 13:10 ohne JA) | −10,01 $ | 997,32 $ |
| 33 | Mi, 09.12.2026 | 0 (um 9:50 Long-Ausbruch aller Coins, nach Kosten alle negativ; bestes Signal um 10:45 ETH Long 2R netto −0,115 / Rückblick −0,060 R; um 11:45 BTC Long 2R −0,192 R, BCH Short −0,302 R) | 0,00 $ | 997,32 $ |

## Trades

| Datum | Coin | Seite | Einstieg (NY) | Menge | Kurs | Stop | Ziel | EV netto Sim / Rückblick | Ausstieg (NY) | Kurs | Brutto | Kosten | Netto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 10.11.2026 | AVAX | Short | 10:46 | 42,971422 | 8,14 $ | 8,35 $ | 7,71 $ | +0,002 / +0,121 | 15:55 (Glattstellen) | 8,285 $ | −6,23 $ | 0,81 $ | −7,04 $ |
| 17.11.2026 | ETH | Short | 9:55 | 0,493821 | 1.809,69 $ | 1.822,28 $ | 1.784,51 $ | +0,014 / +0,100 | 10:45 (Ziel, Kerze 10:40) | 1.784,51 $ | +12,43 $ | 1,51 $ | +10,93 $ |
| 19.11.2026 | AVAX | Short | 10:45 | 43,872272 | 6,93 $ | 7,14 $ | 6,50 $ | +0,060 / +0,351 | 15:55 (Glattstellen) | 6,961 $ | −1,36 $ | 0,70 $ | −2,06 $ |
| 20.11.2026 | AVAX | Short | 9:53 | 116,924875 | 6,75 $ | 6,82 $ | 6,61 $ | +0,057 / +0,268 | 10:20 (Ziel, Kerze 10:15) | 6,61 $ | +16,37 $ | 1,80 $ | +14,57 $ |
| 23.11.2026 | AVAX | Short | 9:52 | 57,444324 | 6,99 $ | 7,15 $ | 6,68 $ | +0,160 / +0,344 | 15:55 (Glattstellen, nachgebucht) | 6,772 $ | +12,52 $ | 0,91 $ | +11,61 $ |
| 24.11.2026 | AVAX | Short | 10:45 | 92,6414 | 6,50 $ | 6,59 $ | 6,31 $ | +0,079 / +0,264 | 12:35 (Stop, Kerze 12:30) | 6,59 $ | −8,34 $ | 1,39 $ | −9,73 $ |
| 27.11.2026 | AVAX | Short | 9:53 | 62,88011 | 6,54 $ | 6,68 $ | 6,25 $ | +0,118 / +0,292 | 15:55 (Glattstellen) | 6,634 $ | −5,91 $ | 0,95 $ | −6,86 $ |
| 30.11.2026 | ETH | Short | 10:00 | 0,550088 | 1.636,10 $ | 1.646,81 $ | 1.614,68 $ | +0,033 / +0,180 | 12:20 (Stop, Kerze 12:15) | 1.646,81 $ | −5,89 $ | 1,53 $ | −7,43 $ |
| 03.12.2026 | ETH | Short | 9:53 | 0,576701 | 1.560,60 $ | 1.573,63 $ | 1.534,54 $ | +0,120 / +0,070 | 10:00 (Stop, Kerze 9:55) | 1.573,63 $ | −7,51 $ | 1,54 $ | −9,05 $ |
| 04.12.2026 | AVAX | Short | 10:45 | 85,638361 | 5,99 $ | 6,09 $ | 5,78 $ | +0,002 / +0,436 | 15:55 (Glattstellen) | 5,901 $ | +7,62 $ | 1,17 $ | +6,45 $ |
| 05.12.2026 | AVAX | Short | 9:52 | 135,048631 | 5,24 $ | 5,30 $ | 5,11 $ | +0,077 / +0,344 | 11:15 (Ziel, Kerze 11:10) | 5,11 $ | +17,56 $ | 1,61 $ | +15,95 $ |
| 05.12.2026 | BTC | Short | 11:15 | 0,011248 | 42.318,60 $ | 43.135,67 $ | 40.684,46 $ | +0,057 / +0,066 | 12:00 (Stop, Kerze 11:55) | 43.135,67 $ | −9,19 $ | 0,82 $ | −10,01 $ |
| 08.12.2026 | ETH | Short | 9:52 | 0,492092 | 1.424,34 $ | 1.442,24 $ | 1.388,54 $ | +0,072 / +0,206 | 13:10 (Stop, Kerze 13:05) | 1.442,24 $ | −8,81 $ | 1,20 $ | −10,01 $ |

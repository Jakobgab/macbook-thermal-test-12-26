# Auswertung: macOS-Testbatterie (14.12.2026), Version 5 (wissenschaftliche Aufbereitung)

Auswertung der beiden macOS-powermetrics-Logs (T1 CPU-only, T2 Kombo) aus dem Repo-Root.
Struktur: Abschnitt 3 = ausschließlich gemessene Werte, Abschnitt 4 = abgeleitete Größen
(R) mit expliziten Annahmen und Sensitivität, Abschnitt 8 = Hypothesen, Abschnitt 9 =
falsifizierbare Vorhersagen für den Repaste-Test, Abschnitt 10 = Limitationen.

## Dateien

| Datei | Inhalt |
|---|---|
| `bericht.html` | Vollständiger Bericht, 3 Grafiken eingebettet (selbstständig lesbar) |
| `bericht_kompakt.html` | Kompaktfassung für E-Mail-Anhang: nur die 3 Grafiken mit kurzer Einordnung, verlinkt auf den Vollbericht |
| `2026-12-14_mac_T1_samples.csv` | Geparste Zeitreihe T1 (551 Messzyklen, 2-s-Raster) |
| `2026-12-14_mac_T2_samples.csv` | Geparste Zeitreihe T2 (546 Messzyklen, 2-s-Raster) |
| `skripte/` | Reproduktion: `parse.py`, `analyze_v5.py` (stats_v5.json), `charts_v5.py` (Abb. 1-3), `build_report_v5.py` |

## Kernbefunde (roh gemessen)

- T1 (mprime Small FFTs, Takt fix 2.300 MHz, Lüfter max): CPU-Die Median 97,96 C, Max 101,07 C,
  24 Proben über TjMAX, 13,0 min >= 97 C, Paketleistung Median 40,17 W, Lüfter 5.481 U/min, 0 PROCHOT.
- T2 (mprime + FurMark): Last 15,8 min (11:15:12-11:31:01 Uhr, 472 Proben). Drosselung nach 48 s
  (Auslöser 101,03 C CPU-Die / 87 C GPU-Die / 36,87 W), danach Takt dauerhaft < 2.000 MHz (Plateau
  1.000 MHz), Paket 9-16 W (Median 11,7 W), GPU-Die max 95 C, 0 PROCHOT.
  Lastfenster-Heuristik: erste/letzte Probe mit P > 8 W oder Cores > 60 % (erfasst das gedrosselte
  Plateau; Idle liegt bei <= 4,1 W / <= 51 %).
- Abgeleitet: R = 1,891 K/W (IQR 1,767-1,926, T1 ungedrosselt) bzw. 1,624 K/W (T2 vor Drosselung);
  Obergrenze aus der Intel-TDP-Definition: R_TDP = (100 - T_amb)/45 = 1,73 K/W bei T_amb = 22 C.
  R liegt für jede angenommene Raumtemperatur von 18-26 C oberhalb dieser Grenze.
  T_amb wurde nicht gemessen (Annahme 22 C, Sensitivität im Bericht Abschnitt 4).
- Cross-OS (qualitativ, andere Messkette): gleiches Symptom unter Windows, ebenfalls 0 PROCHOT.

## Reproduktion

```bash
python3 skripte/parse.py          # Original-Logs -> samples.json
python3 skripte/analyze_v5.py     # Kennzahlen -> stats_v5.json
python3 skripte/charts_v5.py      # Abbildungen 1-3 (300 dpi, Okabe-Ito, Panels a-c)
python3 skripte/build_report_v5.py # bericht.html (Grafiken eingebettet)
```

Hinweise: powermetrics-Paketleistung ist energiemodellbasiert, daher sind absolute R-Werte
nur innerhalb derselben Messkette vergleichbar (Windows-R aus der HWiNFO-Kette wird im
Bericht deshalb nicht quantitativ verglichen). Raumtemperatur beim nächsten Test mit
Thermometer messen und in analyze_v5.py als ROOM eintragen.

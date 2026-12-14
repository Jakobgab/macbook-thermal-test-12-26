# Auswertung: macOS-Testbatterie (14.12.2026)

Auswertung der beiden macOS-powermetrics-Logs (T1 CPU-only, T2 Kombo) aus dem Repo-Root.
Ergebnis: Das Windows-Throttle-Symptom ist unter macOS vollstaendig reproduziert, Cross-OS-Beweis erbracht.

## Dateien

| Datei | Inhalt |
|---|---|
| `bericht.html` | Vollstaendiger Bericht mit 4 eingebetteten Grafiken (oeffnen und lesen, keine weiteren Dateien noetig) |
| `2026-12-14_mac_T1_samples.csv` | Geparste Zeitreihe T1 (551 Messzyklen, 2-s-Raster) |
| `2026-12-14_mac_T2_samples.csv` | Geparste Zeitreihe T2 (546 Messzyklen, 2-s-Raster) |
| `skripte/` | Reproduktion: `parse.py` (Logs -> samples.json), `analyze.py` (Kennzahlen), `charts.py` (Grafiken + CSVs), `build_report.py` (bericht.html) |

## Kernaussagen

- T1 (mprime Small FFTs, Turbo aus, Luefter max): CPU-Die parkt 13 min bei 97-101 C bei 40 W; 24 Messpunkte ueber TjMAX; R = 1,89 K/W; gesundes Vergleichsgeraet ca. 0,9-1,2 K/W (hergeleitet, Belege im Bericht).
- T2 (mprime + FurMark): Klemm-Ausloeser bei 101,5 C CPU-Die / 85 C GPU-Die, danach SMC-Plimit-Treppe (1 -> 38), Takt 2.300 -> 1.000-1.700 MHz, Package 43,6 -> 10-20 W, GPU-Die max 95 C.
- 0 PROCHOT in beiden Tests: Klemmung laeuft ueber die SMC-Plattform-Limit-Schicht, identisch zu Windows (Protokolle 3/4/5). Treiber-/OS-These damit widerlegt.
- Detaillierte Zahlen, Tabellen, Abnahmekriterien nach Repaste: siehe `bericht.html`.

## Reproduktion

```bash
python3 skripte/parse.py        # liest die Original-Logs, schreibt samples.json
python3 skripte/analyze.py      # Kennzahlen, schreibt stats.json
python3 skripte/charts.py       # 4 PNGs + geparste CSVs
python3 skripte/build_report.py # bericht.html (PNGs eingebettet)
```

Annahme Raumtemperatur 22 C (wie Windows-Protokoll 4/5). powermetrics-Paketleistung ist
energiemodellbasiert, absolute R-Werte nur innerhalb derselben Messkette vergleichbar.
Quellen fuer alle Vergleichswerte (Intel ARK, AppleInsider-Dauertest am gesunden Geraet,
Electronics Cooling zu Pump-out, Honeywell PTM7950-Datenblatt, Apple-Doku): bericht.html, Kapitel Quellen.

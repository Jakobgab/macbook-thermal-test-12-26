# macbook-thermal-test-12-26

Reproduzierbare Thermo-Testbatterie zum Leistungskollaps des MacBook Pro 16,4 (i9-9880H, Radeon Pro 5600M): identische Tests auf Windows 11 und macOS Catalina als Beweisführung für den thermischen Defekt (Wärmeleitpasten-Pump-out nach Repaste Juli/August 2026).

## Aufbau

| Pfad | Inhalt |
|---|---|
| `2026-12-14_win_T1.CSV`, `2026-12-14_win_T2.CSV` | Windows-Rohlogs (HWiNFO, 2-s-Raster) |
| `2026-12-14_mac_T1.txt`, `2026-12-14_mac_T2.txt` | macOS-Rohlogs (powermetrics, 2-s-Raster) |
| `auswertung/bericht.html` | Auswertungsbericht mit Grafiken, Tabellen und Diagnose |
| `auswertung/` | geparste Zeitreihen (CSV) und Reproduktionsskripte |

## Kernaussagen (macOS, 14.12.2026)

- **T1 (CPU-only):** Die-Temperatur Median 97,96 °C, Max 101,07 °C (24 Messpunkte über TjMAX), 13 min ≥ 97 °C, bei 40 W und Maximal-Lüftern. Abgeleiteter Wärmewiderstand R = 1,891 K/W (IQR 1,767-1,926), oberhalb der TDP-Obergrenze von 1,73 K/W (Intel-Definition), robust für Raumtemperatur 18-26 °C.
- **T2 (CPU+GPU):** Last 15,8 min (11:15:12-11:31:01 Uhr). Drosselung nach 48 s (Auslöser: 101,03 °C CPU-Die / 87 °C GPU-Die / 36,87 W), danach SMC-Plimit-Treppe bis Stufe 38, Takt 2.300 → dauerhaft < 2.000 MHz (Plateau 1.000 MHz), Package 43,6 → 9-16 W (Median 11,7 W), GPU-Die max 95 °C.
- **0 PROCHOT** in beiden Tests, Drosselung läuft über die SMC-Plattform-Limit-Schicht: identische Signatur wie unter Windows. Treiber- und OS-Theorien sind damit widerlegt, die Ursache sitzt im Wärmepfad.

Vergleichswerte sind belegt und im Bericht als solche gekennzeichnet: Intel-Spezifikation des i9-9880H (TjMAX/TDP), direkt publizierte Messwerte eines gesunden Vergleichsgeräts (AppleInsider), Fachliteratur zum Pump-out-Mechanismus, Honeywell-Datenblatt zu PTM7950 (Quellenverzeichnis im Bericht). Annahmen (z. B. Raumtemperatur) werden explizit mit Sensitivität ausgewiesen, nicht stillschweigend getroffen.

Details, Methodik, Cross-OS-Vergleich und Abnahmekriterien nach Repaste: [auswertung/bericht.html](auswertung/bericht.html)

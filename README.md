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

- **T1 (CPU-only):** Die parkt 13 min bei 97-101 °C bei 40 W und Maximal-Lüftern, 24 Messpunkte über TjMAX. R = 1,89 K/W (Referenz gesund: 0,6-1,2 K/W).
- **T2 (CPU+GPU):** Klemm-Auslöser bei 101,5 °C CPU-Die / 85 °C GPU-Die, danach SMC-Plimit-Treppe (1 → 38), Takt 2.300 → 1.000-1.700 MHz, Package 43,6 → 10-20 W, GPU-Die max 95 °C.
- **0 PROCHOT** in beiden Tests, Klemmung läuft über die SMC-Plattform-Limit-Schicht: identische Signatur wie unter Windows. Treiber- und OS-Theorien sind damit widerlegt, die Ursache sitzt im Wärmepfad.

Details, Methodik, Cross-OS-Vergleich und Abnahmekriterien nach Repaste: [auswertung/bericht.html](auswertung/bericht.html)

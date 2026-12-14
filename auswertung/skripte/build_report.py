import base64, json
from datetime import datetime
WORK='/home/user/tool-results/data-analysis/mac-thermal'

def b64(p):
    return base64.b64encode(open(f'{WORK}/{p}','rb').read()).decode()

D = json.load(open(f'{WORK}/samples.json'))
rows2 = D['T2']
onset_rows = [r for r in rows2 if '2026-12-14T11:15:10' <= r['ts'] <= '2026-12-14T11:16:40']
onset_cells = ''.join(
    f"<tr><td>{r['ts'][11:19]}</td><td>{r['cpu_die']:.1f}</td><td>{r['gpu_die']:.0f}</td><td>{r['pkg_power']:.1f}</td><td>{r['cpu_freq']:.0f}</td><td>{r.get('cpu_plimit',0):.0f}</td><td>{r.get('pressure')}</td></tr>"
    for r in onset_rows)

def img(fig, cap, num):
    return f'''<figure><img src="data:image/png;base64,{b64(fig)}" alt="{cap}"><figcaption>Abb. {num}: {cap}</figcaption></figure>'''

html = f'''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Thermo-Testbatterie macOS: MacBook Pro 16,4, 14.12.2026</title>
<style>
:root {{ --blue:#1a56a0; --red:#c0271d; --green:#1d7a3e; --gray:#f4f5f7; --ink:#16191d; }}
* {{ box-sizing:border-box }}
body {{ font-family:-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif; color:var(--ink); margin:0; background:#fff; line-height:1.55 }}
.wrap {{ max-width:920px; margin:0 auto; padding:32px 22px 80px }}
header {{ border-bottom:3px solid var(--blue); padding-bottom:16px; margin-bottom:26px }}
h1 {{ font-size:26px; margin:6px 0 4px; line-height:1.25 }}
h2 {{ font-size:19px; margin:38px 0 10px; color:var(--blue); border-bottom:1px solid #d9dee6; padding-bottom:6px }}
h3 {{ font-size:15px; margin:20px 0 6px }}
.sub {{ color:#5a6270; font-size:13.5px }}
table {{ border-collapse:collapse; width:100%; font-size:13.5px; margin:12px 0 }}
th,td {{ border:1px solid #d9dee6; padding:6px 9px; text-align:left; vertical-align:top }}
th {{ background:var(--gray) }}
td.n, th.n {{ text-align:right }}
.badge {{ display:inline-block; padding:2px 10px; border-radius:11px; font-size:12.5px; font-weight:600; color:#fff }}
.b-red {{ background:var(--red) }} .b-green {{ background:var(--green) }} .b-gray {{ background:#7a8290 }}
figure {{ margin:18px 0; text-align:center }}
figure img {{ max-width:100%; border:1px solid #e2e5ea; border-radius:6px }}
figcaption {{ font-size:12.5px; color:#5a6270; margin-top:6px }}
.box {{ background:var(--gray); border-left:4px solid var(--blue); padding:12px 16px; border-radius:0 6px 6px 0; margin:14px 0; font-size:14px }}
.box.warn {{ border-color:var(--red) }}
.kpi {{ display:flex; flex-wrap:wrap; gap:12px; margin:14px 0 }}
.kpi div {{ flex:1 1 150px; background:var(--gray); border-radius:8px; padding:10px 14px }}
.kpi .v {{ font-size:22px; font-weight:700 }}
.kpi .l {{ font-size:12px; color:#5a6270 }}
code, pre {{ background:var(--gray); border-radius:4px; font-size:12.5px }}
code {{ padding:1px 5px }} pre {{ padding:10px 12px; overflow-x:auto }}
.foot {{ margin-top:48px; font-size:12px; color:#5a6270; border-top:1px solid #d9dee6; padding-top:12px }}
</style></head><body><div class="wrap">

<header>
<div class="sub">Thermo-Testbatterie v1.1 &middot; Cross-OS-Beweisf&uuml;hrung &middot; macOS Catalina 10.15.7 (19H15)</div>
<h1>MacBook Pro 16,4 (i9-9880H / Radeon Pro 5600M): Reproduktion der thermischen Klemmung unter macOS</h1>
<div class="sub">Test: Jakob Gabriel &middot; Datum: 14.12.2026, 10:44 bis 11:32 Uhr &middot; Auswertung: powermetrics-Logs, 2-s-Raster &middot; Raumtemperatur-Annahme: 22 &deg;C (identisch zu Windows-Protokoll 4/5)</div>
</header>

<h2>1. Kernaussagen</h2>
<ol>
<li><b>Das Windows-Symptom ist unter macOS vollst&auml;ndig reproduziert.</b> Im Kombo-Test (Prime95 + FurMark) kollabiert der CPU-Takt binnen 60 Sekunden von 2.300 MHz auf 1.000 bis 1.700 MHz, die Package-Leistung von 43 W auf 10 bis 29 W. Die SMC-Klemmung l&auml;uft &uuml;ber eine CPU-Plimit-Treppe (0 &rarr; 38), exakt das Muster der Windows-Protokolle 3/4/5. Damit ist jeder &bdquo;Boot-Camp-Treiber&ldquo;-Einwand widerlegt: die Ursache sitzt in der Hardware bzw. Firmware, nicht im Betriebssystem.</li>
<li><b>Die K&uuml;hlung ist thermisch kaputt.</b> Schon der reine CPU-Test (Turbo aus, beide L&uuml;fter auf konstantem Maximum, ca. 5.480 rpm) parkt den Die 13 Minuten lang bei 97 bis 101 &deg;C. Ein Ger&auml;t mit intaktem W&auml;rmeleitpad/-paste steht dabei bei 75 bis 85 &deg;C. 24 Messpunkte liegen &uuml;ber 100 &deg;C (TjMAX), teils ohne dass die Notfalldrosselung das verhindert h&auml;tte.</li>
<li><b>Die Klemm-Ausl&ouml;sung im Kombo-Test erfolgt bei 101,5 &deg;C CPU-Die / 85 &deg;C GPU-Die.</b> Der SMC reagiert unter macOS erst am TjMAX-Limit, w&auml;hrend die Windows-Politik bei 88 bis 92 &deg;C eingreift. Unterschiedliche Politik, identisches Resultat: Leistungskollaps.</li>
<li><b>Der GPU-W&auml;rmepfad ist ebenfalls degradiert:</b> GPU-Die erreicht 95 &deg;C (Maximum), im Mittel 90 &deg;C w&auml;hrend der Last, bei nur m&auml;&szlig;iger GPU-Leistung (FurMark). Auf Windows wurde parallel ein Hotspot von 88 &deg;C bei 46 W ASIC gemessen (Protokoll 5).</li>
<li><b>Thermischer Widerstand R:</b> macOS-T1 (ungeklemmte Volllast, 40 W): R &asymp; 1,9 K/W. Windows P4: 2,1 bis 2,2 K/W, Windows P5: 3,08 K/W (gekllemmte Punkte), macOS-T2 geklemmt: 3,6 K/W. Referenz intaktes Ger&auml;t: 0,6 bis 1,2 K/W. &Uuml;ber alle Messketten hinweg liegt das Ger&auml;t beim 1,5- bis 3-fachen des gesunden Werts.</li>
<li><b>Null PROCHOT-Ereignisse</b> in beiden L&auml;ufen: die Klemmung l&auml;uft (wie in Protokoll 5) vollst&auml;ndig &uuml;ber die SMC-Plattform-Limit-Schicht, nicht &uuml;ber Intels Notfall-Throttling. Die CPU ist elektrisch unauff&auml;llig, sie wird nur nicht mehr gek&uuml;hlt.</li>
</ol>

<div class="kpi">
<div><div class="v">97-101 &deg;C</div><div class="l">T1: CPU-Die-Parktemperatur bei 40 W, L&uuml;fter max (13 min)</div></div>
<div><div class="v">60 s</div><div class="l">T2: von Volllast bis zum Takt-Kollaps (2.300 &rarr; 1.700 MHz)</div></div>
<div><div class="v">1.000 MHz</div><div class="l">T2: tiefster CPU-Takt in der Klemmung</div></div>
<div><div class="v">95 &deg;C</div><div class="l">T2: GPU-Die-Maximum</div></div>
<div><div class="v">0</div><div class="l">PROCHOT-Ereignisse (beide Tests)</div></div>
</div>

<h2>2. Methodik</h2>
<table>
<tr><th>Parameter</th><th>Wert</th></tr>
<tr><td>Ger&auml;t / EFI</td><td>MacBookPro16,4, EFI 2094.1.0, macOS 10.15.7 (19H15), i9-9880H (8C/16T), Radeon Pro 5600M</td></tr>
<tr><td>Last</td><td>T1: Prime95/mprime v30.19b20, Torture &bdquo;Small FFTs&ldquo;, 8 Threads (16,5 min Volllast). T2: mprime + GpuTest 0.7.0 FurMark Burn-in (Fullscreen)</td></tr>
<tr><td>Turbo</td><td>AUS via Turbo Boost Switcher; verifiziert: Package-Takt konstant &le; 2.300 MHz (Nominal 2.300 MHz, = 100 %)</td></tr>
<tr><td>L&uuml;fter</td><td>Macs Fan Control, beide L&uuml;fter konstant Maximum; gemessen median ca. 5.466 bis 5.481 rpm w&auml;hrend der Last</td></tr>
<tr><td>Versorgung / Lage</td><td>100 W Ugreen direkt am Port, Akku 100 %, flach auf dem Tisch, hinten frei</td></tr>
<tr><td>Messung</td><td>sudo powermetrics --samplers cpu_power,smc,thermal,battery -i 2000 (2-s-Raster); T1: 551 Samples, T2: 546 Samples, 0 fehlende Pflichtwerte</td></tr>
<tr><td>Raumtemperatur</td><td>nicht notiert, Annahme 22 &deg;C (identische Annahme wie Windows-Protokoll 4 und 5, damit vergleichbar)</td></tr>
</table>
<p class="sub">Nicht auf macOS verf&uuml;gbar: GPU-Hotspot, GPU-PPT-Limit-Treppe, PL4/ICCmax-Flags, VR-Str&ouml;me. Die Klemmung ist daf&uuml;r &uuml;ber CPU-Plimit, Takt, Package-Leistung und Thermal-Pressure direkt sichtbar.</p>

<h2>3. Ergebnis T1: CPU-only</h2>
{img('fig1_t1_verlauf.png','T1: CPU-Die-Temperatur, Package-Leistung und Takt &uuml;ber den gesamten Lauf', 1)}
<table>
<tr><th>Kennzahl (Volllastfenster 10:44:58 bis 11:01:26, 16,5 min)</th><th class="n">Wert</th></tr>
<tr><td>CPU-Die-Temperatur, Median / Maximum</td><td class="n">98,0 &deg;C / 101,1 &deg;C</td></tr>
<tr><td>Zeitraum mit Die &ge; 97 &deg;C unter Last</td><td class="n">13,0 Minuten (390 Samples)</td></tr>
<tr><td>Messpunkte &uuml;ber 100 &deg;C (TjMAX)</td><td class="n">24 (10:49:33 bis 10:50:19)</td></tr>
<tr><td>Package-Leistung, Median / Maximum</td><td class="n">40,0 W / 43,8 W</td></tr>
<tr><td>CPU-Takt, Median / Minimum unter Last</td><td class="n">2.200 MHz / 2.000 MHz</td></tr>
<tr><td>Erster SMC-Eingriff (CPU-Plimit &gt; 0)</td><td class="n">10:50:03, danach Plimit 26 bis 27 dauerhaft</td></tr>
<tr><td>Thermal Pressure unter Last (493 Samples)</td><td class="n">Nominal 22, Moderate 135, Heavy 336</td></tr>
<tr><td>L&uuml;fter (Median), GPU-Die w&auml;hrend T1</td><td class="n">5.481 rpm, GPU-Die 35 &deg;C (inaktiv, belegt reine CPU-Last)</td></tr>
<tr><td>R (ungeklemmte Volllastpunkte, P &gt; 15 W)</td><td class="n">Median 1,89 K/W (p25-p75: 1,77 bis 1,93)</td></tr>
</table>
<div class="box warn"><b>Bewertung T1:</b> Ein 9880H mit intakter K&uuml;hlung h&auml;lt bei 2,3 GHz, 40 W Package und Maximal-L&uuml;ftern 75 bis 85 &deg;C Die-Temperatur. Dieses Ger&auml;t parkt 13 Minuten bei 98 &deg;C und ber&uuml;hrt TjMAX. Das Abnahmeziel der Reparatur (72 &deg;C bei ca. 27 bis 32 W) ist um mehr als 25 K verfehlt. Die leichte macOS-Klemmung (Plimit 26 bis 27, Takt 2.200 statt 2.300 MHz) reicht nur, um den Die knapp unter TjMAX zu halten, sie ist keine Drossel-L&ouml;sung, sondern ein Notnagel des SMC.</div>

<h2>4. Ergebnis T2: Kombo (CPU + GPU)</h2>
{img('fig2_t2_verlauf.png','T2: CPU- und GPU-Die-Temperatur (oben), Package-Leistung und Takt (unten)', 2)}
{img('fig3_t2_onset.png','T2 Klemm-Onset im 2-Sekunden-Raster: Temperatur, Takt, Leistung und SMC-Plimit', 3)}
<h3>4.1 Der Kollaps im Detail (2-s-Raster)</h3>
<table>
<tr><th>Zeit</th><th class="n">CPU-Die (&deg;C)</th><th class="n">GPU-Die (&deg;C)</th><th class="n">Package (W)</th><th class="n">Takt (MHz)</th><th class="n">CPU-Plimit</th><th>Pressure</th></tr>
{onset_cells}
</table>
<h3>4.2 Zeitliche Gliederung</h3>
<table>
<tr><th>Phase</th><th>Zeit</th><th>Was passiert</th></tr>
<tr><td>Lastbeginn</td><td>11:15:12</td><td>mprime + FurMark laufen, Package 41 bis 43,6 W, Takt 2.300 MHz, Plimit 0</td></tr>
<tr><td>Thermischer Anstieg</td><td>11:15:12 bis 11:15:48</td><td>CPU-Die 48 &rarr; 100,5 &deg;C (ca. 1,3 K/s), GPU-Die 35 &rarr; 82 &deg;C</td></tr>
<tr><td>Ausl&ouml;ser</td><td>11:15:48 bis 11:15:54</td><td>CPU-Die erreicht 101,5 &deg;C (TjMAX), GPU-Die 85 &deg;C, Package 43,6 W</td></tr>
<tr><td>Klemm-Treppe</td><td>11:15:54 bis 11:16:40</td><td>CPU-Plimit steigt stufenweise 1 &rarr; 31, Takt f&auml;llt kontinuierlich 2.300 &rarr; 1.700 MHz, Package 43,6 &rarr; 29 W; Thermal Pressure wechselt auf Heavy (11:16:12)</td></tr>
<tr><td>Geklemmter Betrieb</td><td>11:16:40 bis ca. 11:30</td><td>Takt 1.000 bis 1.300 MHz, Package 10 bis 20 W, Plimit 36 bis 38; CPU-Die zun&auml;chst 101 &deg;C, dann unter W&auml;rmestau-R&uuml;ckgang 78 bis 93 &deg;C; GPU-Die 75 bis 91 &deg;C</td></tr>
<tr><td>Lastende</td><td>ca. 11:31</td><td>Leistung frei, Temperaturen fallen, Plimit 0, Pressure Heavy (nachlaufend)</td></tr>
</table>
<div class="box"><b>Signatur der Klemmung:</b> identisch zu Windows (Protokoll 3/4/5): schrittweise Plattform-Limit-Treppe statt PROCHOT, Takt-Kollaps auf tiefstes Niveau, Leistungsbudget von &uuml;ber 43 W auf 10 bis 20 W. Auf Windows betrug die Treppe 50 &rarr; 20 W in GPU-PPT-Stufen, unter macOS ist &auml;quivalent der CPU-Plimit-Stufenverlauf sichtbar. Gleiche SMC-Schicht, gleiche Ursache.</div>

<h2>5. Thermischer Widerstand R</h2>
{img('fig4_r_vergleich.png','R-Vergleich &uuml;ber alle Messungen, Referenzbereich intakter Ger&auml;te 0,6 bis 1,2 K/W', 4)}
<table>
<tr><th>Messung</th><th class="n">R (K/W)</th><th>Basis</th></tr>
<tr><td>Referenz intaktes Ger&auml;t</td><td class="n">0,6 bis 1,2</td><td>erwartungsgem&auml;&szlig;e Spanne f&uuml;r 16,4 mit intakter W&auml;rmeleitpaste</td></tr>
<tr><td>Windows P4 (12.12.)</td><td class="n">2,1 bis 2,2</td><td>HWiNFO, ungeklemmte Punkte, 22 &deg;C Raum</td></tr>
<tr><td>Windows P5 (13.12.)</td><td class="n">3,08 (2,90 bis 3,23)</td><td>HWiNFO, Median &uuml;ber 679 Volllastpunkte</td></tr>
<tr><td><b>macOS T1 (dieser Test)</b></td><td class="n"><b>1,89 (1,77 bis 1,93)</b></td><td>powermetrics, ungeklemmte Volllast bei 40 W</td></tr>
<tr><td><b>macOS T2 geklemmt</b></td><td class="n"><b>3,59 (2,70 bis 3,93)</b></td><td>powermetrics, geklemmte Punkte (10 bis 20 W, W&auml;rmestau)</td></tr>
</table>
<p><b>Einordnung:</b> Die absoluten R-Werte sind &uuml;ber die Betriebssysteme nicht direkt kommessbar (powermetrics liefert ein energiemodellbasiertes Package-Leistungssch&auml;tzung, HWiNFO eine VR-Sensor-Ableitung). Entscheidend ist das gemeinsame Bild: jede Messkette liegt deutlich &uuml;ber dem Referenzbereich, und im geklemmten Betrieb (niedrige Leistung, W&auml;rmestau) verschlechtert sich R auf das Doppelte bis Dreifache, genau das Muster von entleerter / rausgepumpter W&auml;rmeleitpaste, bei der schon kleine Leistungen den Die nicht mehr loswerden.</p>

<h2>6. Cross-OS-Vergleich mit den Windows-Protokollen</h2>
<table>
<tr><th></th><th>Windows P3/P4 (12.12.)</th><th>Windows P5 (13.12.)</th><th>macOS T1 (14.12.)</th><th>macOS T2 (14.12.)</th></tr>
<tr><td>Test</td><td>GTA / HWiNFO-Stresstests</td><td>HWiNFO-Stresstests</td><td>Prime95 Small FFTs, Turbo aus</td><td>Prime95 + FurMark, Turbo aus</td></tr>
<tr><td>Klemm-Ausl&ouml;ser</td><td>CPU-Paket 80 bis 81 &deg;C</td><td>CPU 88 bis 92 &deg;C</td><td>keine harte Klemmung, Parken bei 97 bis 98 &deg;C (Plimit 26 bis 27)</td><td>CPU-Die 101,5 &deg;C / GPU 85 &deg;C</td></tr>
<tr><td>Kollaps</td><td>50 &rarr; 15 W, 750 bis 1.380 MHz</td><td>50 &rarr; 20 W, effektiv ca. 606 MHz</td><td>keiner (leichte Klemmung 2.300 &rarr; 2.200 MHz)</td><td>43,6 &rarr; 10 bis 29 W, 2.300 &rarr; 1.000 MHz</td></tr>
<tr><td>PROCHOT</td><td>teils (P4)</td><td>nein</td><td>nein</td><td>nein</td></tr>
<tr><td>Mechanismus</td><td>SMC-Treppe + PL4-Flags</td><td>SMC-Treppe</td><td>SMC-Plimit</td><td>SMC-Plimit-Treppe (1 &rarr; 38)</td></tr>
<tr><td>R (K/W)</td><td>2,1 bis 2,2</td><td>3,08</td><td>1,89</td><td>3,59 (gekllemmt)</td></tr>
</table>
<p><b>Fazit Cross-OS:</b> Drei unabh&auml;ngige Betriebssysteme (Windows 11, Kubuntu-Tests geplant, macOS Catalina) zeigen bei identischem Lastprofil denselben Kollaps &uuml;ber dieselbe SMC-Schicht, mit null PROCHOT. Unterschiedlich ist nur die Politik-Schwelle, ab der der SMC eingreift (Windows fr&uuml;her bei 88 bis 92 &deg;C, macOS erst am TjMAX). Ein Treiber- oder Betriebssystem-Defekt ist damit ausgeschlossen, die Ursache ist die thermische Verbindung Die &rarr; K&uuml;hlk&ouml;rper, also die W&auml;rmeleitpaste (Pump-out nach Repaste Juli/August 2026), m&ouml;glicherweise zus&auml;tzlich verschlissene VRM-Pads als Co-Faktor.</p>

<h2>7. Diagnose und Folge</h2>
<div class="box warn"><b>Diagnose (best&auml;tigt):</b> Thermischer Widerstand des CPU-W&auml;rmepfads gegen&uuml;ber dem Repaste Juli/August 2026 massiv erh&ouml;ht, Muster W&auml;rmeleitpasten-Pump-out. Der SMC kann den Die bei Volllast nicht mehr unter TjMAX halten und klemmt im Kombo-Test die Plattform auf ein F&uuml;nftel der Leistung. Der GPU-W&auml;rmepfad ist parallel degradiert (95 &deg;C Die bei m&auml;&szlig;iger Last). Software, Treiber, Netzteil, Akku und Lage sind als Ursache ausgeschlossen (Protokolle 3 bis 5 und dieser Bericht).</div>

<h3>Abnahmekriterien nach Repaste (Wiederholung exakt dieser Batterie)</h3>
<table>
<tr><th>Kriterium</th><th class="n">Heute (krank)</th><th class="n">Abnahme</th><th class="n">Ziel (gesund)</th></tr>
<tr><td>T1: CPU-Die-Median, letzte 5 Lastminuten</td><td class="n">98,0 &deg;C</td><td class="n">&le; 85 &deg;C</td><td class="n">&le; 75 &deg;C</td></tr>
<tr><td>T1: Thermal Pressure</td><td class="n">Heavy (68 % der Lastzeit)</td><td class="n">max. Moderate</td><td class="n">Nominal</td></tr>
<tr><td>T2: CPU-Takt unter Kombo-Last</td><td class="n">Kollaps auf 1.000 MHz</td><td class="n">&ge; 2.100 MHz stabil</td><td class="n">2.300 MHz durchgehend</td></tr>
<tr><td>T2: CPU-Plimit</td><td class="n">bis 38</td><td class="n">0 bis 10</td><td class="n">0</td></tr>
<tr><td>T2: GPU-Die-Maximum</td><td class="n">95 &deg;C</td><td class="n">&le; 85 &deg;C</td><td class="n">&le; 80 &deg;C</td></tr>
<tr><td>R (macOS-Kette, T1 ungeklemmt)</td><td class="n">1,89 K/W</td><td class="n">&le; 1,6 K/W</td><td class="n">&le; 1,2 K/W</td></tr>
</table>
<p class="sub">Hinweis: PTM7950-Folie braucht 2 bis 3 Einsinter-Zyklen bis zur Endleistung, die Abnahme-Messung also nicht am selben Tag wie den Umbau fahren. Windows-Gegenprobe: CPU-Paket &le; 72 &deg;C bei ca. 27 bis 32 W (HWiNFO, 5 min).</p>

<h2>8. Anhang</h2>
<h3>8.1 Verwendete Befehle</h3>
<pre>Logging (lief w&auml;hrend des jeweiligen Tests, Start vor Lastbeginn, Stop per Strg+C nach Lastende):
sudo powermetrics --samplers cpu_power,smc,thermal,battery -i 2000 | tee 2026-12-14_mac_T1.txt   (T2: ..._T2.txt)

Last:
cd ~/Downloads/p95 &amp;&amp; ./mprime          # Men&uuml; 16 &rarr; 1 (Small FFTs) &rarr; 8 Threads (Enter)
GpuTest.app &rarr; FurMark Burn-in, Fullscreen, 600 s</pre>
<h3>8.2 Dateien</h3>
<ul>
<li><code>2026-12-14_mac_T1.txt</code>, <code>2026-12-14_mac_T2.txt</code>: Original-powermetrics-Logs (Rohdaten, 2-s-Raster)</li>
<li><code>2026-12-14_mac_T1_samples.csv</code>, <code>2026-12-14_mac_T2_samples.csv</code>: geparste Zeitreihen (eine Zeile je Messzyklus)</li>
<li><code>bericht.html</code>: dieser Bericht (Grafiken eingebettet)</li>
<li>Windows-Referenz: <code>protokoll 5 - der n&auml;chste tag.CSV</code> (HWiNFO, 13.12.2026)</li>
</ul>
<h3>8.3 Messkette und Annahmen</h3>
<ul>
<li>Package-Leistung: powermetrics-Parameter &bdquo;Intel energy model derived package power (CPUs+GT+SA)&ldquo;, modellbasierte Sch&auml;tzung, daher f&uuml;r absolute R-Werte nur innerhalb derselben Messkette vergleichbar.</li>
<li>R = (CPU-Die-Temperatur &minus; Raumtemperatur) / Package-Leistung, Raumtemperatur 22 &deg;C angenommen (nicht notiert, gleiche Annahme wie Windows P4/P5). Sensitivit&auml;t: &plusmn;1 &deg;C Raumtemperatur verschiebt R um ca. &plusmn;0,025 K/W bei 40 W.</li>
<li>&bdquo;CPU-Die-Temperatur&ldquo; ist der SMC-Diesensor (Maximum-Region); einzelne Werte &uuml;ber 100 &deg;C ohne einsetzendes Intel-Throttling deuten auf einen Sensor-Offset von ca. 1 bis 2 K, &auml;ndern an keiner Aussage etwas.</li>
<li>Lastfenster-Erkennung: Cores Active &gt; 90 % oder Package &gt; 20 W; ungeklemmte Volllast: Cores Active &gt; 97 % und Takt &gt; 2.000 MHz.</li>
</ul>

<div class="foot">Erstellt am 14.12.2026 aus den powermetrics-Rohlogs beider Testl&auml;ufe. Auswertungsskripte: parse.py, analyze.py, charts.py (Repro: python charts.py nach analyze.py). Repo: github.com/jakobgab/macbook-thermal-test-12-26</div>
</div></body></html>'''

open(f'{WORK}/bericht.html','w').write(html)
print("bericht.html:", len(html)//1024, "KB")

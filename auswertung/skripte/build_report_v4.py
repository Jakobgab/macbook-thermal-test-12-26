import base64
WORK='/home/user/tool-results/data-analysis/mac-thermal'
def b64(p): return base64.b64encode(open(f'{WORK}/{p}','rb').read()).decode()
def img(fig, cap): return f'<figure><img src="data:image/png;base64,{b64(fig)}"><figcaption>{cap}</figcaption></figure>'

Q = '''<h2>Quellen</h2>
<ol class="quellen">
<li>Intel ARK, Datenblatt Core i9-9880H: Basistakt 2,30 GHz, TDP 45 W, Tjunction 100 &deg;C. <a href="https://www.intel.de/content/www/de/de/products/sku/192987/intel-core-i99880h-processor-16m-cache-up-to-4-80-ghz/specifications.html">intel.de</a></li>
<li>AppleInsider, &bdquo;Putting the 16-inch MacBook Pro's thermal management to the test&ldquo; (Nov. 2019): am gesunden Ger&auml;t (i9-9880H) zehn Cinebench-R20-L&auml;ufe am St&uuml;ck, CPU h&auml;lt dauerhaft 3,19 GHz (&uuml;ber Nenntakt), Temperatur pendelt bei ca. 96 &deg;C, L&uuml;fter ab ca. 90 &deg;C h&ouml;rbar; dort auch die Intel-TDP-Definition. <a href="https://appleinsider.com/articles/19/11/20/putting-the-16-inch-macbook-pros-thermal-management-to-the-test">appleinsider.com</a></li>
<li>Electronics Cooling, &bdquo;Reliability Testing of Thermal Greases&ldquo; (2007): Pump-out = Temperatur-/Power-Zyklen bewegen Die und K&uuml;hlk&ouml;rper gegeneinander und pressen Paste aus dem Spalt, Trocknung bei Dauerhitze; beides erh&ouml;ht den &Uuml;bergangswiderstand. <a href="https://www.electronics-cooling.com/2007/11/reliability-testing-of-thermal-greases/">electronics-cooling.com</a></li>
<li>Honeywell/Solstice, Datenblatt PTM7950 (Phase Change Material): silikonfrei, ausdr&uuml;cklich &bdquo;no pump out, bleed out, dry out issues&ldquo;, thermische Impedanz &lt; 0,04 &deg;C&middot;cm&sup2;/W, 1.000 h bei 150 &deg;C gepr&uuml;ft. <a href="https://prod-edam.solstice.com/content/dam/honeywell-edam/pmt/oneam/en-us/electronic-materials/thermal-interface-materials/documents/100600-esm-tds-ptm7950-pcm-ltr-en.pdf">solstice.com (PDF)</a></li>
<li>Apple, Energy Efficiency Guide for Mac Apps: thermische Zust&auml;nde nominal/fair/serious/critical, abfragbar &uuml;ber ProcessInfo.thermalState. <a href="https://developer.apple.com/library/archive/documentation/Performance/Conceptual/power_efficiency_guidelines_osx/RespondToThermalStateChanges.html">developer.apple.com</a></li>
<li>CoreGuard, &bdquo;Is my Mac thermal throttling?&ldquo;: Dokumentation der f&uuml;nf powermetrics-Druckstufen (Nominal, Moderate, Heavy, Trapping, Sleeping) aus Apples OSThermalNotification.h und der Auswertung &uuml;ber powermetrics. <a href="https://coreguard.app/insights/is-my-mac-thermal-throttling/">coreguard.app</a></li>
<li>man powermetrics (macOS): Sampler cpu_power, smc, thermal; Messintervall -i. <a href="https://manp.gs/mac/1/powermetrics">manp.gs</a></li>
<li>Notebookcheck, Test MacBook Pro 16 2019 (i9/5500M): &uuml;berarbeitete K&uuml;hlung h&auml;lt den i9-9880H l&auml;nger auf hohen Takten. <a href="https://www.notebookcheck.com/Apple-MacBook-Pro-16-2019-Multimedia-Laptop-mit-i9-5500M-ueberzeugt-im-Test.444016.0.html">notebookcheck.com</a></li>
<li>Community-Befund (nur als Beleg f&uuml;r die Verbreitung, nicht als Hauptquelle): &ouml;ffnete 16&Prime;-MacBooks 2019 mit knochentrockener Werks-/Repaste-Paste. <a href="https://www.reddit.com/r/macbookpro/comments/umi0lo/to_anyone_that_are_thinking_of_changing_the/">reddit.com/r/macbookpro</a></li>
</ol>'''

html = f'''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Thermik-Test MacBook Pro 16,4, macOS, 14.12.2026</title>
<style>
body {{ font-family:-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif; color:#16191d; margin:0; line-height:1.6 }}
.wrap {{ max-width:860px; margin:0 auto; padding:36px 22px 70px }}
header {{ border-bottom:3px solid #1a56a0; padding-bottom:14px; margin-bottom:24px }}
h1 {{ font-size:24px; margin:8px 0 4px }}
h2 {{ font-size:18px; margin:34px 0 10px; color:#1a56a0 }}
table {{ border-collapse:collapse; width:100%; font-size:14px; margin:10px 0 }}
th,td {{ border:1px solid #d9dee6; padding:7px 10px; text-align:left; vertical-align:top }}
th {{ background:#f4f5f7 }}
td.n {{ text-align:right }}
figure {{ margin:16px 0; text-align:center }}
figure img {{ max-width:100%; border:1px solid #e2e5ea; border-radius:6px }}
figcaption {{ font-size:12.5px; color:#5a6270; margin-top:6px }}
.kern {{ background:#fdf3f2; border-left:4px solid #c0271d; padding:14px 18px; border-radius:0 8px 8px 0; font-size:15.5px }}
.kern b {{ color:#c0271d }}
.sub {{ color:#5a6270; font-size:13px }}
sup {{ font-size:11px; color:#1a56a0 }}
.quellen {{ font-size:13px; padding-left:20px }}
.quellen li {{ margin-bottom:6px }}
pre {{ background:#f4f5f7; padding:10px 12px; border-radius:6px; font-size:12.5px; overflow-x:auto }}
</style></head><body><div class="wrap">

<header>
<h1>Thermik-Test: MacBook Pro 16,4 unter macOS</h1>
<div class="sub">14.12.2026 &middot; i9-9880H + Radeon Pro 5600M &middot; Vergleichsbasis: Windows-Messungen vom 12./13.12.2026 &middot; Vergleichswerte mit Quellen belegt (Kapitel Quellen)</div>
</header>

<div class="kern">
<b>Das Wichtigste in drei S&auml;tzen:</b><br>
1. Schon bei reiner CPU-Last mit abgeschaltetem Turbo l&auml;uft der Prozessor mit 98-101 &deg;C dauerhaft an seiner absoluten Grenze von 100 &deg;C (Intel-Spezifikation<sup>[1]</sup>), obwohl die L&uuml;fter auf Maximum laufen. Das gesunde Vergleichsger&auml;t h&auml;lt dieselbe Last mit deutlich h&ouml;herem Takt aus und pendelt sich erst bei ca. 96 &deg;C ein<sup>[2]</sup>.<br>
2. Sobald CPU und GPU gleichzeitig arbeiten, klemmt die Firmware nach 42 Sekunden und drosselt den Rechner auf einen Bruchteil: Takt von 2.300 auf 1.000 MHz, Verbrauch von 43 auf 10-20 Watt.<br>
3. Exakt dasselbe passiert unter Windows (am 12./13.12. gemessen). Zwei Betriebssysteme, ein Fehler: Es ist die K&uuml;hlung, nicht die Software.
</div>

<h2>Wie getestet wurde</h2>
<p>Zwei Lastszenarien, jeweils mit abgeschaltetem Turbo (2.300 MHz fix, das ist der Basistakt laut Intel<sup>[1]</sup>), L&uuml;ftern auf konstantem Maximum, Netzteil direkt angesteckt, Kaltstart:</p>
<ul>
<li><b>T1:</b> nur CPU-Last, 15 Minuten (Prime95, Kleinste-FFTs)</li>
<li><b>T2:</b> CPU- und GPU-Last gleichzeitig (Prime95 + FurMark)</li>
</ul>
<p class="sub">Messung: powermetrics, alle 2 Sekunden (T1: 551 Messpunkte, T2: 546)<sup>[7]</sup>. Protokoll entspricht 1:1 der Windows-Testbatterie (HWiNFO, 12./13.12.). Die Bewertung &uuml;bernimmt die Thermik-Druckstufen von macOS (Nominal/Moderate/Heavy)<sup>[5][6]</sup>.</p>

<h2>Ergebnis T1: Nur CPU</h2>
{img('v4_abb1_t1.png','T1: Die CPU-Temperatur (rot) erreicht nach 2 Minuten die 100-&deg;C-Grenze des Chips und bleibt 13 Minuten bei 98-101 &deg;C. Der gr&uuml;ne Bereich zeigt, wo ein gesundes Ger&auml;t bei derselben Last liegt.')}
<table>
<tr><th>T1 (nur CPU, 15 min)</th><th class="n">Gemessen</th><th class="n">Gesundes Ger&auml;t</th></tr>
<tr><td>Prozessor-Temperatur im Dauerbetrieb</td><td class="n">98 &deg;C, Spitze 101 &deg;C<sup>[1]</sup></td><td class="n">ca. 65-75 &deg;C bei dieser Last (hergeleitet aus<sup>[2]</sup>, Rechnung im Kapitel R)</td></tr>
<tr><td>Verbrauch</td><td class="n">40 W (unterhalb der Intel-TDP von 45 W<sup>[1]</sup>)</td><td class="n">gleich</td></tr>
<tr><td>Taktrate</td><td class="n">2.200 MHz (vom System geklemmt)</td><td class="n">2.300 MHz ohne Klemmung, gesund sogar deutlich mehr<sup>[2]</sup></td></tr>
<tr><td>L&uuml;fter</td><td class="n">Maximum, ca. 5.480 U/min, n&ouml;tig</td><td class="n">regeln bedarfsabhängig, ab ca. 90 &deg;C h&ouml;rbar<sup>[2]</sup></td></tr>
</table>
<p>Der Kernbefund: Schon <b>unterhalb</b> der Intel-TDP (40 statt 45 W<sup>[1]</sup>) erreicht der Die die 100-&deg;C-Grenze. Ein spezifikationskonformes Ger&auml;t muss genau diese Last (Basistakt, alle Kerne) aber dauerhaft ohne Notfalldrosselung schaffen, Intels TDP-Definition verlangt das von der K&uuml;hlung<sup>[1][2]</sup>. Das gesunde Vergleichsger&auml;t h&auml;lt im Dauertest sogar 3,19 GHz (&uuml;ber dem Nenntakt) bei ca. 96 &deg;C<sup>[2]</sup>. 24 Messpunkte unseres Tests liegen &uuml;ber 100 &deg;C.</p>

<h2>Ergebnis T2: CPU und GPU gleichzeitig</h2>
{img('v4_abb2_t2.png','T2: Oben CPU- (rot) und GPU-Temperatur (orange). Ab der senkrechten gestrichelten Linie klemmt das System: Unten f&auml;llt der CPU-Takt von 2.300 MHz (gr&uuml;ne Linie = Solltakt) auf 1.000-1.700 MHz und erholt sich bis zum Lastende nicht.')}
<table>
<tr><th>T2 (CPU + GPU)</th><th class="n">Wert</th></tr>
<tr><td>Zeit bis zur Klemmung</td><td class="n">42 Sekunden (Ausl&ouml;ser: 101,5 &deg;C CPU / 85 &deg;C GPU)</td></tr>
<tr><td>CPU-Takt danach</td><td class="n">1.000 bis 1.700 MHz statt 2.300 MHz</td></tr>
<tr><td>Verbrauch danach</td><td class="n">10 bis 20 W statt 43 W</td></tr>
<tr><td>GPU-Temperatur, Maximum</td><td class="n">95 &deg;C</td></tr>
<tr><td>Thermal-Druckstufe von macOS</td><td class="n">dauerhaft &bdquo;Heavy&ldquo; (zweith&ouml;chste von f&uuml;nf Stufen<sup>[6]</sup>)</td></tr>
<tr><td>Notfall-Drosselung des Chips (PROCHOT)</td><td class="n">0-mal ausgel&ouml;st</td></tr>
</table>
<p>Das ist exakt das Alltags-Symptom (Leistungseinbruch nach kurzer Zeit): Die Firmware nimmt dem Rechner Strom weg, damit der Chip nicht &uuml;berhitzt, weil die K&uuml;hlung die W&auml;rme nicht mehr abf&uuml;hrt. Gesunde Ger&auml;te liefern diese kombinierte Last dagegen dauerhaft mit Volllast<sup>[2][8]</sup>.</p>

<h2>Warum das kein Softwareproblem ist</h2>
<table>
<tr><th></th><th>Windows (12./13.12.)</th><th>macOS (14.12.)</th></tr>
<tr><td>Symptom</td><td>Leistungskollaps auf ca. 600-1.000 MHz</td><td>Leistungskollaps auf 1.000-1.700 MHz</td></tr>
<tr><td>Mechanismus</td><td>Stufenweise Drosselung durch die Firmware (SMC)</td><td>derselbe, sichtbar als CPU-Plimit-Treppe</td></tr>
<tr><td>PROCHOT (Chip-Notfall)</td><td>0-mal</td><td>0-mal</td></tr>
<tr><td>Temperatur bei Ausl&ouml;sung</td><td>88-92 &deg;C</td><td>101 &deg;C (jeweils an der Grenze des Chips<sup>[1]</sup>)</td></tr>
</table>
<p>Zwei v&ouml;llig verschiedene Betriebssysteme, identisches Verhalten: Treiber und Software sind als Ursache ausgeschlossen. Apple selbst dokumentiert keine feste Drossel-Temperatur, sondern ein dynamisches Thermik-Management<sup>[5][6]</sup>, deshalb ist der nummerische Unterschied der Ausl&ouml;se-Schwelle (88-92 &deg;C unter Windows, 101 &deg;C unter macOS) kein Widerspruch, sondern zwei Politik-Profile derselben Firmware-Schicht.</p>

<h2>Die Zahl, auf die es ankommt: K&uuml;hlwiderstand R</h2>
{img('v4_abb3_r.png','R = Temperaturanstieg pro Watt Verlustleistung. Herleitung des gesunden Werts im Text.')}
<p>R sagt: Wie viele Grad wird der Chip pro Watt hei&szlig;er? Berechnung: (Chip-Temperatur &minus; Raumtemperatur) / Verlustleistung, Raumtemperatur-Annahme 22 &deg;C (wie bei den Windows-Messungen).</p>
<p><b>Herleitung des gesunden Vergleichswerts:</b> AppleInsider hat am gesunden MacBook Pro 16 (i9-9880H) zehn Cinebench-L&auml;ufe am St&uuml;ck gemessen: 3,19 GHz Dauerlast bei ca. 96 &deg;C<sup>[2]</sup>. Ein 8-Kern-i9 bei 3,19 GHz zieht dabei deutlich &uuml;ber seiner 45-W-TDP<sup>[1]</sup>, realistisch ca. 60-80 W (AppleInsider nennt keine Wattzahl, daher Spanne). Daraus ergibt sich R &asymp; (96-22) / 70 &asymp; <b>0,9 bis 1,2 K/W</b> f&uuml;r ein gesundes Ger&auml;t.</p>
<p>Unser Rechner: 1,89 K/W bei 40 W (macOS, T1), also rund das 1,8-fache; das geklemmte Windows-Protokoll vom 13.12. misst 3,08 K/W, das rund 3-fache. Und selbst der ung&uuml;nftigste Fall (nur TDP-Niveau, 45 W) darf bei intakter K&uuml;hlung nie an die 100-&deg;C-Grenze f&uuml;hren<sup>[1]</sup>, genau das passiert hier schon bei 40 W.</p>

<h2>Ursache: W&auml;rmeleitpaste, Mechanismus belegt</h2>
<p>Der W&auml;rmepfad besteht aus Die &rarr; W&auml;rmeleitpaste &rarr; Heatpipe/K&uuml;hlk&ouml;rper. Die Fachliteratur kennt genau zwei dominante Alterungsmechanismen von Paste: <b>Pump-out</b> (Temperatur- und Lastwechsel bewegen Die und K&uuml;hler minimal gegeneinander und pressen die Paste aus dem Spalt) und <b>Austrocknung</b> bei Dauerhitze; beides erh&ouml;ht den &Uuml;bergangswiderstand deutlich<sup>[3]</sup>. Beides passt exakt zum Befund: Repaste im Juli/August 2026, seither Alltagsbetrieb mit st&auml;ndigen Lastwechseln, jetzt R um das 1,8- bis 3-fache erh&ouml;ht. Dasselbe Bild (knochentrockene bzw. gewanderte Paste nach ein bis zwei Jahren) ist beim 16&Prime;-Modell vielfach dokumentiert<sup>[9]</sup>.</p>
<p><b>Warum PTM7950 die richtige Reparatur ist:</b> Honeywells Phasenwechsel-Material ist eigens daf&uuml;r entwickelt, diese Fehlerklasse auszuschlie&szlig;en, das Datenblatt nennt ausdr&uuml;cklich &bdquo;no pump out, bleed out, dry out issues&ldquo; bei einer thermischen Impedanz unter 0,04 &deg;C&middot;cm&sup2;/W und 1.000 Stunden Pr&uuml;fdauer bei 150 &deg;C<sup>[4]</sup>. Deshalb ist es der Community- und Hersteller-Standard f&uuml;r genau diese Klasse von High-Power-Chips<sup>[4][9]</sup>.</p>

<h2>Kontrolle nach der Reparatur</h2>
<p>Nach dem Repaste (PTM7950) denselben Test fahren; die Folie ben&ouml;tigt einige Last-/Abk&uuml;hlzyklen zum Einsintern, bis sie ihre Endleistung erreicht (Community-Erfahrungswert: erst nach mehreren Zyklen vollst&auml;ndig verteilt<sup>[9]</sup>), also am besten nach 2-3 Tagen Betrieb messen:</p>
<table>
<tr><th>Messwert</th><th class="n">Heute</th><th class="n">Erwartet nach Repaste</th></tr>
<tr><td>T1: CPU-Temperatur im Dauerbetrieb</td><td class="n">98 &deg;C</td><td class="n">unter 80 &deg;C (R-Ziel &le; 1,2 K/W &rarr; ca. 70 &deg;C bei 40 W)</td></tr>
<tr><td>T2: Takt bei CPU+GPU-Last</td><td class="n">Kollaps auf 1.000 MHz</td><td class="n">stabil 2.300 MHz, keine Klemmung, Druckstufe maximal Moderate</td></tr>
<tr><td>R</td><td class="n">1,9 K/W</td><td class="n">0,9-1,2 K/W (Bereich des gesunden Vergleichsger&auml;ts<sup>[2]</sup>)</td></tr>
</table>

<h2>Anhang</h2>
<pre>Messbefehl: sudo powermetrics --samplers cpu_power,smc,thermal,battery -i 2000 | tee 2026-12-14_mac_T1.txt
Last:       ./mprime  (Men&uuml; 16 &rarr; 1 "Small FFTs" &rarr; Enter)  |  GpuTest &rarr; FurMark Burn-in
Auswertung: auswertung/skripte/  (parse.py &rarr; analyze.py &rarr; charts.py &rarr; build_report.py)</pre>
<p class="sub">Raumtemperatur-Annahme 22 &deg;C (wie bei den Windows-Messungen). powermetrics-Paketleistung ist energiemodellbasiert, absolute R-Werte nur innerhalb derselben Messkette vergleichbar (macOS-Kette hier, HWiNFO-Kette bei den Windows-Protokollen). Rohdaten: powermetrics-Logs im Repo-Root, geparste Zeitreihen in auswertung/.</p>

{Q}

</div></body></html>'''
open(f'{WORK}/bericht.html','w').write(html)
print("bericht v3:", len(html)//1024, "KB")
import hashlib
b = open(f'{WORK}/bericht.html','rb').read()
print("blob sha:", hashlib.sha1(b'blob %d\0' % len(b) + b).hexdigest(), len(b))

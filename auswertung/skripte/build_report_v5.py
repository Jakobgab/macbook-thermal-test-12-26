# -*- coding: utf-8 -*-
import base64, hashlib, json

S = json.load(open('stats_v5.json'))
T1, T2 = S['T1'], S['T2']

def b64(f): return base64.b64encode(open(f, 'rb').read()).decode()

def img(fig, cap):
    return f'<figure><img src="data:image/png;base64,{b64(fig)}"><figcaption>{cap}</figcaption></figure>'

def d(x, n=2):
    return f'{x:.{n}f}'.replace('.', ',')

def rlast(v):
    if v is None:
        return 'n. a. (in den letzten 5 min durchgehend gedrosselt: keine Probe mit P &gt; 15 W und Takt &ge; 2.000 MHz)'
    return d(v, 3) + ' K/W'

def ascii_safe(s):
    return ''.join(c if ord(c) < 128 else f'&#{ord(c)};' for c in s)


cap1 = ('Abbildung 1: T1, Zeitreihen der gemessenen Größen. (a) CPU-Die-Temperatur mit TjMAX-Referenzlinie, '
        '(b) CPU-Takt mit Basistakt-Referenzlinie und Beginn der Plimit-Drosselung, (c) Paketleistung mit TDP-Referenzlinie. '
        'Gepunktete Senkrechte: Lastbeginn und Lastende; dazu Ereigniszeitpunkte (Plimit- bzw. Drosselbeginn). Rohdaten: 551 Proben, 2-s-Raster.')
cap2 = ('Abbildung 2: T2, Zeitreihen der gemessenen Größen. (a) CPU- und GPU-Die-Temperatur, (b) CPU-Takt mit Drosselbeginn, '
        '(c) Paketleistung. Senkrechte Linien in allen Panels: Lastbeginn, Lastende und Drosselbeginn nach ' + d(T2['clamp_after_s'], 0) + ' s. '
        'Rohdaten: 546 Proben, 2-s-Raster.')
cap3 = ('Abbildung 3: Abgeleiteter Wärmewiderstand R. Punkte: Median; dunkle Fehlerbalken: Interquartilsabstand (p25-p75); '
        'helle Balken: Sensitivität auf die angenommene Umgebungstemperatur T_amb = 18-26 \u00b0C. Graues Band mit gestrichelter Linie: '
        'Obergrenze aus der TDP-Definition, R_TDP = (TjMAX - T_amb)/TDP.')

html = f"""<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Thermik-Messung MacBook Pro 16 Zoll (2019), macOS, 14.12.2026</title>
<style>
body {{ font-family:-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif; color:#16191d; margin:0; line-height:1.6 }}
.wrap {{ max-width:880px; margin:0 auto; padding:36px 22px 70px }}
header {{ border-bottom:3px solid #1a56a0; padding-bottom:14px; margin-bottom:24px }}
h1 {{ font-size:23px; margin:8px 0 4px }}
h2 {{ font-size:17px; margin:34px 0 10px; color:#1a56a0; border-bottom:1px solid #d9dee6; padding-bottom:4px }}
h3 {{ font-size:14.5px; margin:20px 0 8px }}
table {{ border-collapse:collapse; width:100%; font-size:13.5px; margin:10px 0 }}
th,td {{ border:1px solid #d9dee6; padding:6px 9px; text-align:left; vertical-align:top }}
th {{ background:#f4f5f7 }}
td.n {{ text-align:right; font-variant-numeric:tabular-nums }}
figure {{ margin:18px 0; text-align:center }}
figure img {{ max-width:100%; border:1px solid #e2e5ea; border-radius:4px }}
figcaption {{ font-size:12.5px; color:#5a6270; margin-top:6px; text-align:left }}
.sub {{ color:#5a6270; font-size:13px }}
sup {{ font-size:11px; color:#1a56a0 }}
.quellen {{ font-size:13px; padding-left:20px }}
.quellen li {{ margin-bottom:6px }}
pre {{ background:#f4f5f7; padding:10px 12px; border-radius:6px; font-size:12.5px; overflow-x:auto }}
.tag {{ display:inline-block; font-size:11px; font-weight:600; padding:1px 7px; border-radius:8px; margin-right:5px; vertical-align:middle }}
.tag-m {{ background:#e3f0e3; color:#1e6b1e }} .tag-a {{ background:#fdeeda; color:#8a5a00 }} .tag-h {{ background:#e8eefb; color:#1a56a0 }}
.kasten {{ background:#f7f8fa; border:1px solid #d9dee6; border-radius:8px; padding:12px 16px; font-size:13.5px }}
</style></head><body><div class="wrap">

<header>
<h1>Thermik-Messung: MacBook Pro 16 Zoll (2019) unter macOS</h1>
<div class="sub">14.12.2026 &middot; Intel Core i9-9880H + AMD Radeon Pro 5600M &middot; Zwei Lastszenarien (T1, T2), gemessen mit powermetrics &middot; Rohdaten und Auswertung: <a href="https://github.com/Jakobgab/macbook-thermal-test-12-26">github.com/Jakobgab/macbook-thermal-test-12-26</a></div>
</header>

<p class="sub">Aufbau dieses Berichts: Abschnitt 3 enthält ausschließlich <b>gemessene Werte</b>. Abschnitt 4 enthält <b>abgeleitete Größen</b> mit expliziter Formel, allen Annahmen und deren Sensitivität. Abschnitt 8 enthält <b>Hypothesen</b>, die erst durch den Repaste-Test geprüft werden. Nichts wird stillschweigend angenommen.</p>

<h2>1. Fragestellung</h2>
<p>Zeigt das Gerät unter macOS dasselbe Drosselverhalten wie unter Windows (Messungen vom 12./13.12.2026)? Falls ja: Ist die Ursache die Software oder die Kühlung? Zur Einordnung werden nur dokumentierte Spezifikationswerte und direkt publizierte Messwerte eines Vergleichsgeräts herangezogen.</p>

<h2>2. Material und Methoden</h2>
<table>
<tr><th>Baustein</th><th>Festlegung</th></tr>
<tr><td>Gerät</td><td>MacBook Pro 16 Zoll (2019), i9-9880H (8 Kerne, Basistakt 2,30 GHz, TDP 45 W, TjMAX 100 &deg;C<sup>[1]</sup>), Radeon Pro 5600M</td></tr>
<tr><td>Betriebssystem</td><td>macOS, Test am 14.12.2026; zum Vergleich Windows-Messungen vom 12./13.12.2026 (andere Messkette, siehe Abschnitt 7)</td></tr>
<tr><td>Messung</td><td><code>sudo powermetrics --samplers cpu_power,smc,thermal,battery -i 2000</code>, Abtastrate 2 s<sup>[7]</sup>; ausgewertete Felder: CPU/GPU-Die-Temperatur, Paketleistung, CPU-Takt, Lüfterdrehzahl, CPU-Plimit, PROCHOT-Zähler, thermische Druckstufe<sup>[5][6]</sup></td></tr>
<tr><td>Konfiguration</td><td>Turbo deaktiviert, Takt auf 2.300 MHz begrenzt; Lüfter manuell auf Maximum; Netzteil direkt angeschlossen; Kaltstart</td></tr>
<tr><td>T1 ({d(T1['dur_min'], 1)} min)</td><td>Reine CPU-Last: Prime95, Small FFTs (letzte Version, Worker = Kerne)</td></tr>
<tr><td>T2 ({d(T2['dur_min'], 1)} min)</td><td>CPU + GPU gleichzeitig: Prime95 Small FFTs + FurMark Burn-in</td></tr>
<tr><td>Lastfenster (heuristisch)</td><td>Beginn/Ende der Last: erste/letzte Probe mit Paketleistung &gt; 8 W oder Cores Active &gt; 60 %. Schwelle so gewählt, dass das gedrosselte Plateau (9-16 W, 61-100 % Kerne) vollständig erfasst wird; Idle-Pegel liegt bei &le; 4,1 W und &le; 51 % Kernen</td></tr>
<tr><td>Drosselbeginn (heuristisch)</td><td>Erste Probe, ab der der CPU-Takt für mindestens 5 aufeinanderfolgende Proben &lt; 2.000 MHz bleibt</td></tr>
<tr><td>Wärmewiderstand R</td><td>Pro Probe: R = (T<sub>Die</sub> &minus; T<sub>amb</sub>) / P<sub>Paket</sub>, nur ungedrosselte Proben mit P &gt; 15 W. T<sub>amb</sub> wurde <b>nicht gemessen</b>, sondern zu 22 &deg;C angenommen (Wert der Windows-Messungen am selben Tag); Sensitivität siehe Abschnitt 4</td></tr>
</table>

<p class="sub"><b>Begriff:</b> „Drosselung" (engl. Throttling) = die Plattform senkt Takt und Leistungsbudget, damit Temperatur und Leistung innerhalb der Grenzen bleiben. Konkret hier: Power-Limit-Drosselung durch den SMC (sichtbar als CPU-Plimit und Druckstufe „Heavy"). Davon zu unterscheiden: PROCHOT, der Notfall-Throttle des Siliziums selbst bei TjMAX, in diesen Tests 0-mal ausgelöst.</p>

<h2>3. Messergebnisse (roh, direkt aus den Logs)</h2>

<h3>3.1 T1: reine CPU-Last</h3>
{img('v5_fig1_t1.png', cap1)}
<table>
<tr><th>Gemessene Größe (T1, Lastphase)</th><th class="n">Wert</th></tr>
<tr><td>Zeitraum der Last</td><td class="n">{T1['start']} bis {T1['end']} Uhr ({d(T1['dur_min'], 1)} min, {T1['n_load']} Proben)</td></tr>
<tr><td>CPU-Die-Temperatur, Median / Maximum</td><td class="n">{d(T1['T_die_med'], 2)} &deg;C / {d(T1['T_die_max'], 2)} &deg;C</td></tr>
<tr><td>Proben über TjMAX = 100 &deg;C</td><td class="n">{T1['n_over_TjMAX']} Stück</td></tr>
<tr><td>Zeit mit T &ge; 97 &deg;C</td><td class="n">{T1['min_ge_97']} min</td></tr>
<tr><td>Paketleistung, Median / Maximum</td><td class="n">{d(T1['P_med'], 2)} W / {d(T1['P_max'], 2)} W</td></tr>
<tr><td>CPU-Takt, Median / Minimum</td><td class="n">{d(T1['freq_med'], 0)} MHz / {d(T1['freq_min'], 0)} MHz (Begrenzung auf 2.300 MHz gesetzt)</td></tr>
<tr><td>CPU-Plimit aktiv ab / Stufen</td><td class="n">{T1['plimit_first']} Uhr / Werte {min(T1['plimit_vals'])} bis {max(T1['plimit_vals'])}</td></tr>
<tr><td>Lüfterdrehzahl, Median (Min-Max)</td><td class="n">{d(T1['fan_med'], 0)} U/min ({d(T1['fan_min'], 0)}-{d(T1['fan_max'], 0)})</td></tr>
<tr><td>GPU-Die-Temperatur, Maximum</td><td class="n">{d(T1['gpu_die_max'], 0)} &deg;C (GPU inaktiv)</td></tr>
<tr><td>PROCHOT-Ereignisse (gesamte Datei)</td><td class="n">{T1['prochot_total']}</td></tr>
<tr><td>Thermische Druckstufe, Lastphase</td><td class="n">Heavy {T1['pressure_counts']['Heavy']}/{T1['n_load']}, Moderate {T1['pressure_counts']['Moderate']}, Nominal {T1['pressure_counts']['Nominal']}<sup>[5][6]</sup></td></tr>
</table>

<h3>3.2 T2: CPU + GPU gleichzeitig</h3>
{img('v5_fig2_t2.png', cap2)}
<table>
<tr><th>Gemessene Größe (T2)</th><th class="n">Wert</th></tr>
<tr><td>Zeitraum der Last</td><td class="n">{T2['start']} bis {T2['end']} Uhr ({d(T2['dur_min'], 1)} min, {T2['n_load']} Proben)</td></tr>
<tr><td>Phase vor der Drosselung</td><td class="n">{d(T2['clamp_after_s'], 0)} s nach Lastbeginn ({T2['n_R']} Proben)</td></tr>
<tr><td>Auslösende Probe (letzte ungedrosselte)</td><td class="n">CPU {d(T2['trig_T'], 2)} &deg;C, GPU {d(T2['trig_gpuT'], 0)} &deg;C, Paket {d(T2['trig_P'], 2)} W, Takt {d(T2['trig_freq'], 0)} MHz</td></tr>
<tr><td>Drosselbeginn</td><td class="n">{T2['clamp_onset']} Uhr (Takt &lt; 2.000 MHz dauerhaft); Plimit-Treppe ab {T2['plimit_first']} Uhr bis Stufe {max(T2['plimit_vals'])}</td></tr>
<tr><td>CPU-Takt nach Drosselung bis Lastende, Median / Minimum</td><td class="n">{d(T2['freq_med_post'], 0)} MHz / {d(T2['freq_min_post'], 0)} MHz</td></tr>
<tr><td>Paketleistung nach Drosselung bis Lastende, Median / Minimum</td><td class="n">{d(T2['P_med_post'], 2)} W / {d(T2['P_min_post'], 0)} W (Minimum = letzte Lastprobe beim Abschalten)</td></tr>
<tr><td>CPU-Die-Temperatur, Maximum (Proben &gt; 100 &deg;C)</td><td class="n">{d(T2['T_die_max'], 2)} &deg;C ({T2['n_over_TjMAX']} Proben)</td></tr>
<tr><td>GPU-Die-Temperatur, Maximum</td><td class="n">{d(T2['gpu_die_max'], 0)} &deg;C</td></tr>
<tr><td>Lüfterdrehzahl, Median (Min-Max)</td><td class="n">{d(T2['fan_med'], 0)} U/min ({d(T2['fan_min'], 0)}-{d(T2['fan_max'], 0)})</td></tr>
<tr><td>PROCHOT-Ereignisse (gesamte Datei)</td><td class="n">{T2['prochot_total']}</td></tr>
<tr><td>Thermische Druckstufe, Lastphase</td><td class="n">Heavy {T2['pressure_counts']['Heavy']}/{T2['n_load']}, Moderate {T2['pressure_counts']['Moderate']}<sup>[5][6]</sup></td></tr>
</table>

<h2>4. Abgeleitete Größe: Wärmewiderstand R (mit allen Annahmen)</h2>
<p><span class="tag tag-a">ABGELEITET</span>Definition pro Messprobe: R = (T<sub>Die</sub> &minus; T<sub>amb</sub>) / P<sub>Paket</sub> [K/W]. Berechnet nur für <b>ungedrosselte</b> Proben (T1: alle {T1['n_R']} Lastproben; T2: nur die {T2['n_R']} Proben vor der Drosselung, da danach die Leistung künstlich gesenkt wird und R dort keine Kühleigenschaft mehr beschreibt). Proben mit P &le; 15 W ausgeschlossen.</p>
{img('v5_fig3_r.png', cap3)}
<table>
<tr><th>Größe</th><th class="n">T1 (n = {T1['n_R']})</th><th class="n">T2, vor Drosselung (n = {T2['n_R']})</th></tr>
<tr><td>R, Median (T<sub>amb</sub> = 22 &deg;C angenommen)</td><td class="n">{d(T1['R_pre_med'], 3)} K/W</td><td class="n">{d(T2['R_pre_med'], 3)} K/W</td></tr>
<tr><td>R, Interquartilsabstand (p25-p75)</td><td class="n">{d(T1['R_pre_p25'], 3)} - {d(T1['R_pre_p75'], 3)} K/W</td><td class="n">{d(T2['R_pre_p25'], 3)} - {d(T2['R_pre_p75'], 3)} K/W</td></tr>
<tr><td>R, letzte 5 min der Last (Robustheit)</td><td class="n">{rlast(T1['R_last5_med'])}</td><td class="n">{rlast(T2['R_last5_med'])}</td></tr>
<tr><td>R bei T<sub>amb</sub> = 18 / 20 / 24 / 26 &deg;C</td><td class="n">{d(T1['R_vs_Tamb']['18'], 2)} / {d(T1['R_vs_Tamb']['20'], 2)} / {d(T1['R_vs_Tamb']['24'], 2)} / {d(T1['R_vs_Tamb']['26'], 2)} K/W</td><td class="n">{d(T2['R_vs_Tamb']['18'], 2)} / {d(T2['R_vs_Tamb']['20'], 2)} / {d(T2['R_vs_Tamb']['24'], 2)} / {d(T2['R_vs_Tamb']['26'], 2)} K/W</td></tr>
</table>
<p><b>Annahmen, explizit:</b> (i) T<sub>amb</sub> = 22 &deg;C (nicht gemessen; Band 18-26 &deg;C abgedeckt, siehe Sensitivität). (ii) Die powermetrics-Paketleistung ist energiemodellbasiert<sup>[7]</sup>; absolute R-Werte gelten nur innerhalb dieser Messkette. (iii) Pro Probe wird ein quasi-stationärer Zustand angenommen (2-s-Raster; Die-Thermik ist schneller als der 2-s-Takt, der Kühlkörper träger).</p>

<h2>5. Einordnung: Spezifikationsgrenze und externes Referenzgerät</h2>
<p><span class="tag tag-a">ABGELEITET</span><b>Spezifikationsgrenze (Intel<sup>[1]</sup>):</b> TDP = 45 W bedeutet, dass die Kühlung bei 45 W die Die-Temperatur unterhalb TjMAX = 100 &deg;C halten muss. Daraus folgt die Obergrenze R<sub>TDP</sub> = (100 &minus; T<sub>amb</sub>) / 45 W = <b>1,73 K/W bei T<sub>amb</sub> = 22 &deg;C</b> (Band 1,64-1,82 K/W für T<sub>amb</sub> 18-26 &deg;C). Folgerung: Bei R &le; 1,73 K/W wäre die Die-Temperatur bei der gemessenen Last von 40 W höchstens 22 + 1,73 &middot; 40 = <b>91,3 &deg;C</b>. Gemessen: Median 97,96 &deg;C. Der gemessene R-Wert (1,89 K/W, bzw. 1,79-1,99 K/W über das gesamte T<sub>amb</sub>-Band) liegt <b>in jedem Fall über</b> der TDP-Obergrenze (Abbildung 3).</p>
<p><span class="tag tag-m">EXTERN, DIREKT GEMESSEN</span><b>Referenzgerät (AppleInsider<sup>[2]</sup>, publizierte Messwerte, hier nur übernommen, nicht umgerechnet):</b> Am gesunden MacBook Pro 16 Zoll (2019) mit demselben i9-9880H hielt die CPU bei zehn aufeinanderfolgenden Cinebench-R20-Durchläufen dauerhaft <b>3,19 GHz</b> (über dem Basistakt) und pendelte sich bei ca. <b>96 &deg;C</b> ein; die Lüfter wurden ab ca. 90 &deg;C hörbar. Die damalige Paketleistung wird in der Quelle nicht angegeben, daher wird <b>kein R-Wert für das Referenzgerät abgeleitet</b>. Vergleich auf Basis der berichteten Werte: Das Referenzgerät hält eine höhere Taktrate (3,19 GHz) bei ca. 96 &deg;C; dieses Gerät erreicht bei niedrigerem Takt (Median 2.200 MHz gegenüber begrenzten 2.300 MHz) und 40 W Paketleistung bereits 98 &deg;C Median und 101 &deg;C Maximum.</p>
<p class="sub"><b>Gültigkeitsbereich des externen Vergleichs:</b> Der Referenzwert gilt nur für reine CPU-Last (Cinebench = CPU-only), genau wie unser T1. Für die kombinierte Last T2 (CPU+GPU) wird keine externe Referenz behauptet; der T2-Befund beruht auf den gemessenen Größen (Abschnitt 3), dem abgeleiteten R und der TDP-Grenze (Abschnitt 4) sowie dem qualitativen Cross-OS-Vergleich (Abschnitt 7).</p>

<h2>6. Zusammenfassung der Befunde</h2>
<ul>
<li><span class="tag tag-m">GEMESSEN</span> Unter reiner CPU-Last (40 W, unter TDP) liegt die Die-Temperatur 13 min bei 97-101 &deg;C, 24 Proben über TjMAX, Lüfter am Maximum (5.481 U/min).</li>
<li><span class="tag tag-m">GEMESSEN</span> Bei CPU+GPU greift die Drosselung nach 48 s (Auslöser: 101 &deg;C CPU-Die); danach Takt dauerhaft &lt; 2.000 MHz (Plateau 1.000 MHz), Paketleistung von {d(T2['P_max'], 1)} W auf 9-16 W (Median bis Lastende {d(T2['P_med_post'], 2)} W), Last insgesamt {d(T2['dur_min'], 1)} min (bis {T2['end']} Uhr).</li>
<li><span class="tag tag-m">GEMESSEN</span> PROCHOT wurde in keinem Test ausgelöst (0); die Drosselung läuft ausschließlich über die Plattformschicht (SMC-Plimit, Druckstufe Heavy).</li>
<li><span class="tag tag-a">ABGELEITET</span> R = 1,89 K/W (IQR 1,77-1,93) liegt oberhalb der TDP-Obergrenze von 1,73 K/W, robust für jede Raumtemperatur von 18-26 &deg;C.</li>
</ul>

<h2>7. Cross-OS-Vergleich (qualitativ)</h2>
<p><span class="tag tag-m">GEMESSEN</span> Windows-Messungen vom 12./13.12.2026 (HWiNFO, separate Messkette): dasselbe Symptom, Taktkollaps auf ca. 600-1.000 MHz, Auslöser bei 88-92 &deg;C, ebenfalls 0 PROCHOT. Zwei Betriebssysteme, gleiche Firmware-Reaktion. <b>Einschränkung:</b> Die Windows-Werte stammen aus einer anderen Messkette (HWiNFO statt powermetrics); beide Paketleistungen sind modellbasiert. Deshalb wird hier <b>nur qualitativ</b> verglichen (Symptom ja/nein, Mechanismus, PROCHOT), nicht quantitativ (keine R-Werte gemischt).</p>

<h2>8. Hypothesen zur Ursache</h2>
<p><span class="tag tag-h">HYPOTHESE</span> Diese Aussagen sind nicht gemessen, sondern Schlussfolgerungen und werden durch den Repaste-Test geprüft:</p>
<table>
<tr><th>Hypothese</th><th>Stützung</th><th>Was sie erklärt</th></tr>
<tr><td><b>H1: Degradiertes Wärmeleitinterface</b> (Pump-out / Austrocknung der Paste nach dem Repaste ca. Juli/August 2026)</td><td>Fachliteratur: Temperatur-/Power-Zyklen pressen Paste aus dem Spalt, Dauerhitze trocknet sie aus, beides erhöht den Uebergangswiderstand<sup>[3]</sup>.Community-Befunde an aufgefangenen 16-Zoll-Geräten<sup>[9]</sup> (nur Verbreitung, kein Beweis).</td><td>R oberhalb der TDP-Grenze bei voller Lüfterleistung; identisches Verhalten unter zwei Betriebssystemen</td></tr>
<tr><td>H2: Verringerter Anpressdruck / Sitz des Kühlkörpers</td><td>Würde R ebenfalls erhöhen; aus der Ferne nicht ausschließbar</td><td>gleiches Bild wie H1</td></tr>
<tr><td>H3: Lüfter/Luftweg-Problem</td><td>Wenig wahrscheinlich: Lüfter liefen am Maximum (5.339-5.550 U/min), Drehzahl also vorhanden; ein Software-Fehler der Lüftersteuerung wäre möglich, aber die Drehzahl wurde gemessen</td><td>wäre durch R-Anstieg ohne Paste-Wechsel erklärbar</td></tr>
</table>
<p>PROCHOT = 0 in allen Tests spricht dafür, dass der Silizium-Notfallmechanismus nicht greifen musste; die Drosselung erfolgt kontrolliert auf Plattformebene, weil die Wärme nicht abgeführt wird. Ein Defekt des Chips selbst ist damit unwahrscheinlich.</p>

<h2>9. Vorhersagen für den Repaste-Test (falsifizierbar)</h2>
<p>gleiche Messung (gleiches Protokoll, 2-s-Raster, Takt fix 2.300 MHz, Lüfter max.), innerhalb von 2-3 Tagen nach dem Repaste (Burn-in-Zyklen der neuen Paste):</p>
<table>
<tr><th>Nr.</th><th>Vorhersage</th><th>Falsifiziert wenn</th></tr>
<tr><td>P1</td><td>T1: Die-Temperatur bei 40 W &le; 91 &deg;C, d. h. R &le; 1,73 K/W (robust für T<sub>amb</sub> 18-26 &deg;C)</td><td>R bleibt &gt; 1,73 K/W</td></tr>
<tr><td>P2</td><td>T2: keine Drosselung innerhalb von 5 min, Druckstufe höchstens Moderate</td><td>Plimit greift wieder</td></tr>
<tr><td>P3</td><td>PROCHOT bleibt 0, T1-Dauertemperatur deutlich unter TjMAX</td><td>PROCHOT &gt; 0 oder T &gt; 100 &deg;C dauerhaft</td></tr>
</table>

<h2>10. Limitationen</h2>
<ul>
<li>T<sub>amb</sub> wurde nicht gemessen (Annahme 22 &deg;C, Sensitivität in Abschnitt 4 gezeigt; bei künftigem Test mit Thermometer erfassen).</li>
<li>Paketleistung von powermetrics ist energiemodellbasiert; absolute R-Werte nur innerhalb derselben Messkette vergleichbar.</li>
<li>n = 1 Gerät, je Szenario ein Lauf (keine Replikate); 2-s-Abtastrate; Lastfenster und Drosselbeginn sind dokumentierte Heuristiken.</li>
<li>Cross-OS-Vergleich nur qualitativ (verschiedene Messketten).</li>
<li>Der externe Referenzwert (AppleInsider) deckt nur reine CPU-Last ab; für kombinierte CPU+GPU-Last (T2) existiert keine publizierte Referenz für dieses Modell.</li>
<li>R ist ein Die-zu-Umgebungs-Widerstand auf 2-s-Probenbasis; der langsamere Kühlkörper-Anteil ist in der Dynamik der Zeitreihen sichtbar, nicht in R.</li>
</ul>

<h2>11. Quellen</h2>
<ol class="quellen">
<li>Intel ARK, Datenblatt Core i9-9880H: Basistakt 2,30 GHz, TDP 45 W, Tjunction 100 &deg;C. <a href="https://www.intel.de/content/www/de/de/products/sku/192987/intel-core-i99880h-processor-16m-cache-up-to-4-80-ghz/specifications.html">intel.de</a></li>
<li>AppleInsider, "Putting the 16-inch MacBook Pro's thermal management to the test" (Nov. 2019): gesundes Gerät (i9-9880H), zehn Cinebench-R20-Läufe, dauerhaft 3,19 GHz bei ca. 96 &deg;C, Lüfter ab ca. 90 &deg;C hörbar. <a href="https://appleinsider.com/articles/19/11/20/putting-the-16-inch-macbook-pros-thermal-management-to-the-test">appleinsider.com</a></li>
<li>Electronics Cooling, "Reliability Testing of Thermal Greases" (2007): Pump-out und Austrocknung erhöhen den Uebergangswiderstand. <a href="https://www.electronics-cooling.com/2007/11/reliability-testing-of-thermal-greases/">electronics-cooling.com</a></li>
<li>Honeywell/Solstice, Datenblatt PTM7950 (Phase-Change-Material): "no pump out, bleed out, dry out issues", <a href="https://prod-edam.solstice.com/content/dam/honeywell-edam/pmt/oneam/en-us/electronic-materials/thermal-interface-materials/documents/100600-esm-tds-ptm7950-pcm-ltr-en.pdf">solstice.com (PDF)</a></li>
<li>Apple, Energy Efficiency Guide for Mac Apps: thermische Zustände, abfragbar über ProcessInfo.thermalState. <a href="https://developer.apple.com/library/archive/documentation/Performance/Conceptual/power_efficiency_guidelines_osx/RespondToThermalStateChanges.html">developer.apple.com</a></li>
<li>CoreGuard, "Is my Mac thermal throttling?": die fünf powermetrics-Druckstufen (Nominal, Moderate, Heavy, Trapping, Sleeping). <a href="https://coreguard.app/insights/is-my-mac-thermal-throttling/">coreguard.app</a></li>
<li>man powermetrics (macOS): Sampler cpu_power, smc, thermal; Intervall -i. <a href="https://manp.gs/mac/1/powermetrics">manp.gs</a></li>
<li>Notebookcheck, Test MacBook Pro 16 2019: überarbeitete Kühlung hält den i9 länger auf hohen Takten. <a href="https://www.notebookcheck.com/Apple-MacBook-Pro-16-2019-Multimedia-Laptop-mit-i9-5500M-überzeugt-im-Test.444016.0.html">notebookcheck.com</a></li>
<li>Community-Befund (Beleg für die Verbreitung, nicht als Beweis): aufgefangene 16-Zoll-MacBooks 2019 mit trockener Paste. <a href="https://www.reddit.com/r/macbookpro/comments/umi0lo/to_anyone_that_are_thinking_of_changing_the/">reddit.com/r/macbookpro</a></li>
</ol>

<h2>Anhang: Reproduktion</h2>
<pre>Messung:  sudo powermetrics --samplers cpu_power,smc,thermal,battery -i 2000 | tee 2026-12-14_mac_T1.txt
Last:     ./mprime (Small FFTs)  bzw.  + GpuTest FurMark Burn-in
Auswertung (Repo auswertung/skripte/):  parse.py -> analyze_v5.py (stats_v5.json) -> charts_v5.py (Abb. 1-3) -> build_report_v5.py (dieser Bericht)</pre>
<p class="sub">Rohdaten: powermetrics-Logs im Repo-Root, geparste Zeitreihen als CSV in auswertung/. Grafiken: 300 dpi, farbenblind-sichere Palette (Okabe-Ito), Panels (a)-(c), Dezimalkomma.</p>

</div></body></html>"""

html = ascii_safe(html)
open('bericht.html', 'w', encoding='ascii').write(html)
b = open('bericht.html', 'rb').read()
print('bericht v5:', len(b), 'Bytes (rein ASCII)')
print('blob sha:', hashlib.sha1(b'blob %d\0' % len(b) + b).hexdigest(), len(b))

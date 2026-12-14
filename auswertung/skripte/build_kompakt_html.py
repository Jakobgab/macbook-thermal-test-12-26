# -*- coding: utf-8 -*-
import base64, hashlib

def b64(f): return base64.b64encode(open(f, 'rb').read()).decode()
def ascii_safe(s): return ''.join(c if ord(c) < 128 else f'&#{ord(c)};' for c in s)
def img(fig, cap):
    return f'<figure><img src="data:image/png;base64,{b64(fig)}"><figcaption>{cap}</figcaption></figure>'

html = f"""<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Thermik-Test MacBook Pro 16 Zoll (2019), 14.12.2026, Kompaktfassung</title>
<style>
body {{ font-family:-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif; color:#16191d; margin:0; line-height:1.55 }}
.wrap {{ max-width:880px; margin:0 auto; padding:28px 22px 50px }}
header {{ border-bottom:2px solid #1a56a0; padding-bottom:10px; margin-bottom:8px }}
h1 {{ font-size:20px; margin:6px 0 4px }}
.kern {{ font-size:14.5px; background:#f7f8fa; border:1px solid #d9dee6; border-radius:8px; padding:10px 14px; margin:14px 0 6px }}
figure {{ margin:22px 0 }}
figure img {{ max-width:100%; border:1px solid #e2e5ea; border-radius:4px }}
figcaption {{ font-size:13px; color:#3c434e; margin-top:8px }}
footer {{ margin-top:26px; font-size:12px; color:#8a919c; border-top:1px solid #e2e5ea; padding-top:8px }}
</style></head><body><div class="wrap">

<header>
<h1>Thermik-Test MacBook Pro 16 Zoll (2019), macOS, 14.12.2026</h1>
<div style="font-size:13px;color:#5a6270">i9-9880H + Radeon Pro 5600M &middot; Kompaktfassung: nur die drei Grafiken mit kurzer Einordnung &middot; Vollbericht mit Methodik, Rohdaten und Quellen: <a href="bericht.html">bericht.html</a> (gleicher Ordner)</div>
</header>

<div class="kern"><b>Kernaussage:</b> Schon bei reiner CPU-Last unterhalb der TDP erreicht die CPU ihre Grenze von 100&nbsp;&deg;C (TjMAX); bei CPU+GPU gleichzeitig drosselt das System nach 48&nbsp;s dauerhaft unter 2.000&nbsp;MHz (Plateau 1.000&nbsp;MHz). Der abgeleitete Wärmewiderstand liegt oberhalb der TDP-Obergrenze. PROCHOT wurde nie ausgel&ouml;st; unter Windows (12./13.12.) das identische Verhalten.</div>

{img('v5_fig1_t1.png', '<b>Abbildung 1, T1 (reine CPU-Last, Prime95 Small FFTs, Takt fix 2.300 MHz, Lüfter max.):</b> (a) Die-Temperatur mit TjMAX-Linie, (b) CPU-Takt mit Basistakt-Linie, (c) Paketleistung mit TDP-Linie. Gemessen: 13,0 min bei 97-101 &deg;C (Median 97,96 &deg;C, Max 101,07 &deg;C), 24 Messpunkte über 100 &deg;C, bei 40,17 W Paketleistung (unter TDP 45 W). Plimit-Drosselung ab Minute 5 (10:50:03). GPU inaktiv (35 &deg;C).')}

{img('v5_fig2_t2.png', '<b>Abbildung 2, T2 (CPU+GPU gleichzeitig, Prime95 + FurMark), Last 15,8 min (11:15:12-11:31:01 Uhr):</b> (a) CPU- und GPU-Die-Temperatur, (b) CPU-Takt, (c) Paketleistung. Drosselbeginn nach 48 s (Auslöser: 101,03 &deg;C CPU-Die / 87 &deg;C GPU-Die / 36,87 W). Danach Takt dauerhaft &lt; 2.000 MHz (Plateau 1.000 MHz) statt 2.300 MHz, Leistung von 43,6 W auf 9-16 W (Median 11,7 W), GPU-Die max 95 &deg;C. PROCHOT 0-mal, Druckstufe dauerhaft Heavy.')}

{img('v5_fig3_r.png', '<b>Abbildung 3, abgeleiteter Wärmewiderstand R = (T<sub>Die</sub> &minus; T<sub>amb</sub>) / P<sub>Paket</sub></b>, nur ungedrosselte Phase (T<sub>amb</sub> = 22 &deg;C angenommen, Sensitivität als heller Balken für 18-26 &deg;C): gemessen 1,891 K/W (IQR 1,767-1,926; T2 vor Drosselung 1,624 K/W). Graues Band: Obergrenze aus der Intel-TDP-Definition R<sub>TDP</sub> = (TjMAX &minus; T<sub>amb</sub>)/TDP = 1,73 K/W. Der gemessene Wert liegt für jede Raumtemperatur von 18-26 &deg;C oberhalb dieser Grenze, d.&nbsp;h. die Kühlung unterschreitet die Spezifikationsanforderung.')}

<footer>Rohdaten und Reproduktion: <a href="https://github.com/Jakobgab/macbook-thermal-test-12-26">github.com/Jakobgab/macbook-thermal-test-12-26</a> (Logs im Repo-Root, Auswertung in diesem Ordner)</footer>

</div></body></html>"""

html = ascii_safe(html)
open('bericht_kompakt.html', 'w', encoding='ascii').write(html)
b = open('bericht_kompakt.html', 'rb').read()
print('bericht_kompakt.html:', len(b), 'Bytes ASCII')
print('blob sha:', hashlib.sha1(b'blob %d\0' % len(b) + b).hexdigest())

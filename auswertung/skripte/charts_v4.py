import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from datetime import datetime

WORK='/home/user/tool-results/data-analysis/mac-thermal'
D = json.load(open(f'{WORK}/samples.json'))
def T(r): return datetime.fromisoformat(r['ts'])

RED='#c0271d'; ORANGE='#e07b00'; BLUE='#1a56a0'; GREEN='#1d7a3e'; GRAY='#999999'
plt.rcParams.update({'font.size':12,'axes.grid':True,'grid.alpha':0.25,'grid.linestyle':'-',
                     'figure.facecolor':'white','axes.titlesize':13,'axes.labelsize':12})

r1, r2 = D['T1'], D['T2']

def load_start(rows):
    for r in rows:
        if r.get('cores_act',0) > 90 or r.get('pkg_power',0) > 20: return r
    return rows[0]

def rel_min(rows, ref, r): return (T(r)-T(ref)).total_seconds()/60

# ============ ABB 1: nur T1, eine Kurve ============
ls1 = load_start(r1)
x1 = [rel_min(r1, ls1, r) for r in r1]
y1 = [r['cpu_die'] for r in r1]
fig, ax = plt.subplots(figsize=(9.6, 4.9))
ax.axhspan(65, 75, color=GREEN, alpha=0.18)
ax.text(17.2, 69.6, 'gesundes Gerät:\nca. 65-75 °C', fontsize=11, color=GREEN, ha='right', va='center')
ax.axhline(100, color='k', ls='--', lw=1.4)
ax.text(0.4, 101.2, '100 °C = Chip-Grenze (Intel-Spezifikation)', fontsize=10.5, va='bottom')
ax.plot(x1, y1, color=RED, lw=2.2)
ax.annotate('13 Minuten Dauerlast:\n98-101 °C', xy=(8, 98.5), xytext=(6.2, 55),
            fontsize=11, color=RED, ha='left', arrowprops=dict(arrowstyle='-|>', color=RED, lw=1.4))
end1 = max(x for x, y in zip(x1, y1) if y > 60)
ax.set_xlim(-0.3, 17.5); ax.set_ylim(30, 112)
ax.set_xlabel('Minuten seit Lastbeginn'); ax.set_ylabel('CPU-Temperatur (°C)')
ax.set_title('T1 (nur CPU): Der Chip läuft an seiner Grenze, statt im grünen Bereich zu bleiben', pad=14)
fig.tight_layout(); fig.savefig(f'{WORK}/v4_abb1_t1.png', dpi=110); plt.close(fig)

# ============ ABB 2: nur T2, zwei uebereinanderliegende Panels ============
ls2 = load_start(r2)
x2 = [rel_min(r2, ls2, r) for r in r2]
clamp_min = (datetime.fromisoformat('2026-12-14T11:15:54')-T(ls2)).total_seconds()/60
end2 = max(x for x, r in zip(x2, r2) if r['cpu_die'] > 60)
fig, (axT, axF) = plt.subplots(2, 1, figsize=(9.6, 7.0), sharex=True,
                               gridspec_kw={'height_ratios':[1,1]})
# Panel 1: Temperaturen
axT.axhline(100, color='k', ls='--', lw=1.2)
axT.text(0.15, 101.2, '100 °C = Chip-Grenze', fontsize=10, va='bottom')
axT.plot(x2, [r['cpu_die'] for r in r2], color=RED, lw=2.2)
axT.plot(x2, [r['gpu_die'] for r in r2], color=ORANGE, lw=2.2)
axT.text(end2+0.25, 88, 'CPU', color=RED, fontsize=11, va='center', fontweight='bold')
axT.text(end2+0.25, 74, 'GPU', color=ORANGE, fontsize=11, va='center', fontweight='bold')
axT.set_ylabel('Temperatur (°C)'); axT.set_ylim(30, 112)
axT.set_title('T2 (CPU + GPU): Temperatur oben, CPU-Takt unten', pad=14)
for ax in (axT, axF):
    ax.axvline(clamp_min, color='k', ls=':', lw=1.6)
    ax.axvspan(clamp_min, end2, color=GRAY, alpha=0.12)
axT.text(clamp_min+0.25, 42, 'Klemmung\nbeginnt', fontsize=10, va='bottom')
# Panel 2: Takt
axF.axhline(2300, color=GREEN, ls='--', lw=1.4)
axF.text(0.15, 2345, 'Solltakt 2.300 MHz', fontsize=10, color=GREEN, va='bottom')
axF.plot(x2, [r['cpu_freq'] for r in r2], color=BLUE, lw=2.2)
axF.text(clamp_min+0.4, 350, 'geklemmt:\n1.000-1.700 MHz', fontsize=10, color=BLUE, va='bottom')
axF.set_ylabel('CPU-Takt (MHz)'); axF.set_xlabel('Minuten seit Lastbeginn')
axF.set_ylim(0, 2600)
fig.tight_layout(); fig.savefig(f'{WORK}/v4_abb2_t2.png', dpi=110); plt.close(fig)

# ============ ABB 3: R-Vergleich (unveraert aeussere Form) ============
labels = ['Gesund\n(hergeleitet)','Dieses MacBook\nmacOS, 14.12.','Windows-Protokoll\n13.12.']
vals = [1.0, 1.89, 3.08]
err = [0.15, 0, 0]
cols = [GREEN, BLUE, GRAY]
fig, ax = plt.subplots(figsize=(7.4, 4.5))
bars = ax.bar(labels, vals, yerr=err, color=cols, capsize=6, width=0.55)
for bar, v in zip(bars, vals):
    ax.text(bar.get_x()+bar.get_width()/2, v+0.25, f'{v:.2f}'.replace('.', ','),
            ha='center', fontsize=12, fontweight='bold')
ax.set_ylabel('Kühlwiderstand R (K/W)\nniedriger = besser')
ax.set_title('Je schlechter die Kühlung, desto höher der Wert', pad=14)
ax.set_ylim(0, 3.7)
fig.tight_layout(); fig.savefig(f'{WORK}/v4_abb3_r.png', dpi=110); plt.close(fig)
print("v4-Grafiken fertig")

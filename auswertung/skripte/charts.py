import json, csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from datetime import datetime

WORK='/home/user/tool-results/data-analysis/mac-thermal'
D = json.load(open(f'{WORK}/samples.json'))
def T(r): return datetime.fromisoformat(r['ts'])
def mins(rows): return [(T(r)-T(rows[0])).total_seconds()/60 for r in rows]

BLUE='#1a56a0'; RED='#c0271d'; GREEN='#1d7a3e'; ORANGE='#d97a00'; GRAY='#666666'
plt.rcParams.update({'font.size':10,'axes.grid':True,'grid.alpha':0.3,'figure.facecolor':'white'})

# ---------- Fig 1: T1 Verlauf ----------
r1 = D['T1']; m1 = mins(r1)
fig, ax = plt.subplots(figsize=(10,4.6))
ax.plot(m1,[r['cpu_die'] for r in r1], color=RED, lw=1.4, label='CPU-Die-Temperatur')
ax.axhline(100, color='k', ls='--', lw=0.8, alpha=0.6); ax.text(0.2,100.8,'TjMAX 100 °C',fontsize=8,color='k',alpha=0.7)
ax.axhline(72, color=GREEN, ls='--', lw=0.8, alpha=0.7); ax.text(0.2,72.8,'Abnahmeziel Repaste: 72 °C',fontsize=8,color=GREEN)
t_smc = (T([r for r in r1 if r.get('cpu_plim',0)>0][0])-T(r1[0])).total_seconds()/60
ax.axvline(t_smc, color=GRAY, ls=':', lw=1); ax.text(t_smc+0.3, 55, 'SMC-Eingriff\n10:50:03 (Plimit)', fontsize=8, color=GRAY)
ax.set_xlabel('Zeit seit Logging-Start (min)'); ax.set_ylabel('Temperatur (°C)')
ax.set_ylim(30,110); ax.set_title('T1: CPU-only (Prime95 Small FFTs, Turbo aus, Lüfter max) - 16,5 min Volllast', fontsize=11)
ax2 = ax.twinx(); ax2.grid(False)
ax2.plot(m1,[r['pkg_power'] for r in r1], color=BLUE, lw=1.2, alpha=0.85, label='Package-Leistung')
ax2.plot(m1,[r['cpu_freq']/100 for r in r1], color=ORANGE, lw=1.0, alpha=0.8, label='CPU-Takt / 100 (MHz→°C-Skala geteilt)')
ax2.set_ylabel('Leistung (W)  /  Takt/100 (MHz)', color=BLUE)
h1,l1 = ax.get_legend_handles_labels(); h2,l2 = ax2.get_legend_handles_labels()
ax.legend(h1+h2, l1+l2, loc='center right', fontsize=8, framealpha=0.9)
fig.tight_layout(); fig.savefig(f'{WORK}/fig1_t1_verlauf.png', dpi=110); plt.close(fig)

# ---------- Fig 2: T2 Verlauf (2 Panels) ----------
r2 = D['T2']; m2 = mins(r2)
fig, (axA, axB) = plt.subplots(2,1, figsize=(10,6.4), sharex=True)
axA.plot(m2,[r['cpu_die'] for r in r2], color=RED, lw=1.4, label='CPU-Die')
axA.plot(m2,[r['gpu_die'] for r in r2], color=ORANGE, lw=1.4, label='GPU-Die (Radeon 5600M)')
axA.axhline(100, color='k', ls='--', lw=0.8, alpha=0.6); axA.text(0.2,100.7,'TjMAX 100 °C',fontsize=8,alpha=0.7)
ts_on = (datetime.fromisoformat('2026-12-14T11:15:54')-T(r2[0])).total_seconds()/60
axA.axvline(ts_on, color=GRAY, ls=':', lw=1); axA.text(ts_on+0.3, 45, 'Klemm-Beginn\n11:15:54', fontsize=8, color=GRAY)
axA.set_ylabel('Temperatur (°C)'); axA.set_ylim(30,110)
axA.set_title('T2: Kombo (Prime95 + FurMark, Turbo aus, Lüfter max)', fontsize=11)
axA.legend(loc='center right', fontsize=8)
axB.plot(m2,[r['pkg_power'] for r in r2], color=BLUE, lw=1.3, label='Package-Leistung')
axB.plot(m2,[r['cpu_freq']/100 for r in r2], color=GREEN, lw=1.2, label='CPU-Takt / 100')
axB.set_ylabel('W  /  MHz/100'); axB.set_xlabel('Zeit seit Logging-Start (min)')
axB.legend(loc='center right', fontsize=8)
fig.tight_layout(); fig.savefig(f'{WORK}/fig2_t2_verlauf.png', dpi=110); plt.close(fig)

# ---------- Fig 3: T2 Onset Zoom ----------
z = [r for r in r2 if '2026-12-14T11:15:10' <= r['ts'] <= '2026-12-14T11:17:10']
mz = [(T(r)-T(z[0])).total_seconds() for r in z]
fig, ax = plt.subplots(figsize=(10,4.6))
ax.plot(mz,[r['cpu_die'] for r in z], color=RED, lw=1.5, label='CPU-Die (°C)')
ax.plot(mz,[r['cpu_freq']/20 for r in z], color=GREEN, lw=1.3, label='CPU-Takt / 20 (MHz)')
ax.plot(mz,[r['pkg_power'] for r in z], color=BLUE, lw=1.3, label='Package-Leistung (W)')
ax.plot(mz,[r.get('cpu_plim',0)*2.5 for r in z], color=GRAY, lw=1.2, ls='-', label='SMC CPU-Plimit x2,5 (Skala)')
ax.axhline(100, color='k', ls='--', lw=0.8, alpha=0.5); ax.text(5,100.5,'TjMAX 100 °C',fontsize=8,alpha=0.7)
ax.axhline(2300/20, color=GREEN, ls=':', lw=0.7, alpha=0.5)
ax.set_xlabel('Sekunden ab 11:15:10'); ax.set_ylabel('°C  /  W  /  MHz/20  /  Plimit x2,5')
ax.set_title('T2 Klemm-Onset: 60 Sekunden von Volllast zum Kollaps (2-s-Auflösung)', fontsize=11)
ax.legend(loc='center right', fontsize=8)
fig.tight_layout(); fig.savefig(f'{WORK}/fig3_t2_onset.png', dpi=110); plt.close(fig)

# ---------- Fig 4: R-Vergleich ----------
labels = ['Gesund\n(Referenz)','Windows P4\n(12.12., HWiNFO)','Windows P5\n(13.12., HWiNFO)','macOS T1\nungeklemmt','macOS T2\ngeklemmt']
vals = [1.0, 2.15, 3.08, 1.89, 3.59]
err = [0.4, 0.05, 0.17, 0.08, 0.61]
cols = [GREEN, '#888888', '#888888', BLUE, BLUE]
fig, ax = plt.subplots(figsize=(8.6,4.4))
bars = ax.bar(labels, vals, yerr=err, color=cols, capsize=4, width=0.62)
ax.axhspan(0.6,1.2, color=GREEN, alpha=0.12)
ax.text(0.03, 1.28, 'gesunder Bereich 0,6-1,2 K/W', fontsize=8, color=GREEN, transform=ax.get_yaxis_transform())
for b,v in zip(bars,vals):
    ax.text(b.get_x()+b.get_width()/2, v+0.12, f'{v:.2f}'.replace('.',','), ha='center', fontsize=9)
ax.set_ylabel('Thermischer Widerstand R (K/W), Raum 22 °C')
ax.set_title('R-Vergleich: macOS-Batterie vs. Windows-Protokolle (P5: Median, p25-p75)', fontsize=11)
ax.set_ylim(0,4.4)
fig.tight_layout(); fig.savefig(f'{WORK}/fig4_r_vergleich.png', dpi=110); plt.close(fig)

# ---------- CSV-Export der geparsten Samples ----------
for name, key in (('T1','T1'), ('T2','T2')):
    rows = D[key]
    with open(f'{WORK}/2026-12-14_mac_{name}_samples.csv','w',newline='') as f:
        w = csv.writer(f)
        w.writerow(['zeit','cpu_die_c','gpu_die_c','package_w','cpu_freq_mhz','cores_active_pct','fan_rpm','cpu_plimit','gpu_plimit','prochots','thermal_pressure'])
        for r in rows:
            w.writerow([r['ts'][11:19], r['cpu_die'], r.get('gpu_die',''), round(r['pkg_power'],2), round(r['cpu_freq'],0), r.get('cores_act',''), round(r.get('fan',0),0), r.get('cpu_plim',0), r.get('gpu_plim',0), r.get('prochot',0), r.get('pressure','')])
print("OK, alle Grafiken + CSVs erzeugt")
import os
print([f for f in sorted(os.listdir(WORK)) if f.endswith(('.png','.csv'))])

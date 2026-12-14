# -*- coding: utf-8 -*-
import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from datetime import datetime

D = json.load(open('samples.json'))
S = json.load(open('stats_v5.json'))

plt.rcParams.update({
    'font.family': 'DejaVu Sans', 'font.size': 8.5,
    'axes.labelsize': 8.5, 'axes.linewidth': 0.8,
    'axes.grid': True, 'grid.color': '#d9d9d9', 'grid.linewidth': 0.5, 'grid.linestyle': '-',
    'xtick.labelsize': 8, 'ytick.labelsize': 8,
    'legend.frameon': False, 'legend.fontsize': 8,
    'figure.dpi': 300, 'savefig.dpi': 300, 'savefig.bbox': 'tight',
    'axes.spines.top': False, 'axes.spines.right': False,
})
def de(x, pos=None):
    return f'{x:.10g}'.replace('.', ',')
tick = FuncFormatter(de)

C_TEMP = '#D55E00'
C_GPU  = '#E69F00'
C_FREQ = '#0072B2'
C_POW  = '#009E73'
C_LINE = '#666666'

def T(r): return datetime.fromisoformat(r['ts'])

def prep(name):
    rows = D[name]
    # gleiches Lastfenster-Kriterium wie analyze_v5.py: P > 8 W oder Cores > 60 %
    idx = [i for i, r in enumerate(rows) if r.get('pkg_power', 0) > 8 or r.get('cores_act', 0) > 60]
    load0 = T(rows[idx[0]])
    x = [(T(r) - load0).total_seconds() / 60 for r in rows]
    # Lastende exakt aus dem Stats-Endzeitpunkt (nicht gerundete dur_min)
    tend = datetime.fromisoformat(rows[0]['ts'][:11] + S[name]['end'])
    xend = (tend - load0).total_seconds() / 60
    return rows, x, load0, xend, S[name]['dur_min']

def panel_label(ax, lab):
    ax.text(0.01, 0.97, lab, transform=ax.transAxes, va='top', ha='left', fontweight='bold', fontsize=9)

def ylim_padded(vals, ref_lo=None, floor=None):
    lo, hi = min(vals), max(vals)
    if ref_lo is not None:
        hi = max(hi, ref_lo)
    pad = 0.08 * (hi - lo)
    bottom = lo - pad
    if floor is not None:
        bottom = max(bottom, floor)
    return bottom, hi + pad

def fig_test(name, fname, suptitle):
    rows, x, load0, xend, dur = prep(name)
    temps = [r['cpu_die'] for r in rows] + ([r.get('gpu_die', 0) for r in rows] if name == 'T2' else [])
    freqs = [r['cpu_freq'] for r in rows]
    pows  = [r['pkg_power'] for r in rows]

    fig, axes = plt.subplots(3, 1, figsize=(6.7, 5.6), sharex=True)

    # (a) Temperaturen
    axes[0].plot(x, [r['cpu_die'] for r in rows], color=C_TEMP, lw=1.2, label='CPU-Die')
    if name == 'T2':
        axes[0].plot(x, [r.get('gpu_die', 0) for r in rows], color=C_GPU, lw=1.2, label='GPU-Die')
        axes[0].legend(loc='lower right')
    axes[0].axhline(100, color='#000000', ls='--', lw=0.9)
    axes[0].set_ylim(*ylim_padded(temps, ref_lo=100))
    axes[0].text(x[-1], 100 + 0.02 * (axes[0].get_ylim()[1] - 100), 'TjMAX = 100 °C [1]', fontsize=7.5, ha='right', va='bottom')
    axes[0].set_ylabel('Die-Temp. [°C]')
    panel_label(axes[0], '(a)')

    # (b) Takt
    axes[1].plot(x, freqs, color=C_FREQ, lw=1.2)
    axes[1].axhline(2300, color='#000000', ls='--', lw=0.9)
    axes[1].set_ylim(*ylim_padded(freqs, ref_lo=2300))
    axes[1].text(x[-1], 2300 + 0.02 * (axes[1].get_ylim()[1] - 2300), 'Basistakt 2.300 MHz [1]', fontsize=7.5, ha='right', va='bottom')
    axes[1].set_ylabel('CPU-Takt [MHz]')
    panel_label(axes[1], '(b)')

    # (c) Leistung
    axes[2].plot(x, pows, color=C_POW, lw=1.2)
    axes[2].axhline(45, color='#000000', ls='--', lw=0.9)
    axes[2].set_ylim(*ylim_padded(pows, ref_lo=45))  # leicht negative untere Achse = reines Padding
    axes[2].text(x[-1], 45 + 0.02 * (axes[2].get_ylim()[1] - 45), 'TDP 45 W [1]', fontsize=7.5, ha='right', va='bottom')
    axes[2].set_ylabel('Paketleistung [W]')
    axes[2].set_xlabel('Zeit seit Lastbeginn [min]')
    panel_label(axes[2], '(c)')

    # Senkrechte: Lastbeginn und Lastende in allen Panels (Lastende = letzte Probe mit P > 8 W oder Cores > 60 %)
    for ax in axes:
        ax.axvline(0, color=C_LINE, ls=':', lw=1.0)
        ax.axvline(xend, color=C_LINE, ls=':', lw=1.0)
        ax.xaxis.set_major_formatter(tick)
        ax.yaxis.set_major_formatter(tick)
    ytop = axes[0].get_ylim()[1]
    axes[0].text(0.15, ytop - 0.02 * (ytop - axes[0].get_ylim()[0]), 'Lastbeginn', fontsize=7.5, va='top', color='#444444')
    axes[0].text(xend + 0.15, ytop - 0.02 * (ytop - axes[0].get_ylim()[0]), 'Lastende', fontsize=7.5, va='top', color='#444444')

    if name == 'T2':
        oc = S['T2']['clamp_after_s'] / 60
        for ax in axes:
            ax.axvline(oc, color=C_LINE, ls='--', lw=0.9)
        axes[1].text(oc + 0.15, axes[1].get_ylim()[0] + 0.02 * (axes[1].get_ylim()[1] - axes[1].get_ylim()[0]),
                     'Drosselbeginn\n(Takt < 2.000 MHz)', fontsize=7.5, va='bottom', color='#444444')
    if name == 'T1':
        t_pl = datetime.fromisoformat(rows[0]['ts']).replace(
            hour=int(S['T1']['plimit_first'][:2]), minute=int(S['T1']['plimit_first'][3:5]), second=int(S['T1']['plimit_first'][6:8]))
        xpl = (t_pl - load0).total_seconds() / 60
        for ax in axes:
            ax.axvline(xpl, color='#999999', ls='-.', lw=0.8)
        axes[1].text(xpl + 0.15, axes[1].get_ylim()[0] + 0.02 * (axes[1].get_ylim()[1] - axes[1].get_ylim()[0]),
                     'Plimit aktiv\n(ab 10:50:03)', fontsize=7.5, va='bottom', color='#666666')

    fig.suptitle(suptitle, fontsize=9.5, fontweight='bold')
    fig.tight_layout(rect=[0, 0, 1, 0.96])
    fig.savefig(fname)
    plt.close(fig)
    print('geschrieben:', fname)

def dur_de(v): return f'{v:.1f}'.replace('.', ',')
fig_test('T1', 'v5_fig1_t1.png', f'T1: reine CPU-Last, {dur_de(S["T1"]["dur_min"])} min (Prime95 Small FFTs, Takt fixiert auf 2.300 MHz, Lüfter max.)')
fig_test('T2', 'v5_fig2_t2.png', f'T2: CPU + GPU gleichzeitig (Prime95 + FurMark), {dur_de(S["T2"]["dur_min"])} min')

# --- Abb 3: R mit Unsicherheit ---
fig, ax = plt.subplots(figsize=(6.7, 3.2))
cats = ['T1 (ungedrosselt)\nn = 493', 'T2 (vor Drosselung)\nn = 24']
med = [S['T1']['R_pre_med'], S['T2']['R_pre_med']]
p25 = [S['T1']['R_pre_p25'], S['T2']['R_pre_p25']]
p75 = [S['T1']['R_pre_p75'], S['T2']['R_pre_p75']]
r18 = [S['T1']['R_vs_Tamb']['18'], S['T2']['R_vs_Tamb']['18']]
r26 = [S['T1']['R_vs_Tamb']['26'], S['T2']['R_vs_Tamb']['26']]
xs = [0, 1]
ax.errorbar(xs, med, yerr=[[m - p for m, p in zip(med, p25)], [p - m for m, p in zip(med, p75)]],
            fmt='o', color=C_FREQ, ecolor=C_FREQ, capsize=4, lw=1.4, label='Median, Fehlerbalken = IQR (p25-p75)')
ax.errorbar(xs, med, yerr=[[m - r for m, r in zip(med, r26)], [r - m for m, r in zip(med, r18)]],
            fmt='none', ecolor='#9ecae1', elinewidth=6, capsize=6, alpha=0.6, label='Sensitivität T_amb = 18-26 °C (angenommen)')
b18 = (100 - 18) / 45
b26 = (100 - 26) / 45
ax.axhspan(b26, b18, color='#bbbbbb', alpha=0.35)
ax.axhline((100 - 22) / 45, color='#000000', ls='--', lw=0.9)
ax.text(1.42, (100 - 22) / 45 + 0.02, 'TDP-Obergrenze R = (TjMAX − T_amb)/TDP\n= 1,73 K/W bei T_amb = 22 °C, Band: T_amb 18-26 °C', fontsize=7.5, ha='right')
lo = min(r26 + p25) if False else min(min(r26), min(p25))
hi = max(max(r18), max(p75), b18)
ax.set_ylim(lo - 0.08 * (hi - lo), hi + 0.08 * (hi - lo))
ax.set_xticks(xs)
ax.set_xticklabels(cats)
ax.set_ylabel('R = (T_Die − T_amb) / P_Paket [K/W]')
ax.yaxis.set_major_formatter(tick)
ax.set_xlim(-0.5, 1.5)
ax.legend(loc='upper left')
ax.set_title('Gemessener Wärmewiderstand R, nur ungedrosselte Phase (T_amb = 22 °C angenommen)', fontsize=9.5, fontweight='bold')
fig.tight_layout()
fig.savefig('v5_fig3_r.png')
plt.close(fig)
print('geschrieben: v5_fig3_r.png')

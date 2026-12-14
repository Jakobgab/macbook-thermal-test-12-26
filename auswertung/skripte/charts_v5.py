import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from datetime import datetime

D = json.load(open('samples.json'))
S = json.load(open('stats_v5.json'))

# --- wissenschaftlicher Stil ---
plt.rcParams.update({
    'font.family': 'DejaVu Sans', 'font.size': 8.5,
    'axes.labelsize': 8.5, 'axes.linewidth': 0.8,
    'axes.grid': True, 'grid.color': '#d9d9d9', 'grid.linewidth': 0.5, 'grid.linestyle': '-',
    'xtick.labelsize': 8, 'ytick.labelsize': 8,
    'legend.frameon': False, 'legend.fontsize': 8,
    'figure.dpi': 300, 'savefig.dpi': 300, 'savefig.bbox': 'tight',
    'axes.spines.top': False, 'axes.spines.right': False,
})
def de(x, pos=None):  # Dezimalkomma
    s = f'{x:.10g}'
    return s.replace('.', ',')
plt.rcParams['axes.formatter.use_mathtext'] = False
tick = FuncFormatter(de)

C_TEMP = '#D55E00'   # vermillion
C_GPU  = '#E69F00'   # orange
C_FREQ = '#0072B2'   # blau
C_POW  = '#009E73'   # blaugruen
C_REF  = '#000000'

def T(r): return datetime.fromisoformat(r['ts'])
def prep(name):
    rows = D[name]
    t0 = T(rows[0])
    load0 = T(rows[[i for i,r in enumerate(rows) if r.get('cores_act',0)>90 or r.get('pkg_power',0)>20][0]])
    x = [(T(r)-load0).total_seconds()/60 for r in rows]
    return rows, x, load0

def panel_label(ax, lab):
    ax.text(0.01, 0.97, lab, transform=ax.transAxes, va='top', ha='left', fontweight='bold', fontsize=9)

def fig_test(name, fname, suptitle):
    rows, x, load0 = prep(name)
    fig, axes = plt.subplots(3, 1, figsize=(6.7, 5.4), sharex=True)
    axes[0].plot(x, [r['cpu_die'] for r in rows], color=C_TEMP, lw=1.2, label='CPU-Die')
    if name == 'T2':
        axes[0].plot(x, [r.get('gpu_die', 0) for r in rows], color=C_GPU, lw=1.2, label='GPU-Die')
        axes[0].legend(loc='lower right')
    axes[0].axhline(100, color=C_REF, ls='--', lw=0.9)
    axes[0].text(x[-1], 100.6, 'TjMAX = 100 °C [1]', fontsize=7.5, ha='right')
    axes[0].set_ylabel('Die-Temp. [°C]')
    axes[0].set_ylim(30, 112)
    panel_label(axes[0], '(a)')
    axes[1].plot(x, [r['cpu_freq'] for r in rows], color=C_FREQ, lw=1.2)
    axes[1].axhline(2300, color=C_REF, ls='--', lw=0.9)
    axes[1].text(x[-1], 2330, 'Basistakt 2.300 MHz [1]', fontsize=7.5, ha='right')
    axes[1].set_ylabel('CPU-Takt [MHz]')
    axes[1].set_ylim(1500, 2450)
    panel_label(axes[1], '(b)')
    axes[2].plot(x, [r['pkg_power'] for r in rows], color=C_POW, lw=1.2)
    axes[2].axhline(45, color=C_REF, ls='--', lw=0.9)
    axes[2].text(x[-1], 45.8, 'TDP 45 W [1]', fontsize=7.5, ha='right')
    axes[2].set_ylabel('Paketleistung [W]')
    axes[2].set_ylim(0, 50)
    axes[2].set_xlabel('Zeit seit Lastbeginn [min]')
    panel_label(axes[2], '(c)')
    for ax in axes:
        ax.axvline(0, color='#666666', ls=':', lw=0.9)
        ax.xaxis.set_major_formatter(tick); ax.yaxis.set_major_formatter(tick)
    axes[0].text(0.15, axes[0].get_ylim()[1], 'Lastbeginn', fontsize=7.5, va='top', color='#444444')
    if name == 'T2':
        oc = S['T2']['clamp_after_s']/60
        for ax in axes:
            ax.axvline(oc, color='#666666', ls='--', lw=0.9)
        axes[1].text(oc+0.15, axes[1].get_ylim()[0]+100, 'Drosselbeginn\n(Takt < 2.000 MHz)', fontsize=7.5, va='bottom', color='#444444')
    if name == 'T1':
        # Plimit-Beginn relativ zu Lastbeginn
        t_pl = datetime.fromisoformat(rows[0]['ts']).replace(hour=int(S['T1']['plimit_first'][:2]), minute=int(S['T1']['plimit_first'][3:5]), second=int(S['T1']['plimit_first'][6:8]))
        xpl = (t_pl - load0).total_seconds()/60
        for ax in axes:
            ax.axvline(xpl, color='#999999', ls='-.', lw=0.8)
        axes[1].text(xpl+0.15, axes[1].get_ylim()[0]+100, 'Plimit aktiv\n(ab 10:50:03)', fontsize=7.5, va='bottom', color='#666666')
    fig.suptitle(suptitle, fontsize=9.5, fontweight='bold')
    fig.tight_layout(rect=[0,0,1,0.96])
    fig.savefig(fname)
    plt.close(fig)
    print('geschrieben:', fname)

fig_test('T1', 'v5_fig1_t1.png', 'T1: reine CPU-Last, 15 min (Prime95 Small FFTs, Takt fixiert auf 2.300 MHz, Lüfter max.)')
fig_test('T2', 'v5_fig2_t2.png', 'T2: CPU + GPU gleichzeitig (Prime95 + FurMark), 5,8 min')

# --- Abb 3: R mit Unsicherheit ---
fig, ax = plt.subplots(figsize=(6.7, 3.2))
cats = ['T1 (ungedrosselt)\nn = 493', 'T2 (vor Drosselung)\nn = 24']
med = [S['T1']['R_pre_med'], S['T2']['R_pre_med']]
p25 = [S['T1']['R_pre_p25'], S['T2']['R_pre_p25']]
p75 = [S['T1']['R_pre_p75'], S['T2']['R_pre_p75']]
r18 = [S['T1']['R_vs_Tamb']['18'], S['T2']['R_vs_Tamb']['18']]
r26 = [S['T1']['R_vs_Tamb']['26'], S['T2']['R_vs_Tamb']['26']]
xs = [0, 1]
ax.errorbar(xs, med, yerr=[[m-p for m,p in zip(med,p25)], [p-m for m,p in zip(med,p75)]],
            fmt='o', color=C_FREQ, ecolor=C_FREQ, capsize=4, lw=1.4, label='Median, Fehlerbalken = IQR (p25-p75)')
ax.errorbar(xs, med, yerr=[[m-r for m,r in zip(med,r26)], [r-m for m,r in zip(med,r18)]],
            fmt='none', ecolor='#9ecae1', elinewidth=6, capsize=6, alpha=0.6, label='Sensitivität T_amb = 18-26 °C (angenommen)')
# TDP-Obergrenze als Band ueber Tamb 18-26
for tamb in (18, 26):
    pass
b18 = (100-18)/45; b26 = (100-26)/45
ax.axhspan(b26, b18, color='#bbbbbb', alpha=0.35)
ax.axhline((100-22)/45, color=C_REF, ls='--', lw=0.9)
ax.text(1.42, (100-22)/45+0.02, 'TDP-Obergrenze R = (TjMAX − T_amb)/TDP\n= 1,73 K/W bei T_amb = 22 °C, Band: T_amb 18-26 °C', fontsize=7.5, ha='right')
ax.set_xticks(xs); ax.set_xticklabels(cats)
ax.set_ylabel('R = (T_Die − T_amb) / P_Paket [K/W]')
ax.yaxis.set_major_formatter(tick)
ax.set_xlim(-0.5, 1.5)
ax.legend(loc='upper left')
ax.set_title('Gemessener Wärmewiderstand R, nur ungedrosselte Phase (Tamb = 22 °C angenommen)', fontsize=9.5, fontweight='bold')
fig.tight_layout()
fig.savefig('v5_fig3_r.png')
plt.close(fig)
print('geschrieben: v5_fig3_r.png')

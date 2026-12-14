import json, statistics as st
from datetime import datetime

D = json.load(open('samples.json'))
def T(r): return datetime.fromisoformat(r['ts'])

def load_window(rows):
    # Last = Paketleistung > 8 W ODER Cores Active > 60 %.
    # Begründung (Rohdaten 14.12.2026): Im gedrosselten Zustand (T2 nach 48 s) liegt das
    # Plateau bei 9-16 W und 61-100 % Kernen; die alte Schwelle (> 20 W oder > 90 %)
    # hat das Plateau abgeschnitten und Lastende falsch bei 11:20:58 statt 11:31:01 gesetzt.
    # Idle-Pegel liegt bei P <= 4,1 W und Cores <= 51 % (Ausreißer 11:32:00), also sicher unter der Schwelle.
    flags = [(r.get('pkg_power',0) > 8 or r.get('cores_act',0) > 60) for r in rows]
    idx = [i for i,f in enumerate(flags) if f]
    return idx[0], idx[-1]

def clamp_onset(load, rows0):
    # erste Probe, ab der der Takt für mind. 5 aufeinanderfolgende Proben < 2000 MHz bleibt
    n = len(load)
    for i in range(n-5):
        if all(load[i+j]['cpu_freq'] < 2000 for j in range(5)):
            return load[i]  # onset probe
    return None

out = {}
for name in ('T1','T2'):
    rows = D[name]
    i0, i1 = load_window(rows)
    load = rows[i0:i1+1]
    t0 = T(rows[i0])
    mins = [(T(r)-t0).total_seconds()/60 for r in load]
    onset = clamp_onset(load, rows)
    pre = load[:load.index(onset)] if onset else load
    post = load[load.index(onset):] if onset else []
    full = [r for r in load if r.get('cores_act',0) > 97 and r.get('cpu_freq',0) > 2000]
    # Plimit-Beginn
    plim = [r for r in load if r.get('cpu_plim',0) > 0]
    # R nur ungedrosselt (pre-clamp), P > 15 W
    R_pre = [(r['cpu_die'] - 22.0)/r['pkg_power'] for r in pre if r['pkg_power'] > 15]
    R_all = [(r['cpu_die'] - 22.0)/r['pkg_power'] for r in load if r['pkg_power'] > 15 and r['cpu_freq'] >= 2000]
    last5 = [r for r in load if (T(rows[i1])-T(r)).total_seconds() <= 300]
    R_last5 = [(r['cpu_die'] - 22.0)/r['pkg_power'] for r in last5 if r['pkg_power'] > 15 and r['cpu_freq'] >= 2000]
    def med(rs,k): return st.median([r[k] for r in rs]) if rs else None
    o = dict(
        start=t0.strftime('%H:%M:%S'), end=T(rows[i1]).strftime('%H:%M:%S'),
        dur_min=round((T(rows[i1])-t0).total_seconds()/60, 1),
        n_samples=len(rows), n_load=len(load),
        n_over_TjMAX=sum(1 for r in load if r['cpu_die'] > 100),
        min_ge_97=round(sum(1 for r in load if r['cpu_die'] >= 97)*2/60, 1),
        T_die_med=round(med(load,'cpu_die'),2), T_die_max=max(r['cpu_die'] for r in load),
        T_die_med_pre=round(med(pre,'cpu_die'),2) if pre else None,
        P_med=round(med(load,'pkg_power'),2), P_max=round(max(r['pkg_power'] for r in load),2),
        P_med_pre=round(med(pre,'pkg_power'),2) if pre else None,
        freq_med=round(med(load,'cpu_freq'),0), freq_min=round(min(r['cpu_freq'] for r in load),0),
        freq_med_pre=round(med(pre,'cpu_freq'),0) if pre else None,
        freq_med_post=round(med(post,'cpu_freq'),0) if post else None,
        freq_min_post=round(min(r['cpu_freq'] for r in post),0) if post else None,
        P_med_post=round(med(post,'pkg_power'),2) if post else None,
        P_min_post=round(min(r['pkg_power'] for r in post),0) if post else None,
        fan_med=round(med(load,'fan'),0), fan_min=round(min(r['fan'] for r in load),0), fan_max=round(max(r['fan'] for r in load),0),
        gpu_die_max=max(r.get('gpu_die',0) for r in load),
        prochot_total=int(sum(r.get('prochot',0) for r in rows)),
        plimit_first=(T(plim[0]).strftime('%H:%M:%S') if plim else None),
        plimit_vals=sorted({int(r['cpu_plim']) for r in plim}) if plim else [],
        pressure_counts={p: sum(1 for r in load if r.get('pressure')==p) for p in ('Nominal','Moderate','Heavy','Trapping','Critical')},
        n_full=len(full),
        R_pre_med=round(st.median(R_pre),3) if R_pre else None,
        R_pre_p25=round(st.quantiles(R_pre,n=4)[0],3) if len(R_pre)>1 else None,
        R_pre_p75=round(st.quantiles(R_pre,n=4)[2],3) if len(R_pre)>1 else None,
        R_all_med=round(st.median(R_all),3) if R_all else None,
        R_last5_med=round(st.median(R_last5),3) if R_last5 else None,
        n_R=len(R_pre),
    )
    if onset:
        i_on = load.index(onset)
        trig = load[i_on-1]
        o['clamp_onset'] = T(onset).strftime('%H:%M:%S')
        o['clamp_after_s'] = round((T(onset)-t0).total_seconds(), 0)
        o['trig_T'] = trig['cpu_die']; o['trig_P'] = round(trig['pkg_power'],2)
        o['trig_gpuT'] = trig.get('gpu_die'); o['trig_freq'] = round(trig['cpu_freq'],0)
        o['n_post'] = len(post)
    # Tamb-Sensitivität von R (nur pre-clamp)
    o['R_vs_Tamb'] = {t: round(st.median([(r['cpu_die']-t)/r['pkg_power'] for r in pre if r['pkg_power']>15]),3) for t in (18,20,22,24,26)}
    out[name] = o

for name in ('T1','T2'):
    print(f'== {name} ==')
    for k,v in out[name].items(): print(f'  {k}: {v}')
json.dump(out, open('stats_v5.json','w'), indent=1, default=str)
print('stats_v5.json geschrieben')

import json, statistics as st
from datetime import datetime

D = json.load(open('/home/user/tool-results/data-analysis/mac-thermal/samples.json'))
ROOM = 22.0  # angenommene Raumtemperatur, wie bei Protokoll 4/5

def T(r): return datetime.fromisoformat(r['ts'])
def minute(rows): return [(T(r)-T(rows[0])).total_seconds()/60 for r in rows]

def load_window(rows):
    # Last = Cores Active > 90 % ODER Package Power > 20 W (mprime/GPU)
    flags = [ (r.get('cores_act',0) > 90 or r.get('pkg_power',0) > 20) for r in rows ]
    idx = [i for i,f in enumerate(flags) if f]
    return idx[0], idx[-1] if idx else (None, None)

out = {}
for name in ('T1','T2'):
    rows = D[name]
    i0, i1 = load_window(rows)
    dur = (T(rows[i1])-T(rows[i0])).total_seconds()/60
    load = rows[i0:i1+1]
    # ungeklemmte Volllastpunkte: Cores Active > 97 % und freq > 2000 MHz
    full = [r for r in load if r.get('cores_act',0)>97 and r.get('cpu_freq',0)>2000]
    clamp = [r for r in load if r.get('cpu_freq',0)<2000 and r.get('cores_act',0)>97]
    def med(rs,k): return st.median([r[k] for r in rs]) if rs else None
    last5 = [r for r in load if (T(rows[i1])-T(r)).total_seconds() <= 300]
    R_vals = [(r['cpu_die']-ROOM)/r['pkg_power'] for r in load if r['pkg_power']>15]
    R_last5 = [(r['cpu_die']-ROOM)/r['pkg_power'] for r in last5 if r['pkg_power']>15]
    R_full = [(r['cpu_die']-ROOM)/r['pkg_power'] for r in full]
    out[name] = dict(
        start=T(rows[i0]).strftime('%H:%M:%S'), end=T(rows[i1]).strftime('%H:%M:%S'),
        dur_min=round(dur,1), n_load=len(load), n_full=len(full), n_clamp=len(clamp),
        T_die_med=med(load,'cpu_die'), T_die_max=max(r['cpu_die'] for r in load),
        P_med=med(load,'pkg_power'), P_max=max(r['pkg_power'] for r in load),
        freq_med_load=med(load,'cpu_freq'), freq_min_load=min(r['cpu_freq'] for r in load),
        fan_med=med(load,'fan'),
        gpu_die_max=max((r.get('gpu_die',0) for r in load)),
        R_med=st.median(R_vals), R_last5=st.median(R_last5) if R_last5 else None,
        R_full=st.median(R_full) if R_full else None,
        R_p25=st.quantiles(R_vals,n=4)[0], R_p75=st.quantiles(R_vals,n=4)[2],
        pressure_counts={p: sum(1 for r in load if r.get('pressure')==p) for p in ('Nominal','Moderate','Heavy','Trivial','Critical')},
        plim_med_clamped=med(clamp,'cpu_plim'),
    )
    if name=='T2':
        out[name]['gpu_die_med_load']=med(load,'gpu_die')
        # Klemm-Zeitpunkt: erste Last-Minute mit freq < 1500 dauerhaft
        run_start=None
        for r in load:
            if r['cpu_freq']<1500: run_start=r; break
        if run_start:
            # letzte Zeile davor mit freq>=2000
            prev=[r for r in load[:load.index(run_start)] if r['cpu_freq']>=2000]
            trig=prev[-1] if prev else run_start
            out[name]['clamp_onset']=trig['ts']
            out[name]['clamp_trigger_T']=trig['cpu_die']
            out[name]['clamp_trigger_P']=trig['pkg_power']
            out[name]['clamp_trigger_gpuT']=trig.get('gpu_die')

for name in ('T1','T2'):
    o=out[name]
    print(f"== {name} ==")
    for k,v in o.items(): print(f"  {k}: {v if not isinstance(v,float) else round(v,2)}")
json.dump(out, open('/home/user/tool-results/data-analysis/mac-thermal/stats.json','w'), indent=1, default=str)

import re, json
from datetime import datetime

PAT = {
    'ts':       re.compile(r'\*\*\* Sampled system activity \((\w{3} \w{3} \d{2} \d{2}:\d{2}:\d{2} \d{4})'),
    'pkg_power':re.compile(r'package power \(CPUs\+GT\+SA\): ([\d.]+)W'),
    'sys_freq': re.compile(r'System Average frequency as fraction of nominal: [\d.]+% \(([\d.]+) Mhz\)'),
    'cpu_freq': re.compile(r'CPU Average frequency as fraction of nominal: [\d.]+% \(([\d.]+) Mhz\)'),
    'cores_act':re.compile(r'Cores Active: ([\d.]+)%'),
    'gpu_act':  re.compile(r'GPU Active: ([\d.]+)%'),
    'fan':      re.compile(r'Fan: ([\d.]+) rpm'),
    'cpu_die':  re.compile(r'CPU die temperature: ([\d.]+) C'),
    'gpu_die':  re.compile(r'GPU die temperature: ([\d.]+) C'),
    'cpu_plim': re.compile(r'CPU Plimit: ([\d.]+)'),
    'gpu_plim': re.compile(r'GPU Plimit \(Int\): ([\d.]+)'),
    'prochot':  re.compile(r'Number of prochots: (\d+)'),
    'pressure': re.compile(r'Current pressure level: (\w+)'),
}

def parse(path):
    rows, cur = [], None
    seen = set()
    with open(path, encoding='utf-8', errors='replace') as f:
        for line in f:
            if '*** Sampled system activity' in line:
                if cur: rows.append(cur)
                cur = {}
                m = PAT['ts'].search(line)
                cur['ts'] = datetime.strptime(m.group(1), '%a %b %d %H:%M:%S %Y').isoformat() if m else None
                seen = set()
                continue
            if cur is None: continue
            mp = PAT['pressure'].search(line)
            if mp: cur['pressure'] = mp.group(1)
            for k, rx in PAT.items():
                if k in ('ts','sys_freq','cpu_freq','pressure'): continue
                if k not in seen:
                    m = rx.search(line)
                    if m: cur[k] = float(m.group(1)); seen.add(k)
            m = PAT['sys_freq'].search(line)
            if m and 'sys_freq' not in cur: cur['sys_freq'] = float(m.group(1))
            m = PAT['cpu_freq'].search(line)
            if m and 'cpu_freq' not in cur: cur['cpu_freq'] = float(m.group(1))  # first per-core line = package CPU avg
    if cur: rows.append(cur)
    return rows

t1 = parse('/home/user/uploads/9ea38989-5e9f-5362-8be4-fb26fc100807-2026-12-14_mac_T1.txt')
t2 = parse('/home/user/uploads/d02ee502-4617-5e8f-b4e8-3e2392430717-2026-12-14_mac_T2.txt')
print('T1 samples:', len(t1), 'first:', t1[0]['ts'], 'last:', t1[-1]['ts'])
print('T2 samples:', len(t2), 'first:', t2[0]['ts'], 'last:', t2[-1]['ts'])
for name, rows in (('T1', t1), ('T2', t2)):
    missing = [k for r in rows for k in ('pkg_power','cpu_die','fan','cpu_freq') if k not in r]
    print(name, 'missing critical fields:', len(missing))
    ps = sorted({r.get('pressure') for r in rows})
    print(name, 'pressure levels seen:', ps)
    print(name, 'prochot max:', max(r.get('prochot',0) for r in rows))
    print(name, 'cpu_plim nonzero samples:', sum(1 for r in rows if r.get('cpu_plim',0)>0))
    print(name, 'freq min/max:', min(r['cpu_freq'] for r in rows if 'cpu_freq' in r), max(r['cpu_freq'] for r in rows if 'cpu_freq' in r))
json.dump({'T1': t1, 'T2': t2}, open('/home/user/tool-results/data-analysis/mac-thermal/samples.json','w'))

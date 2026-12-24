#!/usr/bin/env python3
"""Build and slice the Bambu Lab A1 project with the Bambu Studio command line (eSUN PLA+ only).
usage: build_a1_3mf.py BAMBU_STUDIO_EXTRACTED_APPIMAGE PRINT_DIR WORK_DIR"""
import sys, json, pathlib, subprocess, os
import trimesh
R, P, W = map(lambda s: pathlib.Path(s).resolve(), sys.argv[1:4]); W.mkdir(exist_ok=True)
B = R/'resources/profiles/BBL'
idx = {}
for f in B.rglob('*.json'):
    try: j = json.loads(f.read_text())
    except Exception: continue
    if isinstance(j, dict) and 'name' in j: idx[f.relative_to(B).parts[0], j['name']] = j
def flat(kind, name):          # the CLI wants presets with inheritance already resolved
    j = idx[kind, name]; out = flat(kind, j['inherits']) if j.get('inherits') else {}
    for inc in j.get('include', []): out.update({k: v for k, v in idx[kind, inc].items() if k not in ('name', 'type', 'from', 'instantiation')})
    out.update(j); out.pop('inherits', None); out.pop('include', None); return out
MACH, PROC, FILA = 'Bambu Lab A1 0.4 nozzle', '0.20mm Standard @BBL A1', 'eSUN PLA+ @BBL A1'
fs = []
for k, n in (('machine', MACH), ('process', PROC), ('filament', FILA)):
    j = flat(k, n); j['from'] = 'system'
    if k == 'process': j['curr_bed_type'] = 'Textured PEI Plate'
    f = W/f'{k}.json'; f.write_text(json.dumps(j)); fs.append(str(f))
tree = {'enable_support': '1', 'support_threshold_angle': '35'}
grid = {**tree, 'support_style': 'grid', 'support_type': 'normal(auto)'}; plate = {**grid, 'support_on_build_plate_only': '1'}
SET = {'hip': tree, 'yaw2roll': tree, 'ankle_left': tree, 'ankle_right': tree, 'ankle_axle': tree, 'leg': tree, 'jaw': tree, 'neck_pitch': tree, 'yaw_roll_motion': tree,
       'upper_leg_left': {'enable_support': '1'}, 'upper_leg_right': {'enable_support': '1'}, 'top_head_shell': {'enable_support': '1'},
       'left_shell': plate, 'right_shell': plate, 'bottom_head_shell': plate, 'power_support': plate, 'roller': plate, 'motor_support': grid,
       'shoe_left': {**grid, 'wall_loops': '3'}, 'shoe_right': {**grid, 'wall_loops': '3'}, 'test_shoe_joint': {**grid, 'wall_loops': '3'}}
# one colour per plate, so no colour changer is needed
MAIN = [('1 아이보리 시험편 - 먼저 이것만', [('servo_zero_jig', 1), ('hip', 1), ('yaw2roll', 1)]),
        ('2 주황 시험편 - 먼저 이것만', [('test_shoe_joint', 1), ('ankle_left', 1)]),
        ('3 아이보리 다리', [('upper_leg_left', 1), ('upper_leg_right', 1), ('leg', 2), ('rigidity_plate', 2), ('hip', 1), ('yaw2roll', 1), ('bearing_roll', 2), ('ankle_axle', 2)]),
        ('4 아이보리 몸통과 목', [('trunk_base', 1), ('left_shell', 1), ('right_shell', 1), ('power_support', 1), ('neck', 2), ('neck_pitch', 1), ('bearing_neck', 1), ('yaw_roll_motion', 1), ('motor_support', 1)]),
        ('5 아이보리 머리', [('top_head_shell', 1), ('face_part', 1), ('zero_clamp', 1)]),
        ('6 주황 신발과 발목', [('shoe_left', 2), ('shoe_right', 2), ('ankle_right', 1)]),
        ('7 주황 머리 아래와 부리', [('bottom_head_shell', 1), ('jaw', 1), ('jaw_spacer', 1), ('noenoeil', 1)])]
ROLL = [('롤러 (나중 옵션, 미검증)', [('roller', 2), ('wheel_oring', 4), ('bushing', 4)])]
def pack(sizes, bed=256, gap=9):      # simple shelves, tallest first, centred on the plate
    order = sorted(range(len(sizes)), key=lambda i: -sizes[i][1]); rows = []; 
    for i in order:
        w, h = sizes[i]
        for r in rows:
            if r['w']+gap+w <= 225: r['i'].append(i); r['w'] += gap+w; break
        else: rows.append({'i': [i], 'w': w, 'h': h})
    H = sum(r['h'] for r in rows)+gap*(len(rows)-1); assert H <= 235, H
    y = bed/2+H/2; pos = {}
    for r in rows:
        x = bed/2-r['w']/2
        for i in r['i']: pos[i] = (x+sizes[i][0]/2, y-r['h']/2); x += sizes[i][0]+gap
        y -= r['h']+gap
    return pos
def run(plates, folder, out, slice_=True):
    js = {'plates': []}; want = {}
    for name, objs in plates:
        L = []; sizes = []
        for n, c in objs:
            f = next(x for x in (P/folder).glob(n+'_x*.stl') if x.name.split('_x')[0] == n); want[n] = want.get(n, 0)+c
            e = trimesh.load(f).extents; sizes += [(float(e[0]), float(e[1]))]*c
            L.append({'path': str(f), 'count': c, 'filaments': [1], 'assemble_index': [0], 'pos_x': [0], 'pos_y': [0], 'pos_z': [0], 'print_params': SET.get(n, {'enable_support': '0'})})
        pos = pack(sizes); k = 0          # Bambu Studio adds a copy's position to that of the first one
        for o in L: o['pos_x'], o['pos_y'], o['pos_z'], o['assemble_index'] = [round(pos[k+i][0]-(pos[k][0] if i else 0), 2) for i in range(o['count'])], [round(pos[k+i][1]-(pos[k][1] if i else 0), 2) for i in range(o['count'])], [0]*o['count'], [0]*o['count']; k += o['count']
        js['plates'].append({'plate_name': name, 'need_arrange': False, 'objects': L, 'plate_params': {}})
    for n, c in want.items():
        q = int(next(x for x in (P/folder).glob(n+'_x*.stl') if x.name.split('_x')[0] == n).name.split('_x')[1].split('_')[0]); assert q == c, (n, q, c)
    assert len(want) == len(list((P/folder).glob('*.stl'))), 'a part is missing from the plates'
    al = W/(out+'.assemble.json'); al.write_text(json.dumps(js, ensure_ascii=False))
    cmd = [str(R/'AppRun'), '--debug', '2', '--load-settings', ';'.join(fs[:2]), '--load-filaments', fs[2], '--load-assemble-list', str(al), *(['--slice', '0'] if slice_ else []), '--outputdir', str(W), '--export-3mf', out]
    r = subprocess.run(cmd, capture_output=True, text=True, env={**os.environ, 'LC_ALL': 'C.UTF-8'}); print('exit', r.returncode); print((r.stdout+r.stderr)[-2500:])
    if (W/'result.json').exists(): (W/'result.json').rename(W/(out+'.result.json')); print((W/(out+'.result.json')).read_text()[:300])
if __name__ == '__main__':       # sliced copies (with G-code) are only the check; the ones in a1/ are plain projects to slice yourself
    run(MAIN, 'stl', 'check_main.3mf'); run(ROLL, 'roller-later', 'check_roller.3mf')
    run(MAIN, 'stl', 'microduck_A1_eSUN-PLAplus.3mf', False); run(ROLL, 'roller-later', 'roller-later_A1_eSUN-PLAplus.3mf', False)

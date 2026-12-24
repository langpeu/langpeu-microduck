#!/usr/bin/env python3
"""Export one print-oriented STL per part from kryakva's microduck-p2s-0.4.3mf and check it.

usage: python3 -I export_from_3mf.py microduck-p2s-0.4.3mf OUT_DIR
needs: numpy trimesh manifold3d scipy shapely
"""
import sys, zipfile, json, re, pathlib
import xml.etree.ElementTree as ET
import numpy as np, trimesh

C = '{http://schemas.microsoft.com/3dmanufacturing/core/2015/02}'
P = '{http://schemas.microsoft.com/3dmanufacturing/production/2015/06}'
src, out = sys.argv[1], pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
z = zipfile.ZipFile(src)

def mat(s):
    m = np.eye(4)
    if s: m[:3] = np.array([float(x) for x in s.split()]).reshape(4, 3).T
    return m

cache = {}
def load(path, oid):
    if (path, oid) not in cache:
        r = ET.fromstring(z.read(path.lstrip('/')))
        for o in r.iter(C + 'object'):
            me = o.find(C + 'mesh')
            if me is None: continue
            v = np.array([[float(a.get(k)) for k in 'xyz'] for a in me.iter(C + 'vertex')])
            t = list(me.iter(C + 'triangle'))
            f = np.array([[int(a.get(k)) for k in ('v1', 'v2', 'v3')] for a in t])
            paint = sum(1 for a in t if a.get('paint_supports'))
            cache[path, o.get('id')] = (v, f, paint)
    return cache[path, oid]

cfg = ET.fromstring(z.read('Metadata/model_settings.config'))
info = {}
for o in cfg.findall('object'):
    info[o.get('id')] = ({m.get('key'): m.get('value') for m in o.findall('metadata') if m.get('key')},
                         {p.get('id'): p.get('subtype') for p in o.findall('part')})
root = ET.fromstring(z.read('3D/3dmodel.model'))
objs = {o.get('id'): o for o in root.iter(C + 'object')}

parts = {}
for it in root.find(C + 'build'):
    oid = it.get('objectid'); md, sub = info[oid]
    T = mat(it.get('transform')); pos = []; neg = []; paint = 0
    for c in objs[oid].iter(C + 'component'):
        v, f, p = load(c.get(P + 'path'), c.get('objectid'))
        M = T @ mat(c.get('transform'))
        m = trimesh.Trimesh(trimesh.transform_points(v, M), f, process=False); m.merge_vertices(digits_vertex=5)
        if sub.get(c.get('objectid')) == 'negative_part': neg.append(m)
        else: pos.append(m); paint += p
    assert len(pos) == 1, (md, len(pos))
    m = pos[0]
    if neg: m = trimesh.boolean.difference([m, *neg], engine='manifold')
    lo = m.bounds[0]; m.apply_translation([-m.bounds[:, 0].mean(), -m.bounds[:, 1].mean(), -lo[2]])
    name = re.sub(r'^.* - ', '', md['name']).replace('.stl', '').replace(' ', '_')
    parts.setdefault(name, []).append((m, md, len(neg), paint))

MAT = {'1': 'PLA', '2': 'ASA', '3': 'TPU'}
def sig(m):   # rotation-invariant but chirality-aware enough: volume, area, inertia + mirrored triple product
    c = m.vertices - m.center_mass
    w, V = np.linalg.eigh(m.moment_inertia)
    V[:, 2] = np.cross(V[:, 0], V[:, 1])
    q = c @ V; s = np.sort(np.array([(q[:, i] ** 3).mean() for i in range(3)]))
    return m.volume, m.area, (q[:, 0] * q[:, 1] * q[:, 2]).mean() * np.sign(np.prod([(q[:, i] ** 3).mean() for i in range(3)]))
rep = []
for name, L in sorted(parts.items()):
    groups = []
    for x in L:
        s = sig(x[0])
        for g in groups:
            if abs(g[0][0] - s[0]) < .5 and abs(g[0][1] - s[1]) < .5 and abs(g[0][2] - s[2]) <= .05 * max(1, abs(s[2])): g[1].append(x); break
        else: groups.append((s, [x]))
    for gi, (s, g) in enumerate(groups):
        m, md, nneg, paint = g[0]
        mt = MAT[md['extruder']]
        fn = f"{name}{'' if len(groups) == 1 else '_' + 'AB'[gi]}_x{len(g)}_{mt}.stl"
        m.export(out / fn); r = trimesh.load(out / fn)
        rep.append(dict(file=fn, name=name, qty=len(g), material=mt, size=[round(float(x), 1) for x in r.extents],
            watertight=bool(r.is_watertight and r.is_winding_consistent and r.volume > 0), bodies=int(r.body_count),
            vol_cm3=round(r.volume / 1000, 2), sig=[round(float(x), 2) for x in s], engraved=nneg, painted_support_tris=paint, bytes=(out / fn).stat().st_size,
            settings={k: v for k, v in md.items() if 'support' in k and 'speed' not in k}))
(out.parent / 'parts.json').write_text(json.dumps(rep, indent=1))
for r in rep: print(r['file'], r['size'], 'WT' if r['watertight'] else 'NOT-WT', 'bodies', r['bodies'], r['vol_cm3'], r['sig'], 'neg', r['engraved'], 'paint', r['painted_support_tris'], r['bytes'] // 1024, 'KB', r['settings'])
print(len(rep), 'files', sum(r['qty'] for r in rep), 'pieces')

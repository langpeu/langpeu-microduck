#!/usr/bin/env python3
"""Lay the design's parts out on Bambu Lab A1 plates (eSUN PLA+) and slice them as a check.
usage: build_a1_3mf.py BAMBU_STUDIO_EXTRACTED_APPIMAGE EXPORTED_3MF_FOLDER WORK_DIR
Reads the 3MF files exported by the 3D Builds page (they carry each part's walls, infill and supports)."""
import sys, pathlib, zipfile, re, json, importlib.util, collections
import xml.etree.ElementTree as ET
import numpy as np, trimesh
here = pathlib.Path(__file__).resolve().parent
src, W = pathlib.Path(sys.argv[2]).resolve(), pathlib.Path(sys.argv[3]).resolve()
sys.argv = [sys.argv[0], sys.argv[1], str(here), str(W)]
W.mkdir(parents=True, exist_ok=True)
sp = importlib.util.spec_from_file_location('b', here.parent/'print/tools/build_a1_3mf.py'); b = importlib.util.module_from_spec(sp); sp.loader.exec_module(b)
C = '{http://schemas.microsoft.com/3dmanufacturing/core/2015/02}'
EN = {'머리 아래판과 윗부리':'head_tray','아랫부리':'beak_lower','머리 뼈대':'head_frame','몸통 바닥판':'trunk_base','가슴 커버':'chest','눈':'eye','눈 반짝이':'eye_glint','머리 회전 케이지':'head_cage','고개 브래킷':'neck_yoke','발목 축':'ankle_axle','몸통 커버':'body_cover','배터리 거치대':'battery_dock','목 받침':'neck_mount','허벅지 바깥틀':'thigh_frame','허벅지 덮개':'thigh_cap','허벅지 안쪽판':'thigh_inner','고관절 회전 브래킷':'hip_yaw','고관절 베어링 링':'hip_ring','목 덮개':'neck_cover','머리 덮개':'head_top','얼굴':'face','발':'foot','신발 (EVA 밑창용)':'shoe','배터리 플레이트 받침 (교체용)':'plate_mount','꼬리 열쇠 소켓 (교체용)':'tail_socket','전원 스위치 받침 (교체용)':'switch_plate','꼬리 열쇠':'tail_key','정강이':'shin','고관절 링크':'hip_link'}
ORANGE, BLACK = {'head_tray','beak_lower','foot','shoe','tail_key'}, {'eye'}      # everything else is ivory
parts = []
for f in sorted(src.glob('*.3mf')):
    z = zipfile.ZipFile(f); cfg = {}
    for o in ET.fromstring(z.read('Metadata/model_settings.config')).findall('object'):
        cfg[o.get('id')] = {m.get('key'): m.get('value') for m in o.findall('metadata')}
    r = ET.fromstring(z.read('3D/3dmodel.model')); obj = {o.get('id'): o for o in r.iter(C+'object')}
    def mesh(oid):
        o = obj[oid]; m = o.find(C+'mesh')
        if m is not None:
            return trimesh.Trimesh([[float(v.get(k)) for k in 'xyz'] for v in m.iter(C+'vertex')], [[int(t.get(k)) for k in ('v1','v2','v3')] for t in m.iter(C+'triangle')])
        out = []
        for c in o.find(C+'components'):
            q = mesh(c.get('objectid')); t = c.get('transform')
            if t: M = np.eye(4); M[:3] = np.array([float(x) for x in t.split()]).reshape(4,3).T; q.apply_transform(M)
            out.append(q)
        return trimesh.util.concatenate(out)
    for it in r.iter(C+'item'):
        i = it.get('objectid'); m = mesh(i); t = it.get('transform')
        if t: M = np.eye(4); M[:3] = np.array([float(x) for x in t.split()]).reshape(4,3).T; m.apply_transform(M)
        m.merge_vertices(); lo, hi = m.bounds; m.apply_translation([-(lo[0]+hi[0])/2, -(lo[1]+hi[1])/2, -lo[2]])
        parts.append((EN[cfg[i]['name']], cfg[i], m))
n = collections.Counter(p[0] for p in parts); seen = collections.Counter(); S = here/'stl'; S.mkdir(exist_ok=True)
for f in S.glob('*.stl'): f.unlink()
L = []
for nm, c, m in parts:
    seen[nm] += 1; k = nm+(f'_{"ab"[seen[nm]-1]}' if n[nm] > 1 else '')     # a/b: left/right or a pair
    m.export(S/f'{k}_x1_PLAplus.stl')
    b.SET[k] = {'wall_loops': c['wall_loops'], 'sparse_infill_density': c['sparse_infill_density'], 'enable_support': c.get('enable_support','0'), 'support_threshold_angle': '35'}
    L.append((k, m)); print(k, np.round(m.extents,1), 'watertight', m.is_watertight, 'bodies', m.body_count, b.SET[k]['wall_loops'], b.SET[k]['sparse_infill_density'], b.SET[k]['enable_support'])
def colour(k): q = re.sub('_[ab]$', '', k); return '주황' if q in ORANGE else '검정' if q in BLACK else '아이보리'
def fits(names):
    try: b.pack([tuple(map(float, dict(L)[k].extents[:2])) for k in names]); return True
    except AssertionError: return False
FIRST = {'주황': ['foot_a', 'shoe_a'], '아이보리': ['thigh_inner_a', 'ankle_axle_a', 'neck_cover_a', 'neck_cover_b']}      # fit test: print these alone first
plates = [(f'{i+1} {c} 시험편 - 먼저 이것만', [(k,1) for k in v]) for i, (c, v) in enumerate(FIRST.items())]
for c in ('주황', '아이보리', '검정'):                     # one colour per plate, so no colour changer is needed
    bins = []
    for k, m in sorted((x for x in L if colour(x[0]) == c and x[0] not in sum(FIRST.values(), [])), key=lambda x: -x[1].extents[0]*x[1].extents[1]):
        for x in bins:
            if fits(x+[k]): x.append(k); break
        else: bins.append([k])
    for x in bins: plates.append((f'{len(plates)+1} {c}', [(k,1) for k in x]))
print([(a, [k for k,_ in o]) for a, o in plates])
if __name__ == '__main__':
    b.run(plates, 'stl', 'check_design.3mf'); b.run(plates, 'stl', 'langpeu_duck_A1_eSUN-PLAplus.3mf', False)

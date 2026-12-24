#!/usr/bin/env python3
"""Modified kryakva parts for a TPU-free build: EVA shoe (foot+sole in one), jaw spacer, O-ring wheel, coupon, foam template.
CC BY-NC-SA 4.0, modified from kryakva (c) 2026 Alex, https://github.com/axsystemshq/kryakva
usage: python3 -I make_no_tpu_parts.py ASM_DIR PRINT_STL_DIR OUT_DIR
ASM_DIR holds assembly-frame meshes: foot_asm.stl sole_left0.stl ankle_left0.stl roll/roller0.stl roll/ankle_left0.stl head/jaw_soft0.stl
head/jaw0.stl head/bottom_head_shell0.stl. PRINT_STL_DIR: untouched exports (rim)."""
import sys, pathlib
import numpy as np, trimesh
from trimesh.transformations import rotation_matrix as Rm
from shapely.geometry import Polygon, MultiPoint, box as sbox
from shapely import affinity
A, S, O = map(pathlib.Path, sys.argv[1:4])
U = lambda *m: trimesh.boolean.union(list(m), engine='manifold')
D = lambda *m: trimesh.boolean.difference(list(m), engine='manifold')
I = lambda *m: trimesh.boolean.intersection(list(m), engine='manifold')
def bx(x0, x1, y0, y1, z0, z1):
    b = trimesh.creation.box((x1-x0, y1-y0, z1-z0)); b.apply_translation(((x0+x1)/2, (y0+y1)/2, (z0+z1)/2)); return b
def cyl(r, h, c, axis='z', n=256):
    m = trimesh.creation.cylinder(r, h, sections=n)
    if axis == 'y': m.apply_transform(Rm(np.pi/2, [1, 0, 0]))
    m.apply_translation(c); return m
def bed(m):
    m = m.copy(); b = m.bounds; m.apply_translation([-(b[0, 0]+b[1, 0])/2, -(b[0, 1]+b[1, 1])/2, -b[0, 2]]); return m
def save(m, p):
    p = O/p; p.parent.mkdir(parents=True, exist_ok=True); m.export(p); r = trimesh.load(p)
    print(f'{p.name}: watertight={r.is_watertight and r.is_winding_consistent and r.volume>0} bodies={r.body_count} vol={r.volume/1000:.2f}cm3 size={r.extents.round(1).tolist()}'); return r

def nocav(m):   # drop sealed inner voids, keep the outer shell
    k = m.split(only_watertight=False); vols = [x.volume for x in k]; print('  sealed voids filled (mm3):', [round(float(v), 2) for v in vols if v < 0]); assert sum(v > 0 for v in vols) == 1, vols
    return k[int(np.argmax(vols))]

FOAM = 2.0
foot, sole = trimesh.load(A/'foot_asm.stl'), trimesh.load(A/'sole_left0.stl')
hull = trimesh.convex.convex_hull(sole.vertices)
# sole bottom plane: normal and thickness, measured from the two parallel 5-degree faces
n = np.array([0, -np.sin(np.radians(5)), np.cos(np.radians(5))])
fn, fa, fc = sole.face_normals, sole.area_faces, sole.triangles_center
lo = np.average((fc @ n)[(fn @ -n) > .9999], weights=fa[(fn @ -n) > .9999]); hi = np.average((fc @ n)[(fn @ n) > .9999], weights=fa[(fn @ n) > .9999])
print(f'original sole floor thickness: {hi-lo:.3f} mm; flat contact area {fa[(fn @ -n) > .9999].sum():.0f} mm2')
up = hull.copy(); up.apply_translation(n*FOAM)
RIM = sole.bounds[1, 2]
low = I(hull, up, bx(-60, 10, 25, 75, -120, RIM+.02))
# keep the ankle cradle (R16.5 trough) and the toe insert hole of the original foot
v = foot.vertices; q = v[(abs(v[:, 1]-49.79) < 17.25) & (v[:, 0] > -43) & (v[:, 0] < -20) & (v[:, 2] < -92) & (v[:, 2] > -97.95)]
c, *_ = np.linalg.lstsq(np.c_[2*q[:, [0, 2]], np.ones(len(q))], (q[:, [0, 2]]**2).sum(1), rcond=None); r = np.sqrt(c[2]+c[0]**2+c[1]**2)
res = abs(np.hypot(q[:, 0]-c[0], q[:, 1*0+2]-c[1])-r)
print(f'cradle fit: centre x={c[0]:.2f} z={c[1]:.2f} r={r:.2f}, median residual {np.median(res):.3f} mm, n={len(q)}')
low = D(low, cyl(r, 34.4, (c[0], 49.79, c[1]), 'y'), cyl(1.4, 8, (-7.5, 49.79, -96.05+4)))
shoe = nocav(U(foot, low))
print('foot outside shoe (mm3):', round(D(foot, shoe).volume, 2), '| shoe outside original foot+sole envelope:', round(D(shoe, U(foot, hull)).volume, 2))
gap = []
for x, y in [(-40, 40), (-24, 50), (-10, 60), (-24, 36), (-24, 64)]:   # along the sole normal at flat points
    o = np.array([[x, y, -110.]]); 
    a = trimesh.ray.ray_triangle.RayMeshIntersector(hull).intersects_location(o - 40*n*0 - 30*n, [n])[0]; b = trimesh.ray.ray_triangle.RayMeshIntersector(shoe).intersects_location(o-30*n, [n])[0]
    gap.append(round(float((b @ n).min()-(a @ n).min()), 3))
print('room for foam under the shoe, 5 points (mm):', gap)

# joint checks against the real ankle, seated and along the published put-on path (heel on the wedge, toe 10 deg down)
ank = trimesh.load(A/'ankle_left0.stl'); 
def ov(a, b):
    try: return round(float(I(a, b).volume), 2)
    except Exception: return 0.
piv = [-47.1, 49.79, -91.05]
print('overlap with ankle mm3 (new shoe / original foot):', {d: (ov(ank, m1), ov(ank, m2)) for d in (0, 1, 2, 3, 5, 7.5, 10) for m1, m2 in [[(lambda m: (m.apply_transform(Rm(np.radians(d), [0, 1, 0], piv)), m)[1])(x.copy()) for x in (shoe, foot)]]})

flip = lambda m: bed((lambda k: (k.apply_transform(Rm(np.pi, [1, 0, 0])), k)[1])(m.copy()))   # joint side on the bed, as in the source profile
mir = trimesh.Trimesh; 
def mirror(m):
    m = m.copy(); m.apply_transform(np.diag([1, -1, 1, 1.])); 
    if m.volume < 0: m.invert()
    return m
save(flip(shoe), 'stl/shoe_left_x2_PLAplus.stl'); save(flip(mirror(shoe)), 'stl/shoe_right_x2_PLAplus.stl')
save(flip(I(shoe, bx(-60, 10, 43.8, 55.8, -100.5, -80))), 'stl/test_shoe_joint_x1_PLAplus.stl')

# jaw spacer: lower 4.8 mm of jaw_soft; 2 mm foam on top and 2 mm foam in the upper recess restore the original 0.5 mm closing gap
js = trimesh.load(A/'head/jaw_soft0.stl'); z0 = js.bounds[0, 2]
sp = I(js, bx(0, 200, -100, 100, z0-1, z0+4.8)); s2 = sp.copy(); s2.apply_transform(Rm(np.pi, [1, 0, 0])); save(bed(s2), 'stl/jaw_spacer_x1_PLAplus.stl')
st = trimesh.load(A/'head/soft_mouth_top0.stl')
print('closed gap, soft to soft: original', round(st.bounds[0, 2]-js.bounds[1, 2], 2), 'new', round((st.bounds[1, 2]-FOAM)-(z0+4.8+FOAM), 2))

# wheel: original rim bore/bearing seats + groove for an O-ring JIS P22.4 (ID 22.1 x 3.5)
rim = trimesh.load(next(S.glob('rim_*'))); w = rim.extents[2]; rr = rim.extents[0]/2; W, ID, OD = 3.5, 22.1, 30.0
cs = W
for _ in range(20): g = OD-2*cs; cs = W*np.sqrt((ID+W)/(g+W))   # constant volume when stretched
print(f'o-ring: groove dia {g:.2f}, stretch {(g/ID-1)*100:.1f} %, section when fitted {cs:.2f}, outside dia {g+2*cs:.2f}')
gc = g/2+cs/2; a = np.linspace(-np.pi/2, np.pi/2, 40)[::-1]; Rf = 13.0; k = cs/2+.05
prof = [(8., 0), (Rf, 0)]; t = np.sqrt(k*k-(Rf-gc)**2)
th = np.linspace(np.arctan2(-t, Rf-gc), np.arctan2(t, Rf-gc)-2*np.pi, 60); prof += [(gc+k*np.cos(x), w/2+k*np.sin(x)) for x in th]; prof += [(Rf, w), (8., w), (8., 0)]
ring = trimesh.creation.revolve(np.array(prof), sections=256)
if ring.volume < 0: ring.invert()
save(bed(nocav(U(rim, ring))), 'roller-later/wheel_oring_x4_PLAplus.stl')
for nme in ('roller', 'bushing'):
    f = next(S.glob(nme+'_x*')); m = trimesh.load(f); save(m, f'roller-later/{f.stem.split("_PLA")[0]}_PLAplus.stl')
rl = trimesh.load(A/'roll/roller0.stl'); ra = trimesh.load(A/'roll/ankle_left0.stl')
print('roller vs ankle overlap mm3:', ov(rl, ra), '| axle z below ankle seat', round(-91.05+113.95, 2))

# foam outlines, 1:1 in the plane of the sole. curved edge is wrapped up to 35 deg
m = up.copy(); sel = (m.face_normals @ -n) > np.cos(np.radians(35)); T = np.array([[1, 0, 0], np.cross(n, [1, 0, 0]), n])
P = MultiPoint((m.triangles[sel].reshape(-1, 3) @ T.T)[:, :2]).convex_hull.buffer(.4)
flat = MultiPoint((m.triangles[(m.face_normals @ -n) > .9999].reshape(-1, 3) @ T.T)[:, :2]).convex_hull
def norm(p):
    x0, y0, x1, y1 = p.bounds; return affinity.translate(p, -(x0+x1)/2, -(y0+y1)/2)
print('foam pad', [round(v, 1) for v in (P.bounds[2]-P.bounds[0], P.bounds[3]-P.bounds[1])], 'area', round(P.area), 'covers flat', P.contains(flat))
sec = lambda m, z: max(m.section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1]).to_2D(to_2D=np.array([[1,0,0,0],[0,1,0,0],[0,0,1,-z],[0,0,0,1.]]))[0].polygons_full, key=lambda p: p.area)
jw, ju = sec(js, z0+4.7).buffer(-.2), sec(st, st.bounds.mean(0)[2]).buffer(-.2)
shapes = [('발바닥 왼쪽 / sole L', P, 'L'), ('발바닥 오른쪽 / sole R', affinity.scale(P, -1 if False else 1, -1, origin=(0, 0)), 'R'),
          ('아랫부리 / lower beak (x1)', jw, 'B1'), ('윗부리 / upper beak (x1)', ju, 'B2')]
E_ = lambda p, dx, dy: 'M' + ' L'.join(f'{x+dx:.2f},{-y+dy:.2f}' for x, y in p.exterior.coords) + 'Z'
pos = [(50, 70), (150, 70), (52, 150), (150, 150), (50, 232), (150, 232)]
sv = ['<svg xmlns="http://www.w3.org/2000/svg" width="210mm" height="297mm" viewBox="0 0 210 297" font-family="NanumGothic, Noto Sans CJK KR, sans-serif">',
      '<text x="10" y="13" font-size="5">EVA 2 mm 재단 도면 (1:1, A4) - 인쇄 배율 100 %, "용지에 맞춤" 끄기</text>',
      '<text x="10" y="20" font-size="3.4">확인자: 아래 막대가 정확히 100 mm, 사각형이 20 x 20 mm인지 자로 재고 쓰세요. </text>',
      '<path d="M10,28H110M10,25V31M110,25V31'+''.join(f'M{10+i*10},26.5V29.5' for i in range(1, 10))+'" stroke="#000" stroke-width=".25" fill="none"/><text x="113" y="29.5" font-size="4">100 mm</text><rect x="150" y="24" width="20" height="20" fill="none" stroke="#000" stroke-width=".25"/><text x="172" y="35" font-size="4">20 mm</text>']
for (t_, p, k_), (dx, dy) in zip(shapes+[('예비 왼쪽 / spare L', P, 'L'), ('예비 오른쪽 / spare R', affinity.scale(P, 1, -1, origin=(0, 0)), 'R')], pos):
    p = norm(p); h = p.bounds[3]-p.bounds[1]
    sv += [f'<path d="{E_(p, dx, dy)}" fill="none" stroke="#c00" stroke-width=".2"/>', f'<text x="{dx}" y="{dy+h/2+6}" font-size="3.6" text-anchor="middle">{t_}</text>', f'<text x="{dx}" y="{dy+2}" font-size="7" text-anchor="middle" fill="#999">{k_}</text>']
sv += ['<text x="10" y="268" font-size="3.2">발바닥: 앞(발끝 나사 쪽)이 오른쪽, 위에서 내려다본 모양 = 보이는 면이 신발에 붙는 면. 신발 접착면의 평평한 부분과 둥근 모서리 약 35°까지 덮습니다.</text>', '<text x="10" y="274" font-size="3.2">CC BY-NC-SA 4.0 - kryakva (© 2026 Alex) 수정본. 실물 미검증.</text></svg>']
(O/'foam-template').mkdir(exist_ok=True); (O/'foam-template/eva_2mm_template_A4.svg').write_text('\n'.join(sv))
try:
    import cairosvg; cairosvg.svg2pdf(url=str(O/'foam-template/eva_2mm_template_A4.svg'), write_to=str(O/'foam-template/eva_2mm_template_A4.pdf'))
except ImportError: print('cairosvg missing: PDF not written')
shoe.export(A/'shoe_asm.stl')

#!/usr/bin/env python3
"""Cross-check the exported STLs: same-part copies vs mirror copies, and match against cad/assembly*.step.
usage: python3 -I verify.py microduck-p2s-0.4.3mf STL_DIR assembly.step assembly_rollers.step"""
import sys, pathlib, itertools, importlib.util, json
import numpy as np, trimesh
from scipy.spatial import cKDTree
stl = pathlib.Path(sys.argv[2])

def align_err(a, b, mirror=False):
    """best max surface distance over proper rotations of the inertia frames (+ICP)"""
    if mirror: a = a.copy(); a.apply_transform(np.diag([-1, 1, 1, 1.])); 
    pa, pb = (trimesh.sample.sample_surface(m, 6000, seed=1)[0] - m.center_mass for m in (a, b))
    dense = trimesh.sample.sample_surface(b, 60000, seed=2)[0] - b.center_mass; tree = cKDTree(dense)
    Va, Vb = (np.linalg.eigh(m.moment_inertia)[1] for m in (a, b)); best = 1e9
    for s in itertools.product([1, -1], repeat=3):
        R = Vb @ np.diag(s) @ Va.T
        if np.linalg.det(R) < 0: continue
        T = np.eye(4); T[:3, :3] = R; q = pa @ R.T
        for _ in range(25):
            d, i = tree.query(q); u, _, vt = np.linalg.svd((q - q.mean(0)).T @ (dense[i] - dense[i].mean(0)))
            D = np.diag([1, 1, np.sign(np.linalg.det(vt.T @ u.T))]); r = vt.T @ D @ u.T
            q = (q - q.mean(0)) @ r.T + dense[i].mean(0)
        best = min(best, np.percentile(tree.query(q)[0], 99.5))
    return best

if __name__ == '__main__':
    L = {p.stem.rsplit('_x', 1)[0]: trimesh.load(p) for p in stl.glob('*.stl')}
    print('-- left/right pairs: rigid err vs mirror err (mm)')
    for n in list(L):
        if 'left' in n:
            a, b = L[n], L[n.replace('left', 'right')]; print(n, round(align_err(a, b), 2), round(align_err(a, b, True), 2))
    print('-- parts printed twice+: is each its own mirror image? (rigid err of mirror copy)')
    for p in sorted(stl.glob('*_x[24]_*.stl')):
        m = trimesh.load(p); print(p.name, round(align_err(m, m, True), 2))
    from OCP.STEPCAFControl import STEPCAFControl_Reader
    from OCP.TDocStd import TDocStd_Document
    from OCP.TCollection import TCollection_ExtendedString
    from OCP.XCAFDoc import XCAFDoc_DocumentTool
    from OCP.TDF import TDF_ChildIterator, TDF_Label
    from OCP.TDataStd import TDataStd_Name
    from OCP.GProp import GProp_GProps
    from OCP.BRepGProp import BRepGProp
    from OCP.TopLoc import TopLoc_Location
    for f in sys.argv[3:]:
        doc = TDocStd_Document(TCollection_ExtendedString('d')); r = STEPCAFControl_Reader(); r.SetNameMode(True); r.ReadFile(f); r.Transfer(doc)
        st = XCAFDoc_DocumentTool.ShapeTool_s(doc.Main()); cnt = {}
        def name(l):
            a = TDataStd_Name(); return a.Get().ToExtString() if l.FindAttribute(TDataStd_Name.GetID_s(), a) else '?'
        def walk(l, det):
            if st.IsReference_s(l):
                t = TDF_Label(); st.GetReferredShape_s(l, t); det *= np.sign(st.GetLocation_s(l).Transformation().ScaleFactor()); l = t
            if st.IsAssembly_s(l):
                it = TDF_ChildIterator(l)
                while it.More():
                    if st.IsComponent_s(it.Value()): walk(it.Value(), det)
                    it.Next()
            else:
                g, a = GProp_GProps(), GProp_GProps(); sh = st.GetShape_s(l); BRepGProp.VolumeProperties_s(sh, g); BRepGProp.SurfaceProperties_s(sh, a)
                k = (name(l), round(g.Mass(), 0), round(a.Mass(), 0), int(det)); cnt[k] = cnt.get(k, 0) + 1
        it = TDF_ChildIterator(st.Label())
        while it.More():
            if st.IsFree_s(it.Value()) and st.IsShape_s(it.Value()): walk(it.Value(), 1)
            it.Next()
        print('--', pathlib.Path(f).name)
        for k, v in sorted(cnt.items()):
            hit = [n for n, m in L.items() if abs(m.volume - k[1]) < max(3, .004 * k[1]) and abs(m.area - k[2]) < max(5, .01 * k[2])]
            print(v, k, '=>', hit)

**English** | [한국어](README.ko.md)

# Regeneration scripts

Source: https://github.com/axsystemshq/kryakva (commit `a355eb6`). Requires: `pip install numpy scipy trimesh manifold3d shapely networkx cadquery-ocp cairosvg`

1. `export_from_3mf.py microduck-p2s-0.4.3mf OUT/` : extracts an STL for each part from the source 3MF, keeping the print orientation (35 types, 52 pieces in total)
2. `verify.py microduck-p2s-0.4.3mf OUT/ assembly.step assembly_rollers.step` : checks mirroring, quantities and shapes against the STEP files
3. `make_no_tpu_parts.py ASM/ OUT/ print/` : generates the EVA shoes, beak spacer, O-ring wheels, test pieces and cutting template (ASM = meshes extracted from the STEP in assembly coordinates; see the header of the script for file names)
4. `build_a1_3mf.py APPIMAGE_FOLDER print/ WORK/` : generates the A1 projects with the Bambu Studio command line and checks slicing

`make_pollen_feet.py MICRODUCK_RL/ KRYAKVA/ print/` : makes the feet and TPU soles from Pollen's outer surface and kryakva's ankle joint. It also needs `mujoco`. Put the EVA shoes and test pieces in `print/eva-shoe/`.

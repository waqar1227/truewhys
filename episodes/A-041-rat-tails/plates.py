"""A-041 Style T background plates (3D toon sets from lib/sets41.py), vertical 1080x1920. Static plates; make.py adds 2D camera moves,
the 2D cast (cast v2.2 + lib/flat_rat.py) and labels. *_bg = set without the foreground, *_fg = foreground only (transparent PNG).
Local preview:   /opt/c3d/bin/python episodes/A-041-rat-tails/plates.py plates_lo 360 640 16
Kaggle final:    blender -b --python plates.py -- <out_dir> 1080 1920 128 --gpu [--only key1,key2]
"""
import sys, os, time
HERE = os.path.dirname(os.path.abspath(__file__))
for p in (os.path.join(HERE, "..", "..", "lib"), HERE):
    if os.path.isdir(p):
        sys.path.insert(0, p)

OFFICE = ((0, -4.0, 1.35), (0, 1.2, 1.3), 22)
DESK = ((-0.3, -1.75, 1.08), (0.15, 0.4, 0.98), 30)          # low over the desk top: rat's-eye macro (hook / loop)
OFFICIAL = ((0.0, -2.3, 1.45), (0.0, 1.0, 1.45), 30)         # medium on the official behind the desk
SEWER = ((0.8, -3.0, 0.5), (0.0, 4.0, 0.75), 20)
STREET = ((0.6, -7.5, 1.7), (0.0, 6.0, 2.4), 24)
GUTTER = ((1.75, -1.9, 0.3), (2.0, 1.5, 0.05), 22)
FARM = ((0.2, -5.5, 1.3), (0.4, 2.0, 1.0), 26)
PLATES = {
    # key: (set, variant, (pos, tgt, lens), dof_focus_distance or None)
    "office_bg": ("bounty", "day_bg", OFFICE, None),
    "office_fg": ("bounty", "day_fg", OFFICE, None),
    "desk": ("bounty", "day", DESK, 1.9),
    "official_bg": ("bounty", "day_bg", OFFICIAL, None),
    "official_fg": ("bounty", "day_fg", OFFICIAL, None),
    "sewer": ("sewer", "lamp", SEWER, None),
    "street": ("street", "noon", STREET, None),
    "gutter": ("street", "noon", GUTTER, 1.9),
    "farm": ("farm", "dusk", FARM, None),
}

# plates seen through a strong 2D zoom are rendered larger (make.py scales any plate to the frame width)
SCALE = {"desk": 1.5, "official_bg": 1.5, "official_fg": 1.5, "office_bg": 1.25, "office_fg": 1.25, "farm": 1.25, "gutter": 1.25}


def render(out, W0, H0, spp, gpu=False, only=None):
    import bpy
    from mathutils import Vector
    import sets, sets41  # noqa
    os.makedirs(out, exist_ok=True)
    for key, (set_id, variant, (pos, tgt, lens), dof) in PLATES.items():
        if only and key not in only:
            continue
        dst = os.path.join(out, key + ".png")
        if os.path.exists(dst):
            continue
        t0 = time.time()
        W, H = int(W0 * SCALE.get(key, 1.0)), int(H0 * SCALE.get(key, 1.0))
        cam = sets.build(set_id, variant)
        sets.setup_render(W, H, spp, gpu)
        if variant.endswith("_fg"):
            bpy.context.scene.render.film_transparent = True
            bpy.context.scene.render.image_settings.color_mode = "RGBA"
        cam.location = pos
        cam.rotation_euler = (Vector(tgt) - Vector(pos)).to_track_quat("-Z", "Y").to_euler()
        cam.data.sensor_fit = "VERTICAL" if H > W else "HORIZONTAL"
        cam.data.sensor_height = 36.0
        cam.data.lens = lens
        if dof:
            cam.data.dof.use_dof = True
            cam.data.dof.focus_distance = dof
            cam.data.dof.aperture_fstop = 2.8
        bpy.context.scene.render.filepath = dst
        bpy.ops.render.render(write_still=True)
        print(f"PLATE {key} {time.time() - t0:.1f}s", flush=True)


if __name__ == "__main__":
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    out, W, H, spp = args[0], int(args[1]), int(args[2]), int(args[3])
    only = None
    if "--only" in args:
        only = set(args[args.index("--only") + 1].split(","))
    if not os.path.isabs(out):
        out = os.path.join(HERE, out)
    render(out, W, H, spp, gpu="--gpu" in args, only=only)

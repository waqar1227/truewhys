"""A-036 Style T background plates (3D toon sets from lib/sets36.py), vertical 1080x1920. Static plates; make.py adds 2D camera moves,
the 2D cast (cast v2.2) and labels. *_bg = set without the foreground, *_fg = foreground only (transparent PNG).
Local preview:   /opt/c3d/bin/python episodes/A-036-knuckle-test/plates.py plates_lo 360 640 16
Kaggle final:    blender -b --python plates.py -- <out_dir> 1080 1920 128 --gpu [--only key1,key2]
"""
import sys, os, time
HERE = os.path.dirname(os.path.abspath(__file__))
for p in (os.path.join(HERE, "..", "..", "lib"), HERE):
    if os.path.isdir(p):
        sys.path.insert(0, p)

KITCHEN = ((0, -2.7, 1.3), (0, 1.0, 1.08), 31)
OFFICE = ((0, -2.5, 1.35), (0, 1.2, 1.15), 31)
PLATES = {
    # key: (set, variant, (pos, tgt, lens))
    "kitchen_bg": ("kitchen", "morning_bg", KITCHEN),
    "kitchen_fg": ("kitchen", "morning_fg", KITCHEN),
    "office_day_bg": ("office", "day_bg", OFFICE),
    "office_day_fg": ("office", "day_fg", OFFICE),
    "office_dusk_bg": ("office", "dusk_bg", OFFICE),
    "office_dusk_fg": ("office", "dusk_fg", OFFICE),
    "xray": ("xray", "on", ((0.25, -1.1, 1.42), (0, 2.0, 1.38), 30)),
    "mri": ("mri", "day", ((1.9, -3.2, 1.55), (0, -0.2, 1.0), 26)),
    "joint_closed": ("joint", "closed", ((0, -6.2, 0.2), (0, 0, 0.1), 30)),
    "joint_bubble": ("joint", "bubble", ((0, -6.2, 0.2), (0, 0, 0.1), 30)),
    "hall": ("hall", "day", ((0, -1.6, 3.5), (0, 7.9, 1.9), 24)),
}


def render(out, W, H, spp, gpu=False, only=None):
    import bpy
    from mathutils import Vector
    import sets, sets36  # noqa
    os.makedirs(out, exist_ok=True)
    for key, (set_id, variant, (pos, tgt, lens)) in PLATES.items():
        if only and key not in only:
            continue
        dst = os.path.join(out, key + ".png")
        if os.path.exists(dst):
            continue
        t0 = time.time()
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

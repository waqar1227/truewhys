"""A-039 Style T background plates (3D toon sets from lib/sets39.py), vertical 1080x1920. Static plates; make.py adds 2D camera moves,
the 2D cast (cast v2.2) and labels. *_bg = set without the foreground, *_fg = foreground only (transparent PNG).
Local preview:   /opt/c3d/bin/python episodes/A-039-fake-town/plates.py plates_lo 360 640 16
Kaggle final:    blender -b --python plates.py -- <out_dir> 1080 1920 128 --gpu [--only key1,key2]
"""
import sys, os, time
HERE = os.path.dirname(os.path.abspath(__file__))
for p in (os.path.join(HERE, "..", "..", "lib"), HERE):
    if os.path.isdir(p):
        sys.path.insert(0, p)

OFFICE = ((0, -4.3, 1.3), (0, 1.4, 1.42), 20)
OFFICE_MED = ((-0.15, -2.6, 1.42), (-0.1, 0.6, 1.3), 24)
LAW = ((0, -4.2, 1.4), (0, 1.5, 1.3), 22)
ROAD_HI = ((3.4, -6.5, 10.5), (1.3, 0.9, 0.3), 28)
ROAD_EYE = ((-1.2, -5.5, 1.4), (1.6, 1.6, 1.3), 26)
PLATES = {
    # key: (set, variant, (pos, tgt, lens))
    "office_bg": ("mapoffice", "day_bg", OFFICE),
    "office_fg": ("mapoffice", "day_fg", OFFICE),
    "officemed_bg": ("mapoffice", "day_bg", OFFICE_MED),
    "officemed_fg": ("mapoffice", "day_fg", OFFICE_MED),
    "table_day": ("maptable", "day", ((0, 0, 3.1), (0, 0.0001, 0.8), 30)),
    "road_empty_hi": ("road", "empty", ROAD_HI),
    "road_empty_eye": ("road", "empty", ROAD_EYE),
    "road_agloe_hi": ("road", "agloe", ROAD_HI),
    "road_agloe_eye": ("road", "agloe", ROAD_EYE),
    "law_bg": ("lawoffice", "day_bg", LAW),
    "law_fg": ("lawoffice", "day_fg", LAW),
    "records": ("records", "day", ((0, -1.0, 2.2), (0, 0.15, 0.8), 30)),
}


# plates seen through a strong 2D zoom are rendered larger (make.py scales any plate to the frame width)
SCALE = {"table_day": 2.0, "road_agloe_eye": 2.0, "officemed_bg": 1.5, "officemed_fg": 1.5, "office_bg": 1.5, "office_fg": 1.5,
         "records": 1.5, "law_bg": 1.25, "law_fg": 1.25}


def render(out, W0, H0, spp, gpu=False, only=None):
    import bpy
    from mathutils import Vector
    import sets, sets39  # noqa
    os.makedirs(out, exist_ok=True)
    for key, (set_id, variant, (pos, tgt, lens)) in PLATES.items():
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

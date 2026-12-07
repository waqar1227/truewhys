"""A-038 Style T background plates (3D toon sets from lib/sets38.py), vertical 1080x1920 (dummies: transparent cut-outs).
Static plates; make.py adds 2D camera moves, the 2D cast (cast v2.2 + acting pack) and labels.
Local preview:   /opt/c3d/bin/python episodes/A-038-ghost-army/plates.py plates_lo 360 640 16
Kaggle final:    blender -b --python plates.py -- <out_dir> 1080 1920 128 --gpu [--only key1,key2]
"""
import sys, os, time
HERE = os.path.dirname(os.path.abspath(__file__))
for p in (os.path.join(HERE, "..", "..", "lib"), HERE):
    if os.path.isdir(p):
        sys.path.insert(0, p)

ROAD = ((0.4, -6.0, 1.15), (0, 8.0, 1.7), 22)
ROAD_CU = ((1.2, -2.5, 1.3), (-1.2, 6.0, 1.5), 30)       # tighter, looking slightly left (Frenchmen side)
SIDE = ((0, -11, 1.3), (0, 0, 1.15), 50)
TQ = ((6.5, -8.5, 2.4), (0, 0, 1.1), 50)
PLATES = {
    # key: (set, variant, (pos, tgt, lens), (W, H) override or None)
    "road_morning": ("road", "morning", ROAD, None),
    "road_cu": ("road", "morning", ROAD_CU, None),
    "road_night": ("road", "night", ROAD, None),
    "meadow_dusk": ("meadow", "dusk", ((0, -14, 7.5), (0, 6, 0.6), 24), None),
    "meadow_dawn": ("meadow", "dawn", ((0, -14, 7.5), (0, 6, 0.6), 24), None),
    "meadow_low": ("meadow", "dusk", ((1.5, -9.5, 1.2), (0, 4, 1.6), 24), None),
    "truck": ("truck", "dusk", ((-3.6, -7.2, 0.8), (0, 0, 1.9), 24), None),
    "tent": ("tent", "night", ((0, -3.2, 1.35), (0, 1.0, 1.15), 22), None),
    "archive": ("archive", "day", ((0, -3.6, 1.45), (0, 1.5, 1.15), 24), None),
}
for kind, views in (("tank", ("side", "3q")), ("truck", ("side",)), ("cannon", ("side",))):
    for state in ("full", "sag", "flat"):
        for v in views:
            if kind == "tank" and v == "3q" and state == "sag":
                continue
            PLATES[f"dummy_{kind}_{state}_{v}"] = ("dummy", f"{kind}_{state}_{v}", SIDE if v == "side" else TQ, (1600, 900))


def render(out, W, H, spp, gpu=False, only=None):
    import bpy
    from mathutils import Vector
    import sets, sets38  # noqa
    os.makedirs(out, exist_ok=True)
    for key, (set_id, variant, (pos, tgt, lens), wh) in PLATES.items():
        if only and key not in only:
            continue
        dst = os.path.join(out, key + ".png")
        if os.path.exists(dst):
            continue
        t0 = time.time()
        cam = sets.build(set_id, variant)
        w, h = (W, H) if wh is None else (int(wh[0] * W / 1080), int(wh[1] * W / 1080))
        sets.setup_render(w, h, spp, gpu)
        if set_id == "dummy":
            bpy.context.scene.render.film_transparent = True
            bpy.context.scene.render.image_settings.color_mode = "RGBA"
        cam.location = pos
        cam.rotation_euler = (Vector(tgt) - Vector(pos)).to_track_quat("-Z", "Y").to_euler()
        cam.data.sensor_fit = "VERTICAL" if h > w else "HORIZONTAL"
        cam.data.sensor_height = 36.0; cam.data.sensor_width = 36.0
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

"""Blender 5.3 -> Godot 4 standardization, preview render, and mesh/rig audit script.

Usage (headless CLI):
  "C:\\Program Files\\Blender Foundation\\Blender 5.3\\blender.exe" --background \\
      --python .agents/skills/sorcerous-3d-pipeline/scripts/blender_godot_pipeline.py -- refine \\
      --input assets/staging/tripo/ground_minion/ground_minion_raw.glb \\
      --blend-out assets/source_blend/enemies/ground_minion.blend \\
      --glb-out assets/models/enemies/ground_minion.glb \\
      --preview-out assets/staging/previews/ground_minion_preview.png \\
      --report-out assets/staging/reports/ground_minion_audit.json \\
      --target-height 1.7 --pivot bottom --max-tris 6000
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

import bpy
from mathutils import Vector


def clear_scene() -> None:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 1.0


def load_input(input_path: Path) -> None:
    ext = input_path.suffix.lower()
    if ext == ".blend":
        bpy.ops.wm.open_mainfile(filepath=str(input_path))
        bpy.context.scene.unit_settings.system = "METRIC"
        bpy.context.scene.unit_settings.scale_length = 1.0
        return

    clear_scene()
    if ext in {".glb", ".gltf"}:
        bpy.ops.import_scene.gltf(filepath=str(input_path))
    elif ext == ".fbx":
        bpy.ops.import_scene.fbx(filepath=str(input_path))
    elif ext == ".obj":
        bpy.ops.wm.obj_import(filepath=str(input_path))
    else:
        raise ValueError(f"Unsupported input format: {ext}")


def get_mesh_objects() -> list[bpy.types.Object]:
    return [obj for obj in bpy.context.scene.objects if obj.type == "MESH"]


def get_root_objects() -> list[bpy.types.Object]:
    return [
        obj
        for obj in bpy.context.scene.objects
        if obj.parent is None and obj.type in {"MESH", "ARMATURE", "EMPTY"}
    ]


def compute_world_bounds(meshes: list[bpy.types.Object]) -> tuple[Vector, Vector]:
    bpy.context.view_layer.update()
    min_v = Vector((float("inf"), float("inf"), float("inf")))
    max_v = Vector((float("-inf"), float("-inf"), float("-inf")))
    found = False
    for obj in meshes:
        eval_deps = bpy.context.evaluated_depsgraph_get()
        eval_obj = obj.evaluated_get(eval_deps)
        mesh = eval_obj.to_mesh()
        try:
            mw = eval_obj.matrix_world
            for v in mesh.vertices:
                wv = mw @ v.co
                min_v.x = min(min_v.x, wv.x)
                min_v.y = min(min_v.y, wv.y)
                min_v.z = min(min_v.z, wv.z)
                max_v.x = max(max_v.x, wv.x)
                max_v.y = max(max_v.y, wv.y)
                max_v.z = max(max_v.z, wv.z)
                found = True
        finally:
            eval_obj.to_mesh_clear()

    if not found:
        return Vector((0.0, 0.0, 0.0)), Vector((0.0, 0.0, 0.0))
    return min_v, max_v


def apply_all_transforms() -> None:
    if bpy.context.mode != "OBJECT":
        bpy.ops.object.mode_set(mode="OBJECT")
    bpy.ops.object.select_all(action="DESELECT")
    targets = [o for o in bpy.context.scene.objects if o.type in {"MESH", "ARMATURE", "EMPTY"}]
    if not targets:
        return
    for o in targets:
        o.select_set(True)
    bpy.context.view_layer.objects.active = targets[0]
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    bpy.ops.object.select_all(action="DESELECT")
    bpy.context.view_layer.update()


def normalize_height_and_pivot(target_height: float | None, pivot: str) -> None:
    meshes = get_mesh_objects()
    if not meshes:
        return

    min_v, max_v = compute_world_bounds(meshes)
    height = max_v.z - min_v.z
    roots = get_root_objects()

    if target_height is not None and target_height > 0.0 and height > 1e-5:
        factor = target_height / height
        for r in roots:
            r.scale = (r.scale.x * factor, r.scale.y * factor, r.scale.z * factor)
        apply_all_transforms()
        min_v, max_v = compute_world_bounds(meshes)

    if pivot == "bottom":
        offset = Vector((-(min_v.x + max_v.x) * 0.5, -(min_v.y + max_v.y) * 0.5, -min_v.z))
    elif pivot == "center":
        offset = Vector(
            (
                -(min_v.x + max_v.x) * 0.5,
                -(min_v.y + max_v.y) * 0.5,
                -(min_v.z + max_v.z) * 0.5,
            )
        )
    else:
        offset = Vector((0.0, 0.0, 0.0))

    if offset.length > 1e-6:
        for r in roots:
            r.location += offset
        apply_all_transforms()


def count_triangles(meshes: list[bpy.types.Object]) -> int:
    total = 0
    deps = bpy.context.evaluated_depsgraph_get()
    for obj in meshes:
        eval_obj = obj.evaluated_get(deps)
        mesh = eval_obj.to_mesh()
        try:
            mesh.calc_loop_triangles()
            total += len(mesh.loop_triangles)
        finally:
            eval_obj.to_mesh_clear()
    return total


def enforce_triangle_budget(max_tris: int | None) -> list[str]:
    warnings: list[str] = []
    if max_tris is None or max_tris <= 0:
        return warnings

    meshes = get_mesh_objects()
    current_tris = count_triangles(meshes)
    if current_tris <= max_tris:
        return warnings

    has_armature = any(obj.type == "ARMATURE" for obj in bpy.context.scene.objects) or any(
        any(m.type == "ARMATURE" for m in obj.modifiers) for obj in meshes
    )
    if has_armature:
        warnings.append(
            f"Rigged asset has {current_tris} tris (> budget {max_tris}); skipped destructive DECIMATE to preserve skin weights. Use tripo_smart_low_poly_model or clean retopo."
        )
        return warnings

    ratio = max(0.05, min(1.0, (max_tris * 0.98) / float(current_tris)))
    for obj in meshes:
        bpy.ops.object.select_all(action="DESELECT")
        obj.select_set(True)
        bpy.context.view_layer.objects.active = obj
        mod = obj.modifiers.new(name="SorcerousBudgetDecimate", type="DECIMATE")
        mod.ratio = ratio
        bpy.ops.object.modifier_apply(modifier=mod.name)
    bpy.context.view_layer.update()
    return warnings


def render_preview(preview_out: Path) -> None:
    meshes = get_mesh_objects()
    if not meshes:
        return

    min_v, max_v = compute_world_bounds(meshes)
    center = (min_v + max_v) * 0.5
    extent = max((max_v - min_v).x, (max_v - min_v).y, (max_v - min_v).z, 0.25)

    scene = bpy.context.scene
    # Prefer fast Workbench/EEVEE render that works cleanly in headless Blender 5.3
    available_engines = {e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items}
    if "BLENDER_EEVEE_NEXT" in available_engines:
        scene.render.engine = "BLENDER_EEVEE_NEXT"
    elif "BLENDER_EEVEE" in available_engines:
        scene.render.engine = "BLENDER_EEVEE"
    else:
        scene.render.engine = "BLENDER_WORKBENCH"

    cam_data = bpy.data.cameras.new(name="AuditPreviewCam")
    cam_data.lens = 50.0
    cam_obj = bpy.data.objects.new("AuditPreviewCam", cam_data)
    scene.collection.objects.link(cam_obj)

    dist = extent * 2.1
    cam_obj.location = center + Vector((dist * 0.72, -dist * 0.72, extent * 0.55))
    direction = (center - cam_obj.location).normalized()
    cam_obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    scene.camera = cam_obj

    key_data = bpy.data.lights.new(name="AuditKeySun", type="SUN")
    key_data.energy = 3.5
    key_obj = bpy.data.objects.new("AuditKeySun", key_data)
    scene.collection.objects.link(key_obj)
    key_obj.rotation_euler = (math.radians(48.0), math.radians(-15.0), math.radians(35.0))

    rim_data = bpy.data.lights.new(name="AuditRimSun", type="SUN")
    rim_data.energy = 2.0
    rim_obj = bpy.data.objects.new("AuditRimSun", rim_data)
    scene.collection.objects.link(rim_obj)
    rim_obj.rotation_euler = (math.radians(120.0), math.radians(20.0), math.radians(-140.0))

    scene.render.resolution_x = 1024
    scene.render.resolution_y = 1024
    scene.render.film_transparent = False
    if scene.world is None:
        scene.world = bpy.data.worlds.new("AuditWorld")
    scene.world.color = (0.14, 0.14, 0.17)

    preview_out.parent.mkdir(parents=True, exist_ok=True)
    scene.render.filepath = str(preview_out)
    bpy.ops.render.render(write_still=True)

    # Remove temporary preview camera/lights so exported GLB & saved .blend stay pure
    for temp_obj in (cam_obj, key_obj, rim_obj):
        bpy.data.objects.remove(temp_obj, do_unlink=True)
    bpy.data.cameras.remove(cam_data, do_unlink=True)
    bpy.data.lights.remove(key_data, do_unlink=True)
    bpy.data.lights.remove(rim_data, do_unlink=True)


def build_audit_report(warnings: list[str] | None = None) -> dict:
    meshes = get_mesh_objects()
    armatures = [o for o in bpy.context.scene.objects if o.type == "ARMATURE"]
    min_v, max_v = compute_world_bounds(meshes)
    dims = max_v - min_v

    unapplied: list[str] = []
    has_all_uvs = bool(meshes)
    materials: set[str] = set()
    total_verts = 0

    for obj in meshes:
        total_verts += len(obj.data.vertices)
        if not obj.data.uv_layers:
            has_all_uvs = False
        for slot in obj.material_slots:
            if slot.material:
                materials.add(slot.material.name)
        sx, sy, sz = obj.scale
        if abs(sx - 1.0) > 1e-3 or abs(sy - 1.0) > 1e-3 or abs(sz - 1.0) > 1e-3:
            unapplied.append(f"{obj.name}: scale=({sx:.3f},{sy:.3f},{sz:.3f})")

    nla_tracks: list[str] = []
    for arm in armatures:
        if arm.animation_data and arm.animation_data.nla_tracks:
            for trk in arm.animation_data.nla_tracks:
                nla_tracks.append(trk.name)

    actions = [act.name for act in bpy.data.actions]

    return {
        "mesh_count": len(meshes),
        "vertex_count": total_verts,
        "triangle_count": count_triangles(meshes),
        "dimensions_m": {
            "x": round(dims.x, 4),
            "y": round(dims.y, 4),
            "z": round(dims.z, 4),
        },
        "bounds_m": {
            "min": [round(min_v.x, 4), round(min_v.y, 4), round(min_v.z, 4)],
            "max": [round(max_v.x, 4), round(max_v.y, 4), round(max_v.z, 4)],
        },
        "has_uvs": has_all_uvs,
        "unapplied_transforms": unapplied,
        "materials": sorted(materials),
        "armature_count": len(armatures),
        "bone_count": sum(len(a.data.bones) for a in armatures),
        "nla_tracks": nla_tracks,
        "actions": actions,
        "warnings": warnings or [],
    }


def export_godot_glb(glb_out: Path) -> None:
    glb_out.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.export_scene.gltf(
        filepath=str(glb_out),
        export_format="GLB",
        export_yup=True,
        export_apply=True,
        export_animations=True,
        export_cameras=False,
        export_lights=False,
    )


def parse_cli_args() -> argparse.Namespace:
    argv = sys.argv
    if "--" in argv:
        argv = argv[argv.index("--") + 1 :]
    else:
        argv = []

    parser = argparse.ArgumentParser(description="Sorcerous Blender 5.3 -> Godot 4 pipeline script.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_ref = sub.add_parser("refine", help="Normalize, decimate if needed, save .blend, export .glb, render preview, emit JSON report.")
    p_ref.add_argument("--input", required=True, help="Input .glb/.fbx/.obj/.blend file.")
    p_ref.add_argument("--blend-out", required=False, help="Output source .blend path.")
    p_ref.add_argument("--glb-out", required=True, help="Output Godot 4 .glb path.")
    p_ref.add_argument("--preview-out", required=False, help="Optional PNG turnaround preview path.")
    p_ref.add_argument("--report-out", required=True, help="Output JSON audit report path.")
    p_ref.add_argument("--target-height", type=float, default=None, help="Optional uniform target height in meters.")
    p_ref.add_argument("--pivot", choices=["bottom", "center", "keep"], default="bottom", help="Pivot placement rule.")
    p_ref.add_argument("--max-tris", type=int, default=None, help="Optional triangle budget ceiling.")

    p_aud = sub.add_parser("audit", help="Audit an existing .blend or .glb without modifying it.")
    p_aud.add_argument("--input", required=True, help="Input .blend/.glb/.fbx file.")
    p_aud.add_argument("--report-out", required=True, help="Output JSON audit report path.")

    return parser.parse_args(argv)


def main() -> int:
    args = parse_cli_args()
    in_path = Path(args.input).resolve()
    load_input(in_path)

    warnings: list[str] = []
    if args.cmd == "refine":
        apply_all_transforms()
        normalize_height_and_pivot(args.target_height, args.pivot)
        warnings = enforce_triangle_budget(args.max_tris)

        if args.preview_out:
            render_preview(Path(args.preview_out).resolve())

        if args.blend_out:
            blend_out = Path(args.blend_out).resolve()
            blend_out.parent.mkdir(parents=True, exist_ok=True)
            bpy.ops.wm.save_as_mainfile(filepath=str(blend_out))

        export_godot_glb(Path(args.glb_out).resolve())

    report = build_audit_report(warnings)
    report_out = Path(args.report_out).resolve()
    report_out.parent.mkdir(parents=True, exist_ok=True)
    report_out.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps({"ok": True, "triangle_count": report["triangle_count"], "report": str(report_out)}))
    return 0


if __name__ == "__main__":
    sys.exit(main())

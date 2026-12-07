---
name: sorcerous-3d-pipeline
description: >-
  End-to-end 3D asset generation and Godot 4 export pipeline for Sorcerous.
  Activate whenever generating, refining, rigging, animating, or exporting 3D
  models, characters, enemies, bosses, viewmodels, surface props, world structures,
  or VFX meshes using image generation, Tripo3D MCP, and Blender MCP.
---

# Sorcerous Two-Track 3D Asset Generation Pipeline

Follow this runbook whenever producing 3D assets for **Sorcerous**. Respect the studio role matrix in `AGENTS.md`:
- **Carbon (High)** (*Art Director & Auditor*): Approves concept silhouettes/palettes before Tripo3D generation and audits final preview renders + JSON mesh reports before merge.
- **Neon (High)** (*Concept Artist & 3D Pipeline Manager*): Authors concept briefs, drives Tripo3D MCP + Blender MCP stages, verifies rigs/animations/budgets, and prepares the audit package.
- **Neon (Medium)** (*Workhorse*): Executes procedural Blender `bpy` scripts (Track B props/world/VFX), Godot `.tscn` asset wrappers, collision/material wiring, and batch exports.

---

## 1. Track Selection Matrix

| Asset Class | Pipeline Track | Tools Used |
| :--- | :--- | :--- |
| **Enemies & Bosses** (`GroundMinion`, `FlyingScout`, `SealGuardian`, `FinalBoss`) | **Track A** | `image-generator` ➔ `tripo` MCP ➔ `blender` MCP ➔ `.glb` |
| **First-Person Viewmodel Rig** (casting hands, ornate floating Spellbook) | **Track A** | `image-generator` ➔ `tripo` MCP ➔ `blender` MCP ➔ `.glb` |
| **Complex Sculpted Props** (Planetary Seal shrines, carved statues, organic growths) | **Track A** | `image-generator` ➔ `tripo` MCP ➔ `blender` MCP ➔ `.glb` |
| **Simple Props & Pooled Debris** (boulders, rock shards, crystal spires, pillars, deadwood) | **Track B** | `blender` MCP directly ➔ `.glb` |
| **World & Architectural Blocks** (core shell cages, altar plinths, rune rings) | **Track B** | `blender` MCP directly ➔ `.glb` |
| **Spell & Combat VFX Meshes** (beam cylinders/cones, clash spheres, hex domes, ritual sigils, shockwaves) | **Track B** | `blender` MCP directly ➔ `.glb` |

---

## 2. Track A Procedure: Image Generation ➔ Tripo3D MCP ➔ Blender MCP

### Stage A1 — Dark Anime Concept Sheet (`image-generator` Subagent)
1. Invoke `image-generator` (`invoke_subagent(TypeName="image-generator", Role="Concept Sheet Generator", Prompt=...)`) with these mandatory prompt constraints so Tripo3D reconstructs clean 3D geometry:
   - **Background**: Solid flat neutral mid-grey (`#808080`), zero scenery, zero floor plane, zero cast ground shadow, zero floating particles or aura VFX around the subject.
   - **Framing & Pose**: Full subject centered with ~10% margin; **clean symmetrical A-pose** with separated arms/legs/fingers for riggable characters, or crisp 3/4 front isometric view with flat grounded base for complex props.
   - **Style**: Dark Anime (*Jujutsu Kaisen* / *Solo Leveling* aesthetic), bold readable silhouette, clean diffuse material blocks with minimal baked specular highlights.
   - *(Optional Multiview)*: For hero bosses/guardians, generate matching `front` and `back` (or `left`/`right`) sheets for `tripo_multiview_to_model`.
2. Copy the approved concept PNG to `assets/concepts/<category>/<slug>_front.png`.
3. **Gate**: Ensure **Carbon (High)** approves silhouette and Dark Anime readability before spending Tripo3D credits.

### Stage A2 — Tripo3D MCP Reconstruction & Optional Base Rig (`tripo` MCP)
> **Security & Fidelity Guardrail**: Never echo signed `upload_url`, `required_headers`, `object_key`, or signed `model_url`/`download_url` strings into chat or terminal stdout. Always route binary HTTP PUT/GET calls through [tripo_io.py](./scripts/tripo_io.py), which deletes temporary grant/URL files automatically.

1. **Inspect exact byte size & MIME type**:
   ```powershell
   python .agents/skills/sorcerous-3d-pipeline/scripts/tripo_io.py inspect-image assets/concepts/<category>/<slug>_front.png
   ```
2. **Request upload grant**:
   Call `call_mcp_tool(ServerName="tripo", ToolName="tripo_create_image_upload_grant", Arguments={"content_type": "image/png", "size_bytes": <exact_bytes>})`.
3. **Upload image bytes silently**:
   Write the grant JSON (`upload_url` and `required_headers`) to `assets/staging/.grants/<slug>_grant.json` via `write_file`, then run:
   ```powershell
   python .agents/skills/sorcerous-3d-pipeline/scripts/tripo_io.py put-upload --file assets/concepts/<category>/<slug>_front.png --grant-file assets/staging/.grants/<slug>_grant.json
   ```
   *(The script uploads exact bytes and auto-deletes `<slug>_grant.json`.)*
4. **Submit 3D reconstruction task**:
   Call `tripo_image_to_model` (or `tripo_multiview_to_model` when multi-angle views exist) passing `image_key: <grant.object_key>` and a deterministic `idempotency_key` (`"sorcerous-<slug>-mesh-v1"`):
   - **Game-ready low/mid-poly default**: `family: "smart_mesh"`, `model_version: "Nexus-v2.0-20260801"`, `quad: false` (triangles for direct GLB delivery, or `quad: true` when Blender subdivision/edit-loop work is planned), `face_limit: <target_budget>`, `texture: true`, `pbr: true`, `delight: true`.
   - **High-detail sculpt + bake path** (Final Boss / hero shrines): `family: "hd"`, `model_version: "v3.1-20260211"`, `texture: true`, `pbr: true`, `delight: true`, followed by `tripo_smart_low_poly_model` (`do_bake: true`, `quad: false`, `face_limit: <budget>`) if needed.
   - Poll `tripo_get_model_task(task_id=...)` until terminal success and capture `model_id = task.model_ids[0]`.
5. **Optional Tripo Auto-Rig & Preset Motions** *(for standard biped/quadruped/avian enemies)*:
   - Call `tripo_rig_model(idempotency_key="sorcerous-<slug>-rig-v1", source_model_id=model_id, topology="biped"|"quadruped"|"avian"|...)` and poll `tripo_get_model_task` to get `rigged_model_id`.
   - If baseline locomotion clips help bootstrap Blender animation, query `tripo_list_motion_presets(topology=...)`, call `tripo_retarget_model`, and bake via `tripo_export_model(format="glb", animations=[...])`.
6. **Download raw Tripo asset to staging**:
   - Call `tripo_get_model_asset(model_id=...)` first: if `model_url` already matches `.glb` (or `.fbx` for quad topology) and no baked retarget clips are needed, download `model_url` directly without consuming `tripo_export_model` quota.
   - Write `{"url": "<signed_url>"}` to `assets/staging/.grants/<slug>_dl.json` and run:
     ```powershell
     python .agents/skills/sorcerous-3d-pipeline/scripts/tripo_io.py download --url-file assets/staging/.grants/<slug>_dl.json --out assets/staging/tripo/<slug>/<slug>_raw.glb
     ```

### Stage A3 — Blender MCP Refinement, Animations & Godot Export (`blender` MCP)
1. **Connection Mode Check**:
   - **Interactive Mode** (`localhost:9876` active in Blender 5.3): Use `get_objects_summary`, `execute_blender_code`, and `render_viewport_to_path`.
   - **Headless / CLI Mode** (always available, even if the Blender GUI addon server is not started): Use `execute_blender_code_for_cli` on an existing `.blend` file, or run [blender_godot_pipeline.py](./scripts/blender_godot_pipeline.py) via `"C:\Program Files\Blender Foundation\Blender 5.3\blender.exe" --background`.
2. **Refine & Animate in Blender**:
   - Normalize physical height in meters (e.g., `GroundMinion` `1.7m`, `SealGuardian` `2.6m`, `FinalBoss` `3.2m`, `PlanetarySeal` `4.5m`).
   - Snap pivot (`bottom` `(0,0,0)` for grounded actors/props; `center` for aerial scouts/orbs) and orient facing **`-Z`**.
   - Author or polish animation Actions pushed down to **NLA Tracks** with canonical Godot names:
     - Enemies/Boss: `idle`, `move`, `cast_windup`, `cast_release`, `beam_channel`, `hit_stagger`, `death`.
     - First-Person Viewmodel: `idle_float`, `charge_aura`, `cast_kinetic_l`, `cast_kinetic_r`, `beam_brace`, `ritual_channel`, `page_flip`.
   - Ensure diffuse/albedo textures are unbaked-light (`delight=true`) and emit channels (eyes, runes, magma cracks) use clean emission masks/slots ready for Dark Anime HDR bloom in Godot.
3. **Run automated Standardization, `.blend` Save, `.glb` Export, Preview Render & Audit JSON**:
   ```powershell
   & "C:\Program Files\Blender Foundation\Blender 5.3\blender.exe" --background --python .agents/skills/sorcerous-3d-pipeline/scripts/blender_godot_pipeline.py -- refine `
     --input assets/staging/tripo/<slug>/<slug>_raw.glb `
     --blend-out assets/source_blend/<category>/<slug>.blend `
     --glb-out assets/models/<category>/<slug>.glb `
     --preview-out assets/staging/previews/<slug>_preview.png `
     --report-out assets/staging/reports/<slug>_audit.json `
     --target-height <meters> `
     --pivot bottom `
     --max-tris <budget>
   ```

---

## 3. Track B Procedure: Direct Blender MCP (Simple Props, World, VFX Meshes)

Skip `image-generator` and `tripo` entirely. Author clean procedural/modifier-driven meshes directly in Blender 5.3:

1. **Modeling Guidelines by Sub-Type**:
   - **Pooled Debris & Simple Crust Props (`150–1,200` tris)**: Use icosphere/cube primitives + `VORONOI` displacement / planar bisect / `BEVEL` + `DECIMATE` modifiers for crisp angular Dark Anime rock facets that cel-shade cleanly. Pivot = `bottom` for static crust props (`SurfacePropRegistry`), `center` for `DebrisPool` tumbling `RigidBody3D` boulders.
   - **World & Seal Geometry (`500–4,000` tris)**: Clean hard-surface plinths, concentric rotating rune rings, and fractured core shell plates with sharp crease normals.
   - **Spell & Combat VFX Meshes (`64–1,500` tris, clean 0–1 UV unwrap for shader scrolling)**:
     - *Energy Beam Core & Outer Sheath*: Open-ended cylinder/tapered cone starting at `(0, 0, 0)` and extending `1.0m` along `-Z` (scaled dynamically along `Z` in Godot), with straight `U`/`V` grid UVs for axial scroll shaders.
     - *Beam Struggle Clash Sphere & Nova*: Quad-sphere / geodesic sphere centered at `(0, 0, 0)` with uniform polar-safe or triplanar-ready UVs.
     - *Barrier Dome*: Hemispherical icosphere (`Z >= 0`, pivot at base `(0, 0, 0)`) with edge-beveled dual/hex faces for arcane ward shaders.
     - *Ritual Sigil*: Low-poly concentric ring/disc mesh at `Y/Z = 0` slightly offset above surface tangent to prevent z-fighting.
2. **Save, Export & Render Preview**:
   - Save source `.blend` to `assets/source_blend/<category>/<slug>.blend`.
   - Run [blender_godot_pipeline.py](./scripts/blender_godot_pipeline.py) (`refine` or `audit`) to apply transforms, enforce triangle budgets, export `assets/models/<category>/<slug>.glb`, render `assets/staging/previews/<slug>_preview.png`, and emit `assets/staging/reports/<slug>_audit.json`.

---

## 4. Mandatory Validation & Carbon (High) Audit Checklist

Before marking any 3D asset complete:
1. Read `assets/staging/reports/<slug>_audit.json` and confirm:
   - `triangle_count` is within the `AGENTS.md` budget for its class.
   - `unapplied_transforms` is `[]` (`scale == [1.0, 1.0, 1.0]`).
   - `has_uvs` is `true` on all textured/VFX meshes.
   - `pivot_check` matches `bottom` (`min_z ≈ 0.0`) or `center` as required.
   - Required NLA animation tracks appear in `nla_tracks` / `actions` for animated rigs.
2. Inspect `assets/staging/previews/<slug>_preview.png` via `read_file` and have **Carbon (High)** (*Art Director / Auditor*) sign off on silhouette, Dark Anime readability, and Godot 4 readiness.

# Sorcerous — Workspace Agent Rules & 3D Pipeline Mandate

These rules are **always active** for every conversation, subagent, workflow, and `/swarm` worker operating in `sorcerous`.

---

## 1. Mandatory Model & Role Matrix

Always route responsibilities according to this three-tier studio roster:

| Model | Studio Roles | Core Ownership & Boundaries |
| :--- | :--- | :--- |
| **Carbon (High)**<br>*(Gemini 4 Carbon (High))* | **Lead Game Designer**<br>**Art Director**<br>**Auditor** | • **Game Design**: Owns `game-design.md`, core feel, Spellbook balance, encounter pacing, and design lock-ins.<br>• **Art Direction**: Owns Dark Anime visual identity (*JJK* × *Solo Leveling* × *Namek at Dusk*), silhouette/palette briefs, cel-shader readability, and visual sign-off on all generated concepts & 3D assets.<br>• **Audit**: Audits code & assets against `architecture.md`, `implementation-plan.md` exit gates, and hard 60 FPS / pooling budgets before phase sign-off.<br>• **Boundary**: Delegate bulk coding, test authoring, and raw asset plumbing rather than churning boilerplate directly. |
| **Neon (High)**<br>*(Gemini 4 Neon (High))* | **Reviewer, Test Creator & Fixer**<br>**Concept Artist & 3D Pipeline Manager** | • **Engineering QA**: Reviews all `Neon (Medium)` diffs for strict GDScript typing, Jolt/`godot_voxel` traps, pole math, and object-pool leaks; authors & runs unit tests and stress benchmarks (`scenes/benchmarks/`); fixes defects uncovered during review/testing.<br>• **Concept Art & 3D Pipeline**: Authors Dark Anime concept prompts, drives `image-generator` → Tripo3D MCP → Blender MCP (Track A) and direct Blender MCP (Track B), validates mesh stats/rigs/GLBs, and submits preview renders + JSON mesh audits to **Carbon (High)** for Art Direction sign-off. |
| **Neon (Medium)**<br>*(Gemini 4 Neon (Medium))* | **Workhorse** | • **Implementation Engine**: Executes well-scoped implementation tasks—strictly-typed GDScript systems, `.tscn` scenes, `.tres` Spellbook component resources, shaders, UI wiring, pooling plumbing, batch Blender `bpy` scripts, and refactors. |

---

## 2. How to Enforce Model Routing in Antigravity

### A. In `/swarm` Sessions (Exact Model Pinning — Preferred for Multi-Role Execution)
The user has explicitly mandated per-role models (`Carbon (High)`, `Neon (High)`, `Neon (Medium)`), which activates the user-specified model exception in `/swarm`.
1. At swarm startup, **always** run `swarm{action:"models", all:true}` to inspect exact available model names/IDs and quota.
2. Pin `model:` explicitly on every `swarm{action:"add", ...}` call using the matching model from `models`:
   - **Carbon (High)**: Coordinator + any dedicated `designer`, `art-director`, or `auditor` worker.
   - **Neon (High)**: `reviewer`, `tester-fixer`, `concept-artist`, and `pipeline-3d` workers.
   - **Neon (Medium)**: `workhorse` (or subsystem-named implementation workers such as `planet-voxel`, `spell-compiler`, `vfx-builder`).
3. When kicking off a multi-file phase, vertical slice, or multi-asset batch outside `/swarm`, proactively remind the user they can invoke `/swarm` for exact parallel `Carbon (High)` + `Neon (High)` + `Neon (Medium)` model pinning.

### B. In Standard Sessions (`invoke_subagent` / `run_workflow`)
Platform subagent tools (`invoke_subagent` and `run_workflow`) accept tier aliases (`"inherit"`, `"pro"`, `"flash"`, `"flash_lite"`):
- When the main conversation runs on **Carbon (High)**, handle **Lead Game Designer, Art Director, and Auditor** responsibilities directly in the main agent (or via `TypeName: "lead-auditor"`, `Model: "inherit"`).
- Delegate **Reviewer, Test Creator & Fixer** to `TypeName: "reviewer-tester"` with `Model: "pro"`.
- Delegate **Concept Artist & 3D Pipeline Manager** to `TypeName: "art-3d-manager"` with `Model: "pro"`.
- Delegate **Workhorse** implementation to `TypeName: "workhorse"` with `Model: "flash"`.
- Load the **`sorcerous-team-orchestration`** skill (`.agents/skills/sorcerous-team-orchestration/SKILL.md`) when orchestrating multi-step pipelines or `/swarm` rosters.
- Never silently switch models on quota/capacity errors; report the error to the user first.

### C. Mandatory Delivery & Sign-Off Chains
- **Code & Gameplay Features**:
  `Carbon (High)` *(design/contract brief)* ➔ `Neon (Medium)` *(implement)* ➔ `Neon (High)` *(code review + write/run tests + fix issues)* ➔ `Carbon (High)` *(final architecture & perf-gate audit)*.
- **3D & Visual Assets**:
  `Carbon (High)` *(art direction brief)* ➔ `Neon (High)` *(concept generation & 3D pipeline management; delegates routine `bpy`/scene wiring to `Neon (Medium)` as needed)* ➔ `Carbon (High)` *(audit preview render + poly/pivot/rig JSON report)*.

---

## 3. Mandatory Two-Track 3D Asset Generation Pipeline

Always read and follow the **`sorcerous-3d-pipeline`** skill (`.agents/skills/sorcerous-3d-pipeline/SKILL.md`) whenever creating, refining, rigging, animating, or exporting 3D assets.

### Track A — Enemies, Bosses, Viewmodel Rig & Complex Sculpted Props
**Pipeline**: `image-generator` subagent ➔ **Tripo3D MCP (`tripo`)** ➔ **Blender MCP (`blender`)** ➔ Godot 4 `.glb`
- **Use for**: `GroundMinion`, `FlyingScout`, `SealGuardian`, `FinalBoss`, first-person sorcerer casting hands & floating Spellbook rig, ornate Planetary Seal shrines, and complex organic/sculpted landmarks.
- **Key Rules**:
  1. Generate isolated Dark Anime orthographic or 3/4 turnaround concept art on solid neutral `#808080` grey (clean A-pose with separated limbs for riggable characters; zero background clutter or cropped shadows). Have **Carbon (High)** approve silhouette/palette before spending Tripo3D credits.
  2. Upload via `tripo_create_image_upload_grant` + `.agents/skills/sorcerous-3d-pipeline/scripts/tripo_io.py` (**never** echo signed URLs, upload headers, or `object_key` values to logs/chat).
  3. Generate mesh via `tripo_image_to_model` or `tripo_multiview_to_model` with stable `idempotency_key` and `delight=true` (so baked lighting never fights Dark Anime stepped cel-shading). Use `tripo_rig_model` / `tripo_retarget_model` when base skeletal rigging/motions fit, then download into `assets/staging/tripo/<slug>/`.
  4. Refine, animate/clean NLA strips, normalize scale/origin, render verification sheet, save `.blend` to `assets/source_blend/<category>/<slug>.blend`, and export final `.glb` to `assets/models/<category>/<slug>.glb` via **Blender MCP**.

### Track B — Simpler Props, World Geometry & VFX Meshes
**Pipeline**: **Blender MCP (`blender`) directly** ➔ Godot 4 `.glb`
- **Use for**:
  - **Simple Surface Props & Pooled Debris**: Fractured boulders (`DebrisPool`), obsidian/crust rock shards, crystal spires, deadwood trunks, ruined pillars, modular plinths.
  - **World Structures**: Concentric core shell geometry, geometric seal rings, procedural altar blocks, benchmark testbed props.
  - **Spell & Combat VFX Meshes**: UV-scrolled energy beam cylinders & flare cones, Beam Struggle clash spheres, hemispherical `Barrier Dome` hex shields, `Ritual Sigil` disc meshes, radial shockwave rings, and aura/speedline ribbons.
- **Execution**: Build non-destructively in Blender 5.3 via interactive `blender` MCP (`localhost:9876`) or headless CLI (`execute_blender_code_for_cli` / `scripts/blender_godot_pipeline.py`), render a preview sheet, save `.blend` to `assets/source_blend/<category>/<slug>.blend`, and export `.glb` to `assets/models/<category>/<slug>.glb`.

### Godot 4 Asset Standards (Enforced on Both Tracks)
- **Units & Axes**: `1.0 unit = 1.0 meter`; forward = `-Z`, up = `+Y` (`export_yup=True`); all mesh transforms applied (`scale == (1, 1, 1)`, `rotation == (0, 0, 0)`).
- **Pivot Conventions**:
  - Grounded enemies & `SurfacePropRegistry` crust props: **Bottom-center `(0, 0, 0)`** (so radial normal alignment sits flush on spherical terrain).
  - Projectiles, orbs, floating slabs, clash spheres & omni VFX: **Center of geometry `(0, 0, 0)`**.
  - Beams: **Origin `(0, 0, 0)` at emitter mouth**, extending along **`-Z`**.
- **Triangle Budgets**:
  - Pooled Debris / Simple Props: `150 – 1,200` tris
  - Complex Props / Planetary Seals: `1,500 – 8,000` tris
  - Ground Minion / Flying Scout: `2,000 – 6,000` tris
  - Seal Guardian / First-Person Viewmodel Rig: `6,000 – 12,000` tris
  - Final Boss: `12,000 – 25,000` tris

---

## 4. Core Engineering Invariants (`architecture.md`)
- **Strictly-Typed GDScript**: Explicit static types on all variables, parameters, arrays, and return values.
- **Budgeted Terrain Edits Only**: Every voxel edit (`SUBTRACT`, `ADD`, `SMOOTH`) must route through `SDFTerrainMutationQueue`—never invoke `VoxelTool` directly per frame from spell scripts.
- **Zero-Leak Object Pooling**: Respect hard caps (`64` pooled `RigidBody3D` boulders/props, `128` active projectiles, `16` persistent domes/sigils) across a 60-minute scarred-planet session.

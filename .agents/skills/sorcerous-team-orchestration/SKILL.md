---
name: sorcerous-team-orchestration
description: >-
  Multi-model studio orchestration playbook for Sorcerous enforcing Carbon (High)
  as Lead Game Designer / Art Director / Auditor, Neon (High) as Reviewer / Test
  Creator & Fixer / Concept Artist & 3D Pipeline Manager, and Neon (Medium) as
  Workhorse across /swarm, invoke_subagent, and run_workflow.
---

# Sorcerous Multi-Model Studio Orchestration

Use this skill whenever decomposing multi-step implementation phases, vertical slices, test/audit passes, or 3D asset batches in **Sorcerous**.

---

## 1. Exact Model Roster & Role Boundaries

| Studio Tier | Model | Roles | Workspace Mode |
| :--- | :--- | :--- | :--- |
| **Lead / Audit** | **Carbon (High)**<br>`Gemini 4 Carbon (High)` | • Lead Game Designer (`game-design.md`)<br>• Art Director (Dark Anime direction & visual sign-off)<br>• Auditor (`architecture.md`, `implementation-plan.md` exit gates, 60 FPS budgets) | `inherit` |
| **Specialist / QA / 3D** | **Neon (High)**<br>`Gemini 4 Neon (High)` | • Code Reviewer, Test Creator & Fixer<br>• Concept Artist & 3D Pipeline Manager (`image-generator` ➔ `tripo` ➔ `blender`) | `inherit` (review/3D) or `share` (test fixes) |
| **Workhorse** | **Neon (Medium)**<br>`Gemini 4 Neon (Medium)` | • GDScript systems, `.tscn`/`.tres` scenes & resources, shaders, UI, pools, Track B `bpy` asset scripts | `share` (parallel edits) or `inherit` (single writer) |

---

## 2. Mode A: Active `/swarm` Orchestration (Exact Model Pinning)

Only call `swarm` when `/swarm` is active. Because the user explicitly mandated per-role models in `AGENTS.md`, pin every worker explicitly:

1. **Discover exact model strings & live quota**:
   ```json
   {"action": "models", "all": true}
   ```
   Match the display names / IDs for **Carbon (High)**, **Neon (High)**, and **Neon (Medium)**.

2. **Spawn role-pinned workers** (include `narrator` / `monitor` if those skills are active per `swarm` instructions):
   - **Workhorse worker(s)** (`Neon (Medium)`):
     ```json
     {
       "action": "add",
       "name": "workhorse",
       "model": "Gemini 4 Neon (Medium)",
       "workspace": "share",
       "brief": "Role: Workhorse (Neon Medium). You own <files>. Follow AGENTS.md & architecture.md (strictly-typed GDScript, pooled allocations, SDFTerrainMutationQueue). Commit cleanly in your share workspace and post @reviewer [done] <diff & commit hash>."
     }
     ```
   - **Reviewer / Test Creator & Fixer** (`Neon (High)`):
     ```json
     {
       "action": "add",
       "name": "reviewer",
       "model": "Gemini 4 Neon (High)",
       "workspace": "inherit",
       "brief": "Role: Code Reviewer, Test Creator & Fixer (Neon High). Inspect @workhorse diffs against architecture.md, author & run automated GDScript unit/benchmark tests, fix test or typing defects (or bounce design conflicts to @coordinator), and post @coordinator [done] with test logs & diff summary for Carbon (High) audit."
     }
     ```
   - **Concept Artist & 3D Pipeline Manager** (`Neon (High)`, added whenever 3D/VFX assets are in scope):
     ```json
     {
       "action": "add",
       "name": "art-pipeline",
       "model": "Gemini 4 Neon (High)",
       "workspace": "inherit",
       "brief": "Role: Concept Artist & 3D Pipeline Manager (Neon High). Load skill sorcerous-3d-pipeline. Run Track A (image-generator -> Tripo3D MCP -> Blender MCP) for enemies/complex props and Track B (Blender MCP direct) for simple props/world/VFX. Post @coordinator [done] with preview PNG paths and audit JSON reports for Art Director sign-off."
     }
     ```
   - **Coordinator / Auditor** (`Carbon (High)`):
     You (on `Carbon (High)`) review design coherence, inspect rendered asset previews + JSON mesh reports, verify phase exit gates, integrate landed commits, and sign off.

---

## 3. Mode B: Standard Session (`invoke_subagent` / `run_workflow`)

Outside `/swarm`, `invoke_subagent` and `run_workflow` restrict `Model` to `"inherit" | "pro" | "flash" | "flash_lite"`:

1. **You (`Carbon (High)` primary session)** execute **Lead Game Designer, Art Director, and Final Auditor** work directly:
   - Write the concise feature spec or Dark Anime art brief before delegating.
   - Audit final code + benchmark numbers + preview renders at the end.
2. **Delegate Implementation to `workhorse`** (`Model: "flash"`):
   ```json
   {
     "TypeName": "workhorse",
     "Role": "Godot Systems Workhorse",
     "Model": "flash",
     "Prompt": "Implement <files> following this spec: ... Return changed files and verification notes."
   }
   ```
3. **Delegate Review, Testing & Fixes to `reviewer-tester`** (`Model: "pro"`):
   ```json
   {
     "TypeName": "reviewer-tester",
     "Role": "QA Reviewer & Test Fixer",
     "Model": "pro",
     "Prompt": "Review <files>, author/run automated tests for <invariants>, fix any defects found, and return test output + audit summary."
   }
   ```
4. **Delegate Concept & 3D Asset Production to `art-3d-manager`** (`Model: "pro"`):
   ```json
   {
     "TypeName": "art-3d-manager",
     "Role": "Concept Artist & 3D Pipeline Manager",
     "Model": "pro",
     "Prompt": "Load sorcerous-3d-pipeline and produce <asset_slug> via <Track A | Track B> matching this Art Direction brief: ... Return preview PNG path and audit JSON path."
   }
   ```

---

## 4. Carbon (High) Final Audit Gate

Never close a feature or asset task until **Carbon (High)** verifies:
- **Design Alignment**: Matches `game-design.md` pillars (Dark Anime impact, Kinetic ↔ Ritual build parity, spherical comfort).
- **Architecture & Performance**: Strictly-typed GDScript, zero raw per-frame `VoxelTool` calls, hard object-pool caps respected, `≥ 60 FPS` (`p99 ≤ 20 ms`) benchmark clean.
- **3D Asset Quality**: Preview render matches Dark Anime silhouette/palette, `scale == (1,1,1)`, correct `bottom`/`center` pivot, triangle count within class budget, and clean Godot `.glb` import.

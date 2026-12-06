# Technical Architecture Document (Living Draft)

> [!NOTE]
> This is a living document capturing our technical principles, subsystem architecture, and engineering tradeoffs for **Sorcerous** (Godot 4 + `Zylann/godot_voxel` destructible-planet sorcery game).

## 1. Baseline Proposal Analysis

The initial technical concept proposes **Godot 4 + `Zylann/godot_voxel`** with smooth SDF meshing and GPU-accelerated debris. Below is a critical evaluation of what is **solid** vs. where the **hidden engineering traps** live.

### ✅ Strong Foundations (Validated)
- **Skipping Godot CSG**: Correct. Runtime boolean CSG recomputes meshes and collision on the CPU synchronously and collapses under repeated large-scale destruction.
- **Smooth SDF Voxels (`godot_voxel` + Transvoxel)**: Correct. Smooth isosurface extraction gives organic craters, overhangs, raised bastions, and trenches rather than Minecraft blocks, with built-in multithreaded chunk meshing.
- **Hybrid Terrain + Ephemeral Debris**: Correct. Separating persistent world geometry (voxels) from transient spectacle (`GPUParticles3D` rock chunks + pooled `RigidBody3D` boulders) keeps memory and physics budgets bounded.
- **Layered Core Architecture**: Concentric Crust / Mantle / Nucleus structure gives both gameplay progression and a natural boundary against falling into an infinite void.

### ⚠️ Hidden Traps & Engineering Risks to Solve
> [!WARNING]
> Several details in the baseline text will break down at 60 FPS unless explicitly engineered around:

1. **Per-Frame Beam Carving Bottleneck**:
   - Calling `VoxelTool` SDF subtraction *every frame* along a moving beam triggers continuous chunk dirtying, Transvoxel remeshing, and physics trimesh re-cooking across multiple chunks/LODs.
   - **Principle Needed**: Decouple visual beam feedback (instant decals/particles/glow) from voxel geometry edits; throttle/batch SDF beam carves to a fixed cadence (e.g., 10–15 Hz or distance-stepped capsules) and budget chunk remeshes per frame.
2. **Collision Cooking & Physics Engine Choice**:
   - Legacy Godot Physics 3D struggles with rapid concave trimesh updates and high-speed rigidbodies.
   - **Principle Needed**: Target **Jolt Physics** (native in Godot 4.4+) and evaluate collision LOD/deferred collision updates for distant edits.
3. **Crater Material & Visual Readability**:
   - Pure SDF subtraction exposes bare geometry unless we also paint material weights/metadata (e.g., scorched crust / cooling magma / raised arcane stone) via `godot_voxel` texture channels or radial/depth-based triplanar shaders.
4. **Floating Islands / Disconnected Voxel Mass**:
   - Arbitrary SDF carving naturally creates floating chunks of terrain when players blast through the base of a mountain or arch.
   - **Decision Pending (Branch 4)**: Embrace floating debris as stylized magical gravity anomalies, run localized flood-fill pruning, or convert small disconnected masses into rigidbodies.
5. **`Area3D` Point Gravity vs. Custom Spherical Kinematics**:
   - `Area3D` point gravity is convenient for `RigidBody3D` debris, but `CharacterBody3D` high-speed flight/dashing and camera orientation suffer from pole singularities (gimbal lock) and abrupt gravity transitions if driven naively.
   - **Principle Needed**: Custom radial gravity vector math + quaternion-based local-up slerping for characters/cameras; `Area3D` (or custom force integrator) reserved for debris.
6. **`godot_voxel` Distribution Model (Custom Module vs. GDExtension)**:
   - Custom C++ engine module = maximum performance & full API stability, but requires custom Godot editor + export templates.
   - GDExtension = works with standard Godot binaries, easier onboarding/CI, slightly different performance/feature constraints.

---

## 2. High-Level System Architecture *(Provisional)*

```mermaid
flowchart TD
    subgraph Simulation ["Core Simulation"]
        GameLoop["Run Director & Escalation Manager"]
        SpellComp["Spell Compiler & Active Spell Runtime"]
        ClashBus["Spell-vs-Spell Clash & Deflection Bus"]
        CharCtrl["Spherical Character Controller + Capabilities"]
        AISys["Spherical Minion & Boss AI"]
    end

    subgraph World ["Planet & Terrain Mutation Layer"]
        VoxelWorld["godot_voxel (VoxelLodTerrain / VoxelTerrain)"]
        EditQueue["Throttled SDF Terrain Mutation Queue (SUBTRACT / ADD / SMOOTH)"]
        PropReg["Spatial Surface-Prop Registry"]
        Layers["Analytical Concentric Layers (Crust / Mantle / Nucleus)"]
        GravityField["Spherical Gravity Field"]
    end

    subgraph Presentation ["VFX, Debris & Shaders"]
        DebrisPool["Pooled RigidBody3D Boulders & Detached Props"]
        GpuChunks["GPUParticles3D Rock & Dust"]
        TerrainShader["Triplanar Strata + Scorch/Lava Shader"]
        AtmoShell["Atmosphere Scattering & Cloud Shell"]
        PostFX["Shockwave, Impact Frames & Camera Shake"]
    end

    SpellComp --> ClashBus
    SpellComp --> EditQueue
    ClashBus --> EditQueue
    EditQueue --> Layers
    EditQueue --> VoxelWorld
    EditQueue --> PropReg
    PropReg --> DebrisPool
    SpellComp --> DebrisPool
    SpellComp --> GpuChunks
    SpellComp --> PostFX
    VoxelWorld --> TerrainShader
    GravityField --> CharCtrl
    GravityField --> AISys
    GravityField --> DebrisPool
```

---

## 3. Open Architectural Decisions

- [ ] **Target Platform & Performance Budget**: PC (mid/high-end), Steam Deck, consoles? Target FPS?
- [x] **Networking Model**: Offline single-player (no real-time multiplayer voxel sync overhead; terrain mutations still routed through a clean command bus for determinism/testing/replay).
- [ ] **Godot Version & `godot_voxel` Packaging**: Godot 4.4+ with Jolt; Custom Module build vs. GDExtension?
- [ ] **Terrain Node & LOD Strategy**: Compact `VoxelLodTerrain` (2–3 LODs) vs. uniform `VoxelTerrain` given ~100–200m planet radius.
- [x] **Voxel Edit Operations**: Full **`SUBTRACT` + `ADD` + `SMOOTH`** support (required to enable both DBZ crater/trench destruction and tactical terrain manipulation/fortification).
- [ ] **Scripting Language Split**: Pure GDScript vs. C# vs. C++ GDExtension for hot paths.

---

## 4. Locked Architectural Principles

### Principle 1: Single-Player First, Command-Driven Terrain Mutations
- Single-player scope eliminates networked voxel-sync complexity and allows cinematic hit-stop, dynamic time-dilation, and high-density local destruction.
- All terrain changes pass through a unified **SDF Terrain Mutation Queue** (`{shape, op: SUBTRACT|ADD|SMOOTH, transform, radius, power, material_tag}`) to enforce per-frame remesh budgets, support undo/replay, and keep spell logic decoupled from `VoxelTool`.

### Principle 2: Procedural Small-Planet Geometry (~100–200m Radius)
- Every run initializes a seeded **`VoxelGeneratorGraph`** (sphere SDF + 3D noise terrain relief + biome/strata parameters) so planets regenerate cleanly per session with minimal memory footprint.
- Concentric layers (**Crust → Mantle → Nucleus**) are modeled analytically by **radial distance from `(0, 0, 0)` + noise perturbation**, enabling:
  - Layer-aware **destruction resistance** (power thresholds to pierce Crust vs. Mantle vs. Nucleus).
  - Seamless **multi-strata rendering** via radial-depth + triplanar shaders without expensive per-voxel storage bloat.

### Principle 3: Destructible Surface Props Anchored via Spatial Registry
- Surface props (trees, pillars, ruins, rocks) are spawned procedurally on crust surface normals after terrain generation and indexed in a lightweight spatial grid/chunk map.
- Whenever an SDF edit carves a region, nearby props are queried and automatically **detached into pooled dynamic rigidbodies or shattered into GPU debris**, preventing floating props over fresh craters.

### Principle 4: Atmospheric Shell & Altitude Envelope
- A dedicated concentric **Atmosphere Layer** (volumetric/shader Rayleigh-style sky dome + cloud shell around `(0,0,0)`) visually reinforces planetary curvature from both ground level and high-altitude flight.

### Principle 5: Spherical, Destruction-Resilient Enemy Navigation
- Standard Godot `NavigationServer3D` navmeshes assume a flat Y-up plane and cannot wrap a sphere or rebake cheaply under continuous cratering.
- **Solution**: Grounded minions use **spherical tangent steering** (projecting target direction onto the local surface tangent plane perpendicular to radial-up) combined with **multi-ray feelers, crater-edge leaping/climbing, and radial-gravity falling**; higher-tier/flying enemies & the Final Boss use 3D volumetric steering around the planet shell.

### Principle 6: 60-Minute Session Stability & Zero-Leak Destruction
- Because a single planet persists across a **30–60 minute escalating run** accumulating hundreds of craters and sculpted structures, all transient systems obey strict bounded budgets:
  - Fixed-size recycled pools for `RigidBody3D` debris, spell projectiles, ritual sigils, and scorch/impact VFX.
  - Surface prop spatial index permanently removes destroyed props.
  - Stress benchmarks must validate frame times on a **heavily cratered end-game planet**, not just a fresh sphere.

### Principle 7: Modular Spell Compiler & Runtime Safety Guardrails
- Spells are authored at runtime as ordered chains of `SpellComponent` Godot `Resource`s (`Form`, `Effect`, `Modifier`, `Trigger`).
- A **Spell Compiler** validates and pre-compiles each Spellbook page into a `CompiledSpell` payload (mana cost, charge/ritual curve, SDF brush parameters, VFX signature, nested trigger payloads) whenever the player edits their book—avoiding per-frame interpretation overhead during combat.
- **Engine Safety Caps**: To prevent exponential lag bombs (`Split` × `Trigger-on-Impact` × `Amplify`), the runtime enforces hard caps on **trigger recursion depth (e.g., max 2–3)**, **max active projectiles per cast**, and **per-frame SDF voxel edit budget**, converting excess stacked power into larger single-brush radius/damage rather than runaway entity counts.
- Utility spells (e.g., `Flight`, `Dash`, `Barrier`) interface with the player via a unified **Capability & Status System** on the character controller.

### Principle 8: First-Class Spell-vs-Spell Interaction Bus (Clashes, Wards & Rituals)
- Active spells (projectiles, beams, defensive domes, channeled rituals) are first-class simulation entities carrying a standardized **Clash Power / Integrity** attribute rather than fire-and-forget hitscans.
- A centralized **Spell Interaction Bus** resolves:
  - **Beam Struggles**: Opposing beams spawn a shared clash node driven by sustained mana/power input, emitting shockwaves and carving terrain beneath the clash point.
  - **Deflections & Defensive Domes**: Wards absorb, drain, shatter, or redirect incoming spells cleanly across both kinetic and tactical builds.
  - **Terrain-Sculpting Spells**: Ritual/tactical `ADD` and `SMOOTH` operations flow through the same SDF Terrain Mutation Queue as destructive `SUBTRACT` blasts.

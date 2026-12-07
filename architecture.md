# Technical Architecture Document — Sorcerous (Phase 0 Locked)

> [!NOTE]
> All core architectural decisions and engineering principles are locked for Phase 0. This document defines the Godot 4 system architecture, performance budgets, and risk mitigations for **Sorcerous**.

## 1. Locked Technology Stack

| Layer | Locked Choice | Rationale |
| :--- | :--- | :--- |
| **Game Engine** | **Godot 4.4+** (Forward+ Renderer) | Native Jolt Physics support, strong compute/shader support for Dark Anime HDR bloom, screen-space outlines, and atmosphere scattering. |
| **Voxel Terrain** | **Prebuilt `Zylann/godot_voxel` Custom Engine Module** | Zero GDExtension marshalling overhead on SDF queries/edits, mature `VoxelLodTerrain` + `VoxelMesherTransvoxel` + `VoxelGeneratorGraph`, official prebuilt binaries & export templates. |
| **Physics Engine** | **Jolt Physics** | Far superior handling of dynamic concave terrain mesh cooking, high-speed projectiles, and pooled `RigidBody3D` debris compared to legacy Godot Physics 3D. |
| **Scripting** | **Strictly-Typed GDScript** | Maximum iteration speed and native `Resource` ergonomics for the modular Spellbook; C++ `godot_voxel` and Jolt absorb the CPU-heavy meshing/physics workload. (C++ GDExtension escape hatch reserved strictly if profiling reveals a GDScript bottleneck.) |
| **Networking** | **Offline Single-Player** | Zero networked voxel-sync tax; terrain mutations still flow through a deterministic command queue for budgeting, testing, and replayability. |
| **Target Baseline** | **PC Desktop — 60+ FPS (p99 frame time ≤ 16.6 ms)** | Validated explicitly on a **heavily cratered 60-minute endgame planet**, not merely a pristine sphere. |

---

## 2. Baseline Proposal Critique & Mitigations

| Engineering Risk | Why Naive Implementations Fail | Locked Mitigation in Sorcerous |
| :--- | :--- | :--- |
| **Per-Frame Beam Carving** | Calling `VoxelTool` every frame triggers continuous Transvoxel remeshing and physics trimesh re-cooking across chunks. | Decouple instant visual scorch/VFX from terrain geometry; throttle beam edits to **10–15 Hz** (or distance-stepped capsules) via **`SDFTerrainMutationQueue`** with a per-frame edit budget. |
| **Floating Surface Props** | Procedural trees/ruins remain hovering after the crust beneath them is carved away. | Index all static props in a **Spatial Surface-Prop Registry**; any `SUBTRACT` edit queries the blast volume and detaches affected props into pooled dynamic `RigidBody3D`s or GPU debris. |
| **Tiny Floating Voxel Scraps** | Arbitrary SDF carving leaves noisy 1-voxel specks; full-planet 3D flood-fills kill FPS. | Run a **bounded local pruning pass** strictly inside `(blast_radius + margin)` on major carves: erase tiny slivers into debris, preserve large severed slabs as DBZ floating rock islands. |
| **North/South Pole Gimbal Flip** | `Basis.looking_at()` against a fixed world axis snaps violently when crossing planetary poles in First-Person. | **Incremental Quaternion Parallel Transport** smoothly aligns local `up` to `pos.normalized()` via shortest-arc rotation; horizon-aligned flight avoids involuntary roll sickness. |
| **Flat NavMesh Failure** | Godot `NavigationServer3D` assumes flat Y-up planes and cannot cheaply rebake on a cratered sphere. | Grounded minions use **spherical tangent steering** + multi-ray obstacle/crater feelers; flying enemies & Boss use 3D volumetric shell steering; far-side camps hibernate. |
| **Infinite Void Soft-Lock** | Destroying the center `(0,0,0)` drops actors into radial-gravity NaN singularities. | **`PlanetaryCoreSystem`** clamps voxel subtraction at `core_radius`; fracturing Nucleus stays physically solid during the Namek Meltdown countdown until `t = 0` scripted detonation. |
| **Modular Spell Lag Bombs** | Chaining `Split × Trigger-on-Impact × Amplify` causes exponential entity/voxel explosion. | **Spell Compiler** enforces hard caps on trigger recursion depth (max 2–3), active projectiles per cast, and per-frame SDF edits—converting excess power into larger single-brush radius/damage. |
| **60-Minute Memory Degradation** | Hundreds of craters and thousands of blasts leak rigidbodies, decals, or VFX nodes over an hour. | Strict fixed-size object pools for `RigidBody3D` boulders/props, projectiles, ritual sigils, and VFX; zero unbounded node spawning. |

---

## 3. High-Level System Architecture

```mermaid
flowchart TD
    subgraph CoreSim ["Core Simulation (Strictly-Typed GDScript)"]
        RunDir["RunDirector & Seal Progression"]
        SpellComp["Spellbook & SpellCompiler (Resource Chains)"]
        SpellRT["Active Spell Runtime & Capability/Buff Bus"]
        ClashBus["SpellInteractionBus (Beam Struggles, Domes, Deflections)"]
        FPChar["First-Person Spherical Controller + Viewmodel"]
        SphAI["Spherical Minion & Final Boss AI (w/ Far-Side Hibernation)"]
    end

    subgraph PlanetLayer ["Planet & Voxel Layer (C++ godot_voxel + Jolt)"]
        VoxelGen["Seeded VoxelGeneratorGraph (Sphere + Noise Relief)"]
        VoxelWorld["VoxelLodTerrain (Transvoxel, 2-3 LODs)"]
        MutQueue["SDFTerrainMutationQueue (SUBTRACT / ADD / SMOOTH + Budget)"]
        ScrapPrune["Bounded Local Floating-Scrap Pruner"]
        PropReg["Spatial Surface-Prop Registry"]
        CoreSys["PlanetaryCoreSystem & MeltdownDirector"]
        Populator["Fibonacci-Sphere PlanetPopulator"]
    end

    subgraph Presentation ["Dark Anime Rendering & Pooled VFX (Forward+)"]
        DebrisPool["Fixed-Size Pools (RigidBody3D Boulders, Projectiles, Sigils)"]
        GpuChunks["GPUParticles3D Rock Chunks, Embers & Dust"]
        StrataShader["Triplanar Dark-Anime Toon + Radial Strata/Scorch Shader"]
        AtmoShell["Rayleigh-Style Brooding Atmosphere + Meltdown Storm Override"]
        PostFX["Screen-Space Ink Outlines, HDR Bloom, Impact Frames & Shockwaves"]
    end

    VoxelGen --> VoxelWorld
    VoxelWorld --> Populator
    Populator --> PropReg
    Populator --> SphAI

    SpellComp --> SpellRT
    SpellRT --> ClashBus
    SpellRT --> MutQueue
    ClashBus --> MutQueue
    ClashBus --> PostFX

    MutQueue --> CoreSys
    MutQueue --> VoxelWorld
    MutQueue --> ScrapPrune
    MutQueue --> PropReg
    CoreSys --> AtmoShell
    CoreSys --> PostFX

    PropReg --> DebrisPool
    ScrapPrune --> DebrisPool
    SpellRT --> DebrisPool
    SpellRT --> GpuChunks
    VoxelWorld --> StrataShader
```

---

## 4. Proposed Repository & Scene Layout

```text
sorcerous/
├── project.godot                  # Godot 4.4+, Forward+, Jolt Physics
├── docs/ (or root *.md)           # game-design.md, architecture.md, implementation-plan.md
├── scenes/
│   ├── main/                      # Main menu, Run bootstrapper, Sandbox bootstrapper
│   ├── planet/                    # PlanetRoot, VoxelLodTerrain, CoreSphere, AtmosphereShell
│   ├── player/                    # FirstPersonSorcerer, ViewmodelRig, SpellbookUI
│   ├── spells/                    # Base pooled scenes (Orb, Beam, Dome, RitualSigil, ClashNode)
│   ├── enemies/                   # GroundMinion, FlyingScout, SealGuardian, FinalBoss
│   └── benchmarks/                # Automated heavy-crater stress test & endurance scenes
├── scripts/
│   ├── planet/                    # PlanetGenerator, SDFTerrainMutationQueue, SurfacePropRegistry,
│   │                              # FloatingScrapPruner, PlanetaryCoreSystem, MeltdownDirector
│   ├── player/                    # SphericalController, ParallelTransportCamera, CapabilitySystem
│   ├── spells/                    # SpellComponent, SpellPage, SpellCompiler, SpellInteractionBus
│   ├── ai/                        # SphericalTangentSteering, VolumetricFlightAI, CampHibernator
│   └── pools/                     # GenericNodePool, DebrisPool, ProjectilePool
├── resources/
│   ├── spell_components/          # .tres definitions for Forms, Effects, Modifiers, Triggers
│   ├── planets/                   # Biome palettes, noise graphs, strata hardness profiles
│   └── enemies/                   # Minion, Guardian, and Final Boss stat/behavior profiles
└── shaders/
    ├── voxel_dark_anime_strata.gdshader
    ├── atmosphere_shell.gdshader
    ├── core_nucleus_fracture.gdshader
    └── post_ink_impact_shockwave.gdshader
```

---

## 5. Core Data Contracts (Key Interfaces)

### `SDFMutationCommand` (Terrain Mutation Bus)
```gdscript
class_name SDFMutationCommand
extends RefCounted

enum Op { SUBTRACT, ADD, SMOOTH }
enum Shape { SPHERE, CAPSULE }

var op: Op
var shape: Shape
var start_pos: Vector3
var end_pos: Vector3          # Used for CAPSULE (beams)
var radius: float
var power_tier: int           # 1 = Crust, 2 = Mantle, 3 = Nucleus-cracking
var material_tag: int         # Scorch / Magma / Raised Arcane Stone
var prune_scraps: bool = true
```

### `CompiledSpell` (Output of `SpellCompiler`)
```gdscript
class_name CompiledSpell
extends RefCounted

var page_id: StringName
var delivery_form: int        # SELF, ORB, BEAM, DOME, RITUAL_SIGIL, NOVA, TERRAIN
var mana_cost: float
var charge_time: float        # 0 = instant kinetic; >0 = Overcharge or Ritual Channel
var cooldown: float
var clash_power: float        # Used by SpellInteractionBus for deflections & Beam Struggles
var terrain_op: int           # NONE, SUBTRACT, ADD, SMOOTH
var carve_radius: float
var power_tier: int
var capability_grant: StringName  # e.g. &"flight", &"blink", &"aura_shield"
var nested_trigger: CompiledSpell # Capped at MAX_RECURSION_DEPTH = 2
```

---

## 6. Locked Architectural Principles (Summary)

1. **Single-Player First, Command-Driven Terrain Mutations**: Every voxel edit flows through `SDFTerrainMutationQueue` with strict per-frame budgets.
2. **Procedural Small-Planet Geometry (~100–200m Radius)**: Seeded `VoxelGeneratorGraph` + compact `VoxelLodTerrain` (2–3 LODs) + analytical radial Crust/Mantle/Nucleus strata.
3. **Destructible Surface Props via Spatial Registry**: Props detach/shatter dynamically when supporting terrain is carved.
4. **Atmospheric Shell & Altitude Envelope**: Concentric scattering + storm/meltdown override reinforces spherical curvature.
5. **Spherical, Destruction-Resilient Enemy Navigation**: Tangent-plane steering + ray feelers for grounded minions; 3D volumetric steering for flyers/Boss.
6. **60-Minute Session Stability & Zero-Leak Pools**: Fixed-size object pools; all perf gates tested on heavily cratered planets.
7. **Modular Spell Compiler & Safety Guardrails**: Compile Spellbook pages on edit; hard caps on recursion, projectile count, and per-frame SDF edits.
8. **First-Class Spell-vs-Spell Interaction Bus**: Beams, orbs, domes, and rituals resolve Beam Struggles, deflections, and ward drains cleanly.
9. **`PlanetaryCoreSystem` & `MeltdownDirector`**: Solid fracturing Nucleus during "Namek Countdown" eliminates zero-radius void soft-locks.
10. **Bounded Local Floating-Scrap Pruning**: Local post-blast cleanup prunes noisy slivers while preserving dramatic DBZ floating rock slabs.
11. **Pole-Safe First-Person Spherical Camera & Dedicated Viewmodel Layer**: Parallel-transport quaternion local horizon eliminates pole flips; viewmodel layer prevents crater-wall clipping.
12. **Fibonacci-Sphere POI Populator & Far-Side AI Hibernation**: Uniform spherical POI distribution with flat AI CPU cost across the globe.
13. **Dark Anime Rendering Pipeline**: Triplanar stepped cel-shading + radial strata/scorch + screen-space ink outlines + HDR bloom + 2–4 frame monochrome impact frames.

---

## 7. Performance & Memory Budgets (Hard Targets)

- **Frame Rate**: ≥ 60 FPS (`≤ 16.6 ms` frame time, `p99 ≤ 20 ms`) on mid-range desktop GPU/CPU during active Beam Struggle + cratering on a heavily scarred planet.
- **Voxel Edit Budget**: Max **2–4 budgeted SDF brush commits per frame** (beam carves stepped at 10–15 Hz); local scrap pruning time-sliced (`≤ 1.5 ms/frame`).
- **Object Pool Caps**: Max **64** active pooled `RigidBody3D` boulders/props, **128** active spell projectiles, **16** persistent ritual sigils/domes; `GPUParticles3D` handles thousands of lightweight rock splinters.
- **Planet Generation Time**: `< 2.5 seconds` cold generation per new run seed (voxel chunks + POI population + surface prop anchoring).

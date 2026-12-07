# Implementation Plan — Sorcerous (Phase 0 Locked)

> [!IMPORTANT]
> **Status: Phase 0 Design & Architecture Complete — Ready for User Approval Before Building.**
> No code or Godot project files have been created yet. All design choices in [game-design.md](./game-design.md) and technical contracts in [architecture.md](./architecture.md) are locked and reflected in the execution roadmap below.

## 1. Goal Description
Build **Sorcerous**—a Godot 4.4+ single-player, first-person, Dark Anime sorcery game on a procedurally generated, fully destructible small planet—using a **risk-first, vertical-slice execution strategy**. Every phase validates the highest-risk technical unknown (voxel destruction throughput, spherical first-person comfort, modular spell safety, 60-minute endurance) with measurable gates before advancing to content scale.

## 2. Guiding Delivery Principles
1. **Spikes Before Content**: Validate `godot_voxel` + Jolt cratering, beam trenching, terrain-raising, and pole-safe first-person spherical flight in greybox scenes before investing in enemy variety or visual polish.
2. **Measurable Performance Gates**: Every phase must pass automated stress-test benchmarks (`≥ 60 FPS`, `p99 ≤ 20 ms`) on **heavily cratered** planets, not just pristine spheres.
3. **Vertical Slice First**: Deliver one complete, fun, 15-minute compressed run (1 biome, core Spellbook components, 2 minion types, 1 Planetary Seal, 1 Final Boss + Namek Meltdown) before expanding to full 30–60 minute content variety.

---

## 3. Phased Execution Roadmap

### Phase 1: Toolchain & Layered Destructible Planet Spike *(Highest Technical Risk)*
**Objective**: Prove procedural spherical generation, layered Crust/Mantle/Nucleus behavior, throttled `SUBTRACT`/`ADD`/`SMOOTH` editing, surface-prop detachment, and local floating-scrap pruning at 60+ FPS.

- **Deliverables**:
  - `[NEW]` `project.godot` configured for Godot 4.4+ (Prebuilt `godot_voxel` module), Forward+ renderer, Jolt Physics.
  - `[NEW]` `scenes/planet/planet_root.tscn` + `scripts/planet/planet_generator.gd`: seeded `VoxelGeneratorGraph` generating a ~150m-radius sphere with noise relief inside `VoxelLodTerrain` (2–3 LODs, `VoxelMesherTransvoxel`).
  - `[NEW]` `scripts/planet/sdf_terrain_mutation_queue.gd`: budgeted command queue supporting `SUBTRACT`, `ADD`, and `SMOOTH` (`SPHERE` & `CAPSULE`), enforcing radial Crust/Mantle hardness tiers and clamping at `core_radius`.
  - `[NEW]` `scripts/planet/surface_prop_registry.gd`: spherical spatial grid anchoring test pillars/trees to crust normals and detaching them into pooled `RigidBody3D`s on blast overlap.
  - `[NEW]` `scripts/planet/floating_scrap_pruner.gd`: time-sliced bounded local check (`blast_radius + margin`) removing tiny floating voxel slivers while preserving large floating rock slabs.
  - `[NEW]` `scripts/planet/planetary_core_system.gd` & `meltdown_director.gd`: core integrity pool, solid-core clamping, cataclysmic Nucleus Crack shockwave emitter (lethal one-shot unless target has active Protection), chain detonation signal for uncracked Seals, and Meltdown countdown trigger.
  - `[NEW]` `scenes/benchmarks/crater_stress_test.tscn`: automated test firing 200 blasts + 20 sweeping beam trenches + 30 terrain raises while logging frame time and remesh latency.
- **Exit Gate**:
  - Cold planet generation `< 2.5s`.
  - Automated stress test maintains `≥ 60 FPS` (`p99 ≤ 20 ms`) with zero floating surface props and zero zero-radius core fall-through.

---

### Phase 2: First-Person Spherical Traversal, Flight & Viewmodel Rig
**Objective**: Nail pole-safe first-person movement on a small curved sphere—starting grounded and transitioning seamlessly into horizon-aligned 3D crafted Flight without motion sickness.

- **Deliverables**:
  - `[NEW]` `scripts/player/spherical_controller.gd`: radial gravity (`-pos.normalized() * g`), grounded walking/jumping/crater-clambering, `CapabilitySystem` hooks, and Mana-draining mobility (`Flight` = continuous Mana/sec drain; `Blink Dash` = flat per-cast Mana burst) up to hard orbital ceiling `R_max_orbit`.
  - `[NEW]` `scripts/planet/exosphere_hazard_zone.gd`: radial altitude shell (`R_atmo` to `R_max_orbit`) applying vacuum audio muffling and rapid Hypoxia + Cryo damage unless active Protection is up, plus core/magma contact burn rules.
  - `[NEW]` `scripts/player/parallel_transport_camera.gd`: incremental quaternion parallel transport aligning local `up` smoothly across poles; horizon-aligned 3D flight mode.
  - `[NEW]` `scenes/player/first_person_sorcerer.tscn`: dedicated non-clipping viewmodel layer with casting hands + animated 3-Chapter floating Spellbook rig, dynamic FOV kick, and peripheral aura/speedline/frost overlay.
  - `[NEW]` `shaders/atmosphere_shell.gdshader`: brooding concentric sky dome reinforcing horizon curvature from ground level to high-altitude flight.
- **Exit Gate**:
  - Smoothly walk & fly directly over both `(0, +R, 0)` and `(0, -R, 0)` poles with zero camera snap or gimbal flip.
  - Climb/jump out of deep steep craters grounded; effortlessly circle the entire planet in ~15–20 seconds using Flight.

---

### Phase 3: Modular Spellbook Compiler, Combat Spectrum & Spell Clash Bus
**Objective**: Build the Noita/Ars Nouveau-style Spellbook engine supporting both **Kinetic DBZ** and **Tactical/Ritual** builds, wired directly into terrain mutation, debris pools, and spell-vs-spell clashes.

- **Deliverables**:
  - `[NEW]` `scripts/spells/spell_component.gd`, `spell_page.gd`, `spell_compiler.gd`: infinite-reuse `Resource` component templates (`Form`, `Effect`, `Modifier`, `Trigger`) compiling Spellbook spells into `CompiledSpell` payloads with universal **Tap-to-Cast vs. Hold-to-Charge** curves and hard safety caps (max recursion depth = 2, projectile & SDF caps).
  - `[NEW]` `scripts/player/loadout_manager.gd`, `scenes/player/grimoire_ring_ui.tscn`, & `scenes/player/spellbook_ui.tscn`:
    - **3 Active Slots**: Left Hand (`LMB`), Right Hand (`RMB`), Central Core (`MMB`).
    - **Diegetic Grimoire Ring (`Hold Q`)**: 25% tactical time-dilation ring binding any hovered crafted spell directly on `LMB` / `RMB` / `MMB` click, paired with **`Mouse Wheel` 3-Chapter preset flipping** and **`Tab` Spellbook Crafting Workshop** (+ Sandbox toggle).
  - `[NEW]` `scripts/spells/spell_interaction_bus.gd`: resolves **Beam Struggles** (continuous Mana drain + **`T`-key Arcane Surge** burst pulses shoving the terrain-carving clash node), **Defensive Domes / Ward Shields** (`grants_active_protection`), and **Active Spell Deflections** (with Mana refund).
  - `[NEW]` `scripts/pools/debris_pool.gd`, `projectile_pool.gd`, & `essence_mote_pool.gd`: fixed-size pools (64 `RigidBody3D` boulders, 128 projectiles, 16 domes/sigils, pooled homing Essence Motes) + `GPUParticles3D` rock/ember bursts.
  - `[NEW]` Initial component library (`resources/spell_components/*.tres`):
    - *Kinetic*: `Orb`, `Pulse`, `Beam`, `Carve Blast`, `Telekinetic Push`, `Deflect`, `Overcharge` (raises hold-charge ceiling).
    - *Tactical/Ritual*: `Barrier Dome`, `Ward Shield`, `Ritual Sigil`, `Orbital Drop`, `Terrain Raise`, `Gravity Well`, `Vital Sanctuary`, `Mana Siphon`, `Ritual Channel`, `Trigger-on-Impact`.
    - *Utility & Modifiers*: `Flight`, `Blink Dash`, `Magma Melt`, `Amplify`, `Split`, `Pierce`, `Homing`, `Duration`, `Cooldown`, `Efficiency`.
- **Exit Gate**:
  - Build and cast at least 3 wildly different spells (e.g., *Overcharged Trench Beam*, *Trigger-on-Impact Cluster Meteor*, *Ritual Defensive Dome + Terrain Bastion*, *Sustained Flight*) with zero uncapped lag bombs.
  - Two opposing beams trigger a live playable **Beam Struggle** that carves a trench beneath the clash point.

---

### Phase 4: Open Planetary Hunt, Spherical AI & Final Boss Vertical Slice
**Objective**: Assemble the full playable run loop—procedural POI population, spherical minion AI, XP progression, Planetary Seals, Final Boss encounter, and the **"5 Minutes on Namek" Meltdown Climax**.

- **Deliverables**:
  - `[NEW]` `scripts/planet/planet_populator.gd`: Fibonacci-sphere / Poisson-disk placement of starter & tiered Minion Nests, guarded Planetary Seals, and landmarks projected onto crust normals.
  - `[NEW]` `scripts/ai/spherical_tangent_steering.gd`, `volumetric_flight_ai.gd`, `camp_hibernator.gd`: destruction-resilient grounded steering (crater edge leaping/climbing) + 3D flying steering + far-side hemisphere hibernation.
  - `[NEW]` `scenes/enemies/`:
    - `ground_minion.tscn` (early XP fodder using tangent steering)
    - `flying_scout.tscn` (mid-tier aerial harassment)
    - `seal_guardian.tscn` (elite sorcerer guarding Planetary Seals with wards/blasts)
    - `final_boss.tscn` (multi-phase aerial sorcerer capable of firing planet-carving beams, initiating Beam Struggles, and deliberately targeting the Nucleus in desperation!)
  - `[NEW]` `scripts/player/vitals_and_rally_system.gd`: Dual-layer vitals (**30% regenerating Aura Buffer** + **70% non-regenerating Life Core**), **3.5s DBZ Counter-Rally** recovery on Charged casts/Deflections/Beam Struggle wins, Essence Mote collection, and Active Protection barrier checks.
  - `[NEW]` `scripts/main/grimoire_draft_system.gd` & `seal_respawn_manager.gd`:
    - **Guided 4-Card Level-Up Drafts** (bucketed categories, 2–3 Rerolls, guaranteed Level 4 `Flight` offer, auto Slot-Capacity scaling `3 -> 5 -> 7 -> 9`) + **3-Card Seal Apex Drafts**.
    - **Limited Cracked-Seal Respawn Anchors** (preserving already-cracked Seal scars when an early Nucleus Crack explodes remaining uncracked Seals; bypassed at `t = 0` Meltdown detonation).
  - `[NEW]` `scripts/main/run_director.gd`: tracks XP, drafts, Planetary Seal progress, early Nucleus Crack Boss-summon shortcut, Meltdown countdown, and Victory/Defeat transitions.
- **Exit Gate**:
  - Complete end-to-end playable run from grounded Act I → crafted Flight Act II → Planetary Seal break → Final Boss + Nucleus Meltdown Act III.
  - **Archetype Playtest**: Defeat the Final Boss cleanly using (a) a pure Kinetic DBZ build AND (b) a pure Tactical/Ritual build.
  - **60-Minute Endurance Test**: Zero memory leak or FPS regression after sustained destruction across the planet.

---

### Phase 5: Dark Anime Art Direction, Audio & Full Run Balancing
**Objective**: Elevate the greybox vertical slice into the signature **Dark Anime** experience and expand content variety for full 30–60 minute replayability.

- **Deliverables**:
  - `[NEW]` `shaders/voxel_dark_anime_strata.gdshader`: triplanar stepped cel-shading, radial Crust → ember-veined obsidian Mantle → incandescent Nucleus blending, and hot crater scorch glow.
  - `[NEW]` `shaders/post_ink_impact_shockwave.gdshader`: depth/normal dark-anime ink contours, aggressive HDR spell/magma bloom, 2–4 frame monochrome **impact frames**, and screen-space shockwave distortion.
  - `[NEW]` `shaders/core_nucleus_fracture.gdshader` & Meltdown storm-lightning sky transitions.
  - Additional planetary biome palettes (e.g., *Obsidian Wastes*, *Ashen Monoliths*, *Crystalline Ruin*), expanded Spellbook components, expressive casting-hand animations, and layered seismic/arcane audio design.
- **Exit Gate**:
  - Visual & audio review confirming crisp readability in high-speed Dark Anime combat.
  - Full 30–60 minute run pacing validated across 3 distinct procedural planet seeds.

---

## 4. Verification Plan

### Automated Verification
- **Voxel Stress Benchmark (`scenes/benchmarks/crater_stress_test.tscn`)**: Headless/windowed script firing scripted barrages of `SUBTRACT`, `ADD`, and sweeping `CAPSULE` beam edits while asserting `p99 frame time ≤ 20 ms`, `active_pooled_boulders ≤ 64`, and `floating_props == 0`.
- **Spell Compiler Unit Tests**: GDScript test suite verifying mana/cast-time math, recursion depth clamping (`≤ 2`), projectile count caps, and serialization/deserialization of Spellbook pages.
- **Spherical Math Unit Tests**: Verify parallel-transport quaternion continuity across `(0, +1, 0)` and `(0, -1, 0)` poles (no NaN, no sudden >5° roll jump per step).

### Manual Playtest Checkpoints
1. **End of Phase 1**: Visually inspect crater smoothness, Mantle glow exposure, prop detachment, and floating rock slabs vs. pruned tiny scraps.
2. **End of Phase 2**: First-person comfort test walking and flying across poles and out of steep craters.
3. **End of Phase 3**: Sandbox Spellbook fun test—ensure crafting wild spells feels fast, intuitive, and explosive.
4. **End of Phase 4**: Full dual-archetype (Kinetic vs. Tactical/Ritual) Boss & Namek Meltdown playtest.

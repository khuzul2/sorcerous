# Sorcerous

A single-player, **first-person, Dark Anime Dragon Ball-style sorcery action & spell-crafting game** set on a **procedurally generated, fully destructible small planet**, built in Godot 4.4+ with smooth SDF voxel terrain (`Zylann/godot_voxel`) and Jolt Physics.

> **Status:** Phase 0 Design, Architecture & Studio Pipeline Locked — Ready for Phase 1 Implementation.

## Core Documents

- **[game-design.md](./game-design.md)** — Locked Phase 0 design: 30–60 minute zero-to-godlike run, modular Spellbook crafting, Kinetic DBZ ↔ Tactical/Ritual sorcery, Planetary Seals, and the "5 Minutes on Namek" Nucleus Meltdown.
- **[architecture.md](./architecture.md)** — Locked technical stack (`godot_voxel` custom module + Jolt + Forward+), throttled `SDFTerrainMutationQueue`, pole-safe first-person spherical kinematics, Spell Compiler guardrails, and two-track 3D asset pipeline.
- **[implementation-plan.md](./implementation-plan.md)** — Risk-first 5-phase vertical-slice roadmap, 60+ FPS scarred-planet benchmarks, and verification gates.
- **[AGENTS.md](./AGENTS.md)** — Studio multi-model roster (`Carbon (High)`, `Neon (High)`, `Neon (Medium)`) and two-track 3D asset generation rules (`Image Gen -> Tripo3D MCP -> Blender MCP` & direct `Blender MCP`).

# Implementation Plan (Living Draft)

> [!IMPORTANT]
> **Status: Pre-Design Brainstorming**. No code is being built yet. This plan will evolve into a concrete, milestone-driven execution roadmap as we lock in decisions in [game-design.md](./game-design.md) and [architecture.md](./architecture.md).

## 1. Goal Description
Define a de-risked, vertical-slice-first roadmap to build **Sorcerous**—a Godot 4 single-player Dragon Ball-style sorcery game on a procedurally generated, fully destructible small planet—validating the hardest technical risks (real-time SDF crater/trench/sculpting edits at 60+ FPS, spherical traversal, and modular spell feel) before investing in content scale.

## 2. Guiding Delivery Principles
1. **Risk-First Prototyping (Spikes Before Content)**: Prove voxel destruction & terrain-raising throughput, beam trenching, and spherical traversal feel in a greybox testbed before building art assets or progression content.
2. **Measurable Performance Budgets**: Every milestone ships with an explicit frame-time / remesh-latency target validated on both pristine and heavily cratered planets.
3. **Composable Systems**: Separate spell definitions (data-driven resources), SDF terrain mutation commands, spell-vs-spell clash resolution, and VFX presentation so kinetic and ritual spell archetypes scale cleanly.

---

## 3. Provisional Phase Roadmap *(Subject to Design Lock-In)*

| Phase | Focus | Key De-Risking Objective | Status |
| :--- | :--- | :--- | :--- |
| **Phase 0** | Concept & Architecture Lock-In | Finalize `game-design.md`, `architecture.md`, and toolchain choices | 🟡 Active |
| **Phase 1** | Engine & Layered Planet Spike | Boot Godot + `godot_voxel` + Jolt; procedural sphere (Crust/Mantle/Nucleus + Atmosphere + detachable Surface Props) & benchmark `SUBTRACT`/`ADD` heavy editing | ⚪ Pending |
| **Phase 2** | Spherical Traversal & Capability System | Grounded start, seamless unlockable Flight, pole-safe up-vector alignment, camera framing | ⚪ Pending |
| **Phase 3** | Spellbook Compiler & Interaction Pipeline | Modular Spellbook (Destruction, Protection, Utility; Kinetic & Ritual spells), throttled SDF queue, craters/beam trenches/terrain-raise, Spell Clash Bus (beam struggles & domes), debris pools | ⚪ Pending |
| **Phase 4** | Run Loop, Minions & Final Boss Slice | Spherical-steering minions, XP economy, 30–60 min escalation pacing, Final Boss encounter & 60-min endurance benchmark | ⚪ Pending |
| **Phase 5** | Art Direction, Audio & Polish | Final visual style, planet biomes/seeds, impact juice (shockwaves/hit-stop), profiling & build balancing | ⚪ Pending |

---

## 4. Verification Strategy *(To Be Detailed Per Phase)*
- **Performance Benchmarks**: Automated stress-test scene firing rapid blasts, raising terrain bastions, and sweeping beams across a heavily scarred planet while recording p99 frame time, chunk remesh latency, and physics step duration.
- **Physics & Traversal Tests**: Pole-crossing stability, steep crater wall navigation, core-boundary clamping (no void fall-through).
- **Build-Archetype Playtest Checkpoints**: Validate both a pure-kinetic build and a pure-tactical/ritual build against the Final Boss slice.

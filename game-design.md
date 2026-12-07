# Game Design Document — Sorcerous (Phase 0 Locked)

> [!NOTE]
> All 7 core design branches are now locked for Phase 0. This document serves as the source of truth for **Sorcerous** gameplay pillars, progression, spellcraft, and visual feel.

## 1. High-Level Concept
**Sorcerous** is a single-player, **first-person, Dark Anime Dragon Ball-style sorcery game** set on a **procedurally generated, fully destructible small planet**. Over a rapid-escalation **30–60 minute run**, you grow from a grounded apprentice hunting minions into a flying arcane juggernaut whose custom-crafted spells carve craters through the Crust and Mantle, raise rock bastions, clash in roaring Beam Struggles, and can even crack the planet's **Nucleus**—triggering a "5 Minutes on Namek" planetary meltdown against the **Final Boss**.

## 2. Core Experience Pillars
1. **Escalating Devastation**: Combat leaves permanent, readable scars across the curved globe—from early crust scorches to mid-game trenches and endgame molten chasms down to the fracturing Nucleus.
2. **Zero-to-Godlike 3D Spherical Progression**: Start grounded on a miniature curved planet and craft your way up to effortless 3D Flight, towering wards, and cataclysmic sorcery within a single 30–60 minute sitting.
3. **Visceral Dark-Anime Impact**: High-contrast cel-shaded worlds lit by blinding HDR energy beams, glowing magma cracks, aura charge-ups, monochrome impact frames, shockwaves, and Beam Struggles.
4. **Expressive Pure-Sorcery Builds**: No melee bloat—all depth lives in the modular Spellbook, supporting **fast kinetic DBZ action builds**, **deliberate tactical/ritual builds**, and hybrids equally.

---

## 3. Design Decision Matrix (All Branches Locked)

| Branch | Decision Area | Status | Locked Choice |
| :--- | :--- | :--- | :--- |
| **1. Core Loop & Run Arc** | Mode, Duration & Escalation | ✅ Locked | Single-player **30–60 min rapid-escalation run** (+ Spell-Crafting Sandbox): hunt minions for XP → craft spells (Destruction, Protection, Utility like Flight) → awaken & defeat the **Final Boss** |
| **2. Planet Scale & Anatomy** | Size, Curvature, Layers | ✅ Locked | **Procedurally generated small planet** per run (~100–200m radius, unmistakable horizon curvature, easily circled); 5 layers: **Atmosphere → Surface Props → Crust → Mantle → Nucleus** |
| **3. Spellbook & Combat** | Crafting model & Combat spectrum | ✅ Locked | **Modular Spell Slots** (Noita / Ars Nouveau-style) + **Pure Sorcery** spanning **Kinetic DBZ action** (aura charge, deflections, beam struggles) and **Tactical/Ritual sorcery** (domes, terrain sculpting, channeled cataclysms) |
| **4. Destruction Rules** | Layer hardness, Nucleus fate & Floating chunks | ✅ Locked | **Tiered Crust/Mantle + Destructible Nucleus ("Namek Meltdown" countdown)**; **Hybrid Floating Terrain** (prune tiny scraps, preserve dramatic large floating slabs) |
| **5. Mobility & Camera** | Grounded start → Crafted Flight; Camera & Aiming | ✅ Locked | **First-Person Sorcerer View** — precision crosshair aiming, diegetic casting hands + floating Spellbook viewmodel, horizon-aligned spherical ground & flight controls |
| **6. Enemies & Minion Ecology** | Minion archetypes, nests, seals & Boss trigger | ✅ Locked | **Open Planetary Hunt (No Hard Timer)** — procedural tiered Minion Nests & guarded **Planetary Seals** distributed around the sphere; breaking Seals awakens the Final Boss at the player's pace |
| **7. Art & Audio Direction** | Visual style, Strata Shading & Impact VFX | ✅ Locked | **Dark Anime Style** — moody high-contrast stepped cel-shading, ink contours, brooding planetary skies, blinding HDR spell/magma bloom, and anime impact frames |

---

## 4. Locked Design Choices & Principles

### Branch 1: Core Loop & 30–60 Minute Power-Escalation Run
- **Session Length & Pacing**: Each run plays out over **~30–60 minutes** with rapid power escalation from grounded skirmishes to planet-shattering sorcery (paired with a **Sandbox Mode** with unlocked components for pure experimentation).
- **Three-Act Run Arc**:
  1. **Act I — Gearing Up (Early Game)**: Start grounded on the procedural crust, clearing starter minion nests for **XP** and crafting foundational offensive, defensive, and mobility spells in your **Spellbook**.
  2. **Act II — Ascension (Mid Game)**: Craft higher-tier blasts, wards, terrain-shaping rituals, and **Flight**, unlocking effortless 3D traversal around the globe while hunting tougher nests and cracking **Planetary Seals**.
  3. **Act III — The Final Boss (Climax)**: Breaking the Planetary Seals awakens the **Final Boss**. A well-crafted Spellbook equips you with **massive-scale destructive spells**, **powerful protection spells**, and **high-tier flight/utility** for a planet-scarring duel across the skies, craters, and Mantle.
- **Core Spellbook Pillars**:
  - **Destructive / Offensive**: Scales from starter bolts and knockback pulses up to mountain-carving orbs, trench-cutting beams, and channeled orbital cataclysms.
  - **Protection**: Barriers, persistent defensive domes, active deflections, and raised stone bastions.
  - **Utility**: Transformative systemic capabilities—most notably **Flight**, blink/dash surges, gravity wells, terrain manipulation, and mana/aura amplification.

### Branch 2: Procedural Small Planet & Layered Anatomy
- **Per-Run Procedural Planet**: Every run seeds a fresh spherical world with distinct terrain relief, biome mood, surface props, and encounter layout.
- **Scale ("Visible Curvature & Easily Circled")**: Target working radius **~100m–200m** (finalized during Phase 2 traversal tuning) so horizon drop is immediately visible on foot and flying a full lap takes seconds.
- **Five Concentric Layers**:
  1. **Atmosphere**: Brooding sky scattering shell, storm/cloud strata, and upper flight/orbit ceiling.
  2. **Surface Props**: Procedurally anchored monoliths, deadwoods, ruined pillars, crystal spires, and boulders that detach/shatter when their ground is blasted away.
  3. **Crust**: Outer biome surface layer (easily sculpted and scarred from Act I).
  4. **Mantle**: Denser subterranean rock laced with glowing ember/magma veins; requires mid/high-tier spell power to carve deeply.
  5. **Nucleus**: Incandescent inner planetary core at `(0, 0, 0)` protected by a Core Integrity pool.

### Branch 3A: Modular Spellbook Crafting (Noita / Ars Nouveau Model)
- **Ordered Component Chains**: Spend XP to unlock components and slot them into Spellbook pages (each page bound to a quick-cast slot).

| Category | Starter / Core Components | Mid / Endgame Components |
| :--- | :--- | :--- |
| **Form (Delivery)** | `Self`, `Orb`, `Pulse`, `Terrain-Touch` | `Beam`, `Barrier Dome`, `Ritual Sigil`, `Nova`, `Orbital Drop` |
| **Effect (Payload)** | `Carve Blast`, `Telekinetic Push`, `Ward Shield`, `Terrain Raise` | `Flight`, `Blink Dash`, `Deflect`, `Gravity Well`, `Magma Melt`, `Mana Siphon` |
| **Modifiers & Triggers** | `Amplify`, `Efficiency`, `Duration`, `Cooldown` | `Overcharge` (hold-to-scale DBZ blast), `Ritual Channel` (slow cast = massive scale), `Split / Multicast`, `Pierce`, `Homing`, `Trigger-on-Impact` |

- **Crafting Skill Expression**: Every component alters **Mana Cost**, **Charge/Cast Time**, **Cooldown / Recoil**, and consumes expandable **Spellbook Slot Capacity**. Winning against the Final Boss rewards crafting complementary pages (e.g., fast skirmish/deflect, heavy finisher, reliable dome/bastion, and sustainable flight).

### Branch 3B: Pure Sorcery Combat Spectrum (Kinetic DBZ ↔ Tactical Ritual)
- **Pure Sorcery (No Martial-Arts Melee Tree)**: Every offensive, defensive, knockback, and mobility action comes from the Spellbook.
- **Kinetic / Action Builds**: Fast spell-slinging, telekinetic slams into rock faces, active **Aura Charging** (hold stance to surge mana with glowing aura + wind/pebble lift), active **Spell Deflection**, and head-to-head **Beam Struggles** against Elites and the Final Boss.
- **Tactical / Ritual Builds**: Deliberate casting centered on positioning, persistent **Defensive Domes**, **Terrain Manipulation** (raising bastions, carving trenches/cover), and slow-channeled **Ritual Invocations** (Spirit-Bomb spheres, gravity traps, seismic eruptions) that reward setup over twitch reflex.
- **Mixable Freedom**: Players can specialize strictly in Kinetic, strictly in Tactical/Ritual, or blend both in one Spellbook.

### Branch 4: Planetary Destruction Rules
- **Tiered Strata Hardness**: Crust carves readily; Mantle resists low-power casts and bleeds glowing heat; Nucleus resists everything except endgame-power impacts.
- **Destructible Nucleus ("5 Minutes on Namek" Meltdown)**:
  - Piercing down to and cracking the **Nucleus** triggers a dramatic **Planetary Meltdown Countdown**: brooding skies shift to storm-crimson lightning, magma geysers and seismic tremors rock the globe, and a countdown ticks toward total detonation.
  - **Climax Tension**: Finish the Final Boss before the planet shatters (or face planetary annihilation).
  - **Solid Fracturing Core**: During the countdown, the Nucleus stays physically solid at `(0, 0, 0)` until `t = 0` detonation so combat never breaks into an infinite void.
- **Hybrid Floating Terrain**: Tiny isolated voxel scraps around blast edges are pruned into falling boulders/dust, while severed cliffs and large rock slabs remain suspended as iconic DBZ shattered-battlefield landmarks.

### Branch 5: First-Person Perspective & Spherical Mobility
- **First-Person Sorcerer View**: Direct crosshair precision for beam sweeping, crater digging, and exact ritual/terrain placement, maximizing planetary horizon scale and visceral impact.
- **Diegetic First-Person Feedback**: Expressive casting hands + floating Spellbook viewmodel, peripheral screen-edge DBZ aura flare, dynamic FOV kicks and speedlines during Aura Charge/Flight, and clean directional threat/seal indicators.
- **Grounded → Flight Curve**: Act I emphasizes grounded spherical walking, jumping, and crater-wall clambering; crafting `Flight` transitions smoothly into **horizon-aligned 3D flight** (no disorienting involuntary camera roll).

### Branch 6: Open Planetary Hunt (No Hard Timer)
- **Player-Paced Escalation**: No stressful countdown rushing Spellbook crafting—exploration and encounter pacing are player-driven.
- **Spherical Encounter Geography**:
  - **Tiered Minion Nests**: Distributed cleanly around the sphere, scaling in threat and XP yield away from the landing site.
  - **Planetary Seals & Guardians**: Ancient landmark shrines guarded by elite sorcerers/beasts; shattering Seals grants major XP bursts / rare Spellbook components and weakens the seal binding the Final Boss.
  - **Awakening the Final Boss**: Breaking the required Planetary Seals triggers the Boss's dramatic arrival onto the scarred planet.

### Branch 7: Dark Anime Art & Audio Direction
- **Visual Identity (*Jujutsu Kaisen* × *Solo Leveling* × *Namek at Dusk*)**: Stepped cel-shading, dark ink silhouette contours, moody high-contrast planetary atmospheres, and razor-sharp HDR emission on spells, ritual glyphs, and magma veins.
- **Impact & Audio Juice**: 2–4 frame monochrome anime **impact frames** on mega-detonations and Beam Struggle victories, radial screen-space shockwaves, deep sub-bass seismic rumbles, and escalating orchestral/synth combat audio during Boss & Meltdown states.

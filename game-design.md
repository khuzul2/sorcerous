# Game Design Document (Living Draft)

> [!NOTE]
> This is a living document. We will lock in decisions branch-by-branch as we walk through the design tree together.

## 1. High-Level Concept
A **Dragon Ball-style sorcery action game** set on a **fully destructible small planet**, where high-impact spells, energy blasts, ritual invocations, and beam struggles physically carve craters, raise bastions, and reshape a spherical world in real time.

## 2. Core Experience Pillars *(Provisional)*
1. **Escalating Devastation**: Combat leaves permanent, readable scars on the battlefield—by the climax of a fight, the terrain itself tells the story of the battle.
2. **Zero-to-Godlike 3D Spherical Progression**: Start grounded on a curved miniature world and craft your way up to effortless 3D flight, towering wards, and planet-scarring sorcery in a single 30–60 minute run.
3. **Visceral Spell Impact ("Dragon Ball Feel")**: Aura charge-ups, impact frames, shockwaves, beam struggles, and flying rock debris that sell godlike power.
4. **Expressive Sorcery Builds**: Pure sorcery spanning both **fast kinetic action builds** and **deliberate tactical/ritual builds**—no melee bloat, all depth in the Spellbook.

---

## 3. Design Decision Tree (To Be Resolved)

| Branch | Decision Area | Status | Locked Choice |
| :--- | :--- | :--- | :--- |
| **1. Core Loop & Run Arc** | Mode, Duration & Escalation | ✅ Locked | Single-player **30–60 min rapid-escalation run** (plus Sandbox): kill minions for XP → craft/upgrade spells in Spellbook (Destruction, Protection, Utility like Flight) → face **Final Boss** in a planet-shattering climax |
| **2. Planet Scale & Anatomy** | Size, Curvature, Layers | ✅ Locked | **Procedurally generated small planet** per game (~100–200m radius, visible horizon curvature, easy to circle); layered: **Atmosphere → Surface Props → Crust → Mantle → Nucleus** |
| **3. Spellbook & Combat** | Crafting model & Combat spectrum | ✅ Locked | **Modular Spell Slots** (Noita/Ars Nouveau-style) + **Pure Sorcery** spanning **Kinetic DBZ action** (aura charge, deflections, beam struggles) and **Tactical/Ritual sorcery** (domes, positioning, terrain sculpting) |
| **4. Destruction Rules** | Layer hardness, Nucleus fate (indestructible vs. planet-break), Floating chunks | 🟡 Next | *TBD* |
| **5. Mobility & Camera** | Grounded start → Crafted Flight; Lock-on vs. Free-aim camera | ⚪ Pending | *TBD* |
| **6. Enemies & Minion Ecology** | Minion archetypes, spawns/camps, elite triggers, Final Boss arrival | ⚪ Pending | *TBD* |
| **7. Art & Audio Direction** | Anime cel-shaded vs. Stylized PBR; Atmosphere & Impact VFX | ⚪ Pending | *TBD* |

---

## 4. Locked Design Choices & Principles

### Branch 1: Core Loop & 30–60 Minute Power-Escalation Run
- **Session Length & Pacing**: Each game runs **~30–60 minutes** and develops rapidly from humble beginnings to godlike Dragon Ball-scale sorcery within a single sitting (paired with a Sandbox mode for freeform spell experimentation).
- **Three-Act Run Arc**:
  1. **Act I — Gearing Up (Early Game)**: Player starts grounded on the procedural planet, hunting minions to gain **XP** and crafting foundational spells in their **Spellbook**.
  2. **Act II — Ascension (Mid Game)**: Rapidly scaling spellcraft unlocks stronger offensive blasts, defensive wards, and transformative **utility spells (including Flight)**, turning the whole sphere into a 3D playground while combat begins visibly scarring the crust.
  3. **Act III — The Final Boss (Climax)**: The **Final Boss** arrives. A well-crafted Spellbook empowers the player with **massive-scale destructive spells**, **powerful protection spells**, and **high-tier utility/flight** to survive and win a cataclysmic battle across (and through) the planet.
- **Core Spellbook Pillars**:
  - **Destructive / Offensive Spells**: Scale from small early skirmish casts up to massive crater-carving blasts, trench-cutting beams, and delayed ritual cataclysms.
  - **Protection Spells**: Barriers, defensive domes, deflections, terrain bastions, and wards needed to survive escalating threats and the Final Boss.
  - **Utility Spells**: Transformative non-damage magic—most notably **Flight**, mobility, terrain manipulation, and arcane tooling—making progression feel systemic rather than just bigger numbers.
- **Skill Expression in Crafting**: Build quality matters—winning against the Final Boss rewards thoughtful Spellbook crafting and synergy across offense, defense, and utility.

### Branch 2: Procedural Small Planet & Layered Anatomy
- **Per-Game Procedural Planet**: Every game generates a fresh, seeded spherical world.
- **Scale ("Visible Curvature & Easily Circled")**: Small enough that horizon curvature is immediately palpable and circling the globe is effortless once mobile/airborne (target working range: **~100m–200m radius**, refined during movement prototyping).
- **Five Concentric Planetary Layers**:
  1. **Atmosphere**: Atmospheric scattering / sky shell, weather/cloud bands, and an upper altitude envelope.
  2. **Surface Props**: Procedurally scattered landmarks & breakables (trees, ruins, pillars, crystals, boulders) anchored to the crust.
  3. **Crust**: Outer biome terrain layer (soil, grass, rock, snow, sand).
  4. **Mantle**: Deeper, denser subterranean strata exposed by heavy craters and beam trenches.
  5. **Nucleus**: Inner planetary core at `(0, 0, 0)`.

### Branch 3A: Modular Spellbook Crafting (Noita / Ars Nouveau Model)
- **Component-Chain Architecture**: Players spend XP to unlock spell components and slot them into ordered chains inside Spellbook pages:
  - **Form / Delivery**: `Self`, `Orb / Projectile`, `Beam`, `Barrier / Dome`, `Zone / Ritual Sigil`, `Nova`, `Terrain-Sculpt`.
  - **Effect / Payload**: `Blast / Carve`, `Terrain-Raise`, `Shield / Deflect`, `Flight`, `Blink / Dash`, `Telekinetic Knockback`, `Gravity-Well`, `Drain / Heal`.
  - **Modifiers & Triggers**: `Amplify / Scale`, `Overcharge` (hold-to-charge DBZ power scaling), `Ritual-Channel` (deliberate cast for huge efficiency/scale), `Split / Multicast`, `Pierce`, `Homing`, `Trigger-on-Impact`, `Duration`, `Efficiency`.
- **Meaningful Crafting Tradeoffs**: Every added component modifies **Mana Cost**, **Charge/Cast Time**, **Cooldown / Recoil**, and consumes **Spellbook Slot Capacity** (expandable via XP). Crafting well means balancing devastating finishers with sustainable skirmish casts, reliable protection, and flight/utility upkeep.

### Branch 3B: Pure Sorcery Combat Spectrum (Kinetic DBZ ↔ Tactical Ritual)
- **Pure Sorcery Identity (No Martial-Arts Melee Tree)**: All offense, defense, knockback, and movement augmentation comes from the Spellbook, keeping combat depth and animation scope focused cleanly on magical mastery.
- **Two Complementary Playstyle Axes (Mixable in One Spellbook)**:
  - **Kinetic / Action Sorcery (DBZ Feel)**: Fast blasts, telekinetic knockbacks that slam enemies into terrain, active **Mana/Aura Charging** (iconic DBZ power-up stance), active **Spell Deflection**, and head-to-head **Beam Struggles** against Elites and the Final Boss.
  - **Tactical / Ritual Sorcery**: Deliberate, slower-cast magic emphasizing positioning, persistent **Defensive Domes / Wards**, **Terrain Manipulation** (raising rock cover, reshaping chokepoints, fortifying craters), and high-payoff channeled **Ritual Invocations** (e.g., Spirit-Bomb-style spheres, orbital cataclysms, gravity traps) that reward preparation over twitch reflexes.
- **Build Diversity Principle**: Spell categories must make pure-kinetic, pure-tactical/ritual, and hybrid Spellbooks equally viable paths to defeating the Final Boss.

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
| **3. Spellbook & Combat** | Crafting, Controls & Combat spectrum | ✅ Locked | **Infinite-reuse modular components** across **3 active slots (`LMB` / `RMB` / `MMB`)** + `Hold Q` slow-mo Grimoire Ring & `Scroll` 3-Chapter flip; universal **Tap vs. Hold-to-Charge** casting; **Beam Struggles** (`T` Arcane Surge) + **Tactical/Ritual** parity |
| **4. Destruction Rules** | Layer hardness, Nucleus fate & Floating chunks | ✅ Locked | **Tiered Crust/Mantle + Destructible Nucleus**: cracking Nucleus fires a **lethal one-shot blast (unless Protection is active)**, detonates uncracked Seals, summons the Final Boss & starts the **"Namek Meltdown" countdown**; **Hybrid Floating Terrain** |
| **5. Mobility, Vitals & Hazards** | First-person view, Mana flight, Space & Vitals | ✅ Locked | **First-Person Sorcerer View**; Mana-draining **Flight** (continuous) & **Teleport/Blink** (burst); **Near-Space Exosphere** (hypoxia + cryo unless Protected); **Aura Buffer + Life Core HP** (Essence Motes, 3.5s Rally, limited Cracked-Seal Respawns) |
| **6. Progression & Ecology** | Drafts, Nests, Seals & Boss trigger | ✅ Locked | **Open Planetary Hunt** — **Guided 4-Card Level-Up Drafts** (guaranteed Lvl 4 `Flight` offer + auto slot scaling) & **3-Card Seal Apex Drafts**; breaking Seals (or early Nucleus crack) awakens the Final Boss |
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
- **Five Concentric Layers & Exosphere**:
  1. **Atmosphere & Near-Space Exosphere**: Brooding breathable sky shell (`R_surface` to `R_atmo`), transitioning above `R_atmo` into a **Near-Space Vacuum Zone** up to a hard orbital boundary (`R_max_orbit`). Actors *can* fly into Near-Space—audio muffles to vacuum silence and unprotected players suffer rapid **Hypoxia + Cryo damage** unless shielded by active **Protection** (`Ward Shield` / `Barrier Dome`).
  2. **Surface Props**: Procedurally anchored monoliths, deadwoods, ruined pillars, crystal spires, and boulders that detach/shatter when their ground is blasted away.
  3. **Crust**: Outer biome surface layer (easily sculpted and scarred from Act I).
  4. **Mantle**: Denser subterranean rock laced with glowing ember/magma veins; requires mid/high-tier spell power to carve deeply (exposed deep magma inflicts contact burn + thermal knockback if unwarded).
  5. **Nucleus**: Incandescent inner planetary core at `(0, 0, 0)` protected by a Core Integrity pool.

### Branch 3A: Modular Spellbook Crafting, Progression & Field Loadout UX
- **Infinite-Reuse Component Library**: Once a component is unlocked during a run, it acts as a **reusable template** that can be slotted into any number of Spellbook spells simultaneously (constrained per spell only by **Slot Capacity** and **Mana Cost**).
- **Guided Grimoire Draft Progression (Option 4A-3)**:
  - **Level-Up = 4-Card Bucketed Draft**: Earning XP from minions pops a **4-card draft** of unowned components balanced across `Form`, `Effect`, and `Modifier/Trigger` buckets (filtered against unusable orphan modifiers), backed by **2–3 Arcane Rerolls** per run (`+1` per cracked Seal).
  - **Guaranteed Ascension Window**: If mobility has not yet been drafted, **`Flight`** is guaranteed to appear in the **Level 4** draft (and on the **1st Seal break**).
  - **Automatic Slot-Capacity Scaling**: Max components per spell upgrades automatically at milestone levels (**3 slots** at Lvl 1 → **5** at Lvl 4 → **7** at Lvl 8 → **9** at Lvl 12)—never diluting drafts with "+1 slot" filler cards.
  - **Planetary Seals = 3-Card "Apex Relic Draft"**: Shattering a guarded Planetary Seal opens an exclusive **3-card Apex Draft** of game-warping high-tier components (`Beam`, `Orbital Drop`, `Barrier Dome`, `Overcharge`, `Ritual Channel`, `Split / Multicast`, `Magma Melt`).

| Category | Starter / Core Components | Mid / Endgame & Seal Apex Components |
| :--- | :--- | :--- |
| **Form (Delivery)** | `Self`, `Orb`, `Pulse`, `Terrain-Touch` | `Beam`, `Barrier Dome`, `Ritual Sigil`, `Nova`, `Orbital Drop` |
| **Effect (Payload)** | `Carve Blast`, `Telekinetic Push`, `Ward Shield`, `Terrain Raise` | `Flight`, `Blink Dash`, `Deflect`, `Gravity Well`, `Magma Melt`, `Mana Siphon`, `Vital Sanctuary` |
| **Modifiers & Triggers** | `Amplify`, `Efficiency`, `Duration`, `Cooldown` | `Overcharge` (raises max charge tier/multiplier), `Ritual Channel` (slow cast = massive scale), `Split / Multicast`, `Pierce`, `Homing`, `Trigger-on-Impact` |

- **3-Slot Active Loadout & Diegetic Re-Equip UX (Option 3A-1)**:
  - **3 Active Equipped Spells**: **Left Hand (`LMB`)**, **Right Hand (`RMB`)**, and **Central Core (`MMB`)**.
  - **Field Re-Equip — Diegetic Grimoire Ring (`Hold Q` + Click)**: Holding **`Q`** flares open the floating Spellbook into a Dark Anime rune ring of all crafted spells under **25% tactical time-dilation**; hovering a spell and clicking **`LMB`, `RMB`, or `MMB`** immediately binds it to that exact slot.
  - **3-Chapter Stance Flip (`Mouse Wheel`)**: Outside the ring, scrolling **`Mouse Wheel Up / Down`** flips the floating 3D Spellbook viewmodel between **3 saved `[LMB | MMB | RMB]` Chapters** for instant preset switching.
  - **Spellbook Workshop (`Tab`)**: Opens the full component-chain crafting and naming editor (with pause / heavy time-dilation outside active clashes).

### Branch 3B: Pure Sorcery Combat Spectrum, Charging & Beam Struggles
- **Pure Sorcery (No Martial-Arts Melee Tree)**: Every offensive, defensive, knockback, and mobility action comes from the Spellbook.
- **Universal Tap-to-Cast vs. Hold-to-Charge (`Aura Charge`)**:
  - Every castable spell can be **tapped** for fast base cost/power or **held to Aura Charge**—consuming additional Mana while surging DBZ aura, wind, and rising pebbles to amplify damage, carve radius, and `clash_power` on release. Slotting `Overcharge` raises this charge ceiling to devastating Tier-2/Tier-3 breakpoints.
- **Kinetic / Action Builds**: Fast dual-hand spell-slinging, telekinetic rock slams, active **Spell Deflection**, and head-to-head **Beam Struggles**:
  - **Beam Struggle Controls**: Locking opposing beams drains **continuous Mana/sec** to hold ground; pressing **`T` (Arcane Surge)** expends a burst of Mana to fire a shockwave pulse down your beam that shoves the clash sphere toward the enemy.
- **Tactical / Ritual Builds**: Deliberate casting centered on positioning, persistent **Defensive Domes**, **Terrain Manipulation** (raising bastions, carving trenches/cover), `Vital Sanctuary` sustain zones, and slow-channeled **Ritual Invocations** (Spirit-Bomb spheres, gravity traps, orbital drops) that reward setup over twitch reflex.
- **Mixable Freedom**: Players can specialize strictly in Kinetic, strictly in Tactical/Ritual, or blend both in one Spellbook.

### Branch 3C: Vitals, Mana Economy & Limited Seal Respawns (Option 1A)
- **Dual-Layer Health Bar**:
  1. **Innate Aura Buffer (~30% outer layer)**: Absorbs stray chip damage and minor grazes; recharges automatically after **4 seconds without taking damage**.
  2. **Life Core (~70% true HP)**: Never passively regenerates out of combat (preventing "fly to the far side of the planet and wait" cheeses).
- **3 Active Life-Core Recovery Paths**:
  1. **Essence Motes**: Killed minions, shattered Seals, and Boss stagger thresholds release homing crimson/gold essence orbs (wide aerial vacuum radius) restoring HP and Mana bursts.
  2. **DBZ Counter-Rally (3.5s Window)**: Taking Life Core damage leaves a decaying white rally bar; landing a **Charged Spell**, **Deflection**, or **Beam Struggle victory** within 3.5s converts that white segment back into real HP.
  3. **Seal Breaks & Ritual Sustain**: Cracking a Planetary Seal restores 100% HP/Mana; Tactical/Ritual builds can also slot `Vital Sanctuary` for high-Mana engineered sustain.
- **Active Protection Layer (`Ward Shield` / `Barrier Dome`)**: Projects a dedicated high-integrity **Arcane Barrier** above Aura Buffer—mandatory to survive the **Nucleus Crack one-shot blast** and **Near-Space Exosphere hypoxia/cryo drain**.
- **Mobility Mana Drain & Recovery Loop**:
  - **Mobility Costs**: All mobility magic consumes Mana—**`Flight`** drains continuous Mana/sec while airborne; **`Blink Dash`** costs a flat per-use Mana burst.
  - **Mana Regen**: Brisk passive Mana regeneration while grounded and idle (paused/reduced during active Flight or Hold-to-Charge), supercharged by **instant Mana refunds** on Spell Deflections, Essence Motes, Seal breaks, and `Mana Siphon` hits.
- **Failure & Cracked-Seal Respawn Anchors**:
  - Already-cracked **Planetary Seals** leave permanent glowing crust scars that act as **Respawn Anchors**, drawing from a **strictly limited run respawn pool** (e.g., 2–3 Soul Tethers; `t = 0` planetary Meltdown detonation bypasses respawns and ends the run).

### Branch 4: Planetary Destruction Rules & Early Nucleus Cataclysm
- **Tiered Strata Hardness**: Crust carves readily; Mantle resists low-power casts and bleeds glowing heat; Nucleus resists everything except Tier-3 endgame-power impacts.
- **Destructible Nucleus ("5 Minutes on Namek" Meltdown & Skip-Ahead Risk/Reward)**:
  - Piercing down to and cracking the **Nucleus** unleashes a **cataclysmic Core Shockwave** (**instant lethal one-shot** unless active **Protection** absorbs the blast!).
  - **Chain Detonation of Seals**: Cracking the Nucleus immediately **explodes all remaining uncracked Planetary Seals** (forfeiting their Apex Drafts/anchors) and **force-awakens the Final Boss** straight into the **Planetary Meltdown Countdown**—while Seals you *already* cracked remain valid Respawn Anchors until your Soul Tethers run out or `t = 0` detonation hits.
  - **Climax Tension & Solid Core**: Brooding skies shift to storm-crimson lightning, magma geysers rock the globe, and the fracturing Nucleus stays physically solid at `(0, 0, 0)` until `t = 0` total detonation so combat never falls into an infinite void.
- **Hybrid Floating Terrain**: Tiny isolated voxel scraps around blast edges are pruned into falling boulders/dust, while severed cliffs and large rock slabs remain suspended as iconic DBZ shattered-battlefield landmarks.

### Branch 5: First-Person Perspective & Spherical Mobility
- **First-Person Sorcerer View**: Direct crosshair precision for beam sweeping, crater digging, and exact ritual/terrain placement, maximizing planetary horizon scale and visceral impact.
- **Diegetic First-Person Feedback**: Expressive casting hands + floating Spellbook viewmodel, peripheral screen-edge DBZ aura flare, dynamic FOV kicks and speedlines during Aura Charge/Flight, and clean directional threat/seal indicators.
- **Grounded → Flight Curve**: Act I emphasizes grounded spherical walking, jumping, and crater-wall clambering; crafting `Flight` transitions smoothly into **horizon-aligned 3D flight** (no disorienting involuntary camera roll).

### Branch 6: Open Planetary Hunt (No Hard Timer)
- **Player-Paced Escalation**: No stressful countdown rushing Spellbook crafting—exploration and encounter pacing are player-driven.
- **Spherical Encounter Geography**:
  - **Tiered Minion Nests**: Distributed cleanly around the sphere, scaling in threat and XP yield away from the landing site.
  - **Planetary Seals & Guardians**: Ancient landmark shrines guarded by elite sorcerers/beasts; shattering Seals restores 100% HP/Mana, grants a **3-card Apex Relic Draft** + `+1` Reroll, anchors a **limited Respawn Scar**, and weakens the seal binding the Final Boss.
  - **Awakening the Final Boss**: Breaking all required Planetary Seals—or recklessly cracking the **Nucleus** early behind active Protection (detonating all remaining uncracked Seals at once)—triggers the Boss's dramatic arrival onto the scarred planet.

### Branch 7: Dark Anime Art & Audio Direction
- **Visual Identity (*Jujutsu Kaisen* × *Solo Leveling* × *Namek at Dusk*)**: Stepped cel-shading, dark ink silhouette contours, moody high-contrast planetary atmospheres, and razor-sharp HDR emission on spells, ritual glyphs, and magma veins.
- **Impact & Audio Juice**: 2–4 frame monochrome anime **impact frames** on mega-detonations and Beam Struggle victories, radial screen-space shockwaves, deep sub-bass seismic rumbles, and escalating orchestral/synth combat audio during Boss & Meltdown states.

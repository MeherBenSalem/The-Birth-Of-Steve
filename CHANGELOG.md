# Changelog

## Unreleased

### Config

- Memory abilities can be turned off. In `config/tbos-common.json`, set
  `memoryAbilities.enabled` to `false`: no abilities are offered or can be cast, the
  ability keys do nothing and the ability strip is hidden. Passive Memories still drop.
  The default, `true`, changes nothing. Restart after changing it.

## 1.0.3

### Fixes

- **The Fabric 1.20.1 and 1.21.1 versions no longer crash at launch.** The game
  stopped while loading with a mixin error ending in "No refMap loaded", because the
  Fabric jar never told the game where to find the mod's name mappings. The mappings
  are now named, so the mod loads on Fabric again. Forge, NeoForge and the 26.x
  versions were not affected.

### Changes

- Supported versions are now 1.20.1 (Fabric, Forge), 1.21.1, 26.2 and 26.3 (Fabric,
  NeoForge). There is no 26.1.2 build any more; use the 26.2 jar.
- The 1.21.1 jars only accept Minecraft 1.21.1, and Fabric jars name their exact
  Minecraft version.

## 1.0.2

### Fixes

- **Party members are no longer shut out of a sealed room.** A combat room seals as
  soon as the first member is inside, which left anyone a few steps behind locked
  out until it was cleared. Walking up to the seal from the corridor or stairwell now
  brings a party member inside to join the fight. The seal still keeps monsters in
  and nobody can leave early; the final-boss gate and the reward route stay shut
  until their usual conditions are met.
- The 1.20.1 Forge file now only accepts Minecraft 1.20.1. It used to accept every
  version up to 1.21.x, so it could be loaded on the wrong game version and crash
  instead of showing a clear version error.

### Config

- The Memory ability strip can be moved or hidden. In `config/tbos-client.json`,
  under `abilityHud`: `visible` (true or false), `anchor` (BOTTOM_CENTER, BOTTOM_LEFT,
  BOTTOM_RIGHT, TOP_LEFT, TOP_CENTER or TOP_RIGHT) and `offsetX` / `offsetY` in GUI
  pixels. The defaults keep it where it was, above the hotbar. Restart the game after
  changing them.

## 1.0.1 - 2026-11-03

### Fixes

- **Server freeze when a dungeon site loads.** On 1.21.1, 26.1.2, 26.2 and 26.3 the
  server could stop permanently, with the client still rendering and quitting
  hanging, the first time a chunk holding a Meridian Archive site loaded. It was most
  likely with large world-generation packs. Site blocks were being placed from
  inside the chunk-load callback; they are now placed on the next server tick, the
  way 1.20.1 already did.
- Site blocks now wait until every chunk under the site is loaded, not only its four
  corners, so wide sites no longer force their middle chunks to load.

## 1.0.0 - 2026-10-28

The Birth of Steve is now **Remnants: Roguelite Dungeons**. The campaign stays as its
prologue, and the Fractured Archive becomes a repeatable endgame. Full notes:
[`patchnotes/1.0.0.md`](https://github.com/MeherBenSalem/The-Birth-Of-Steve/blob/main/patchnotes/1.0.0.md).

### Remember or Forget

- **Memory Keys** (tier 1 to 20) open Expeditions from any Waystone or the Curator
  Gateway. Each tier adds 10% enemy health and 5% damage.
- **Eight Distortions** add Heat for better rewards: Fortified, Tyrannical,
  Bolstering, Volatile, Haunted, Frailty, Hourglass and Amnesia.
- **Remember or Forget** at every gateway: bank your Recollection (Renown, Relics and
  a better key, multiplied by Momentum) or vote to go deeper for +0.25 Momentum.
  Failing a run loses everything unbanked.
- **Recollections**: use a key inside any vanilla or modded structure for an
  Expedition seeded from it, once per structure.

### Progression

- **The Archive Codex** (N or `/codex`): Renown levels 1 to 30, sixteen Insights with
  free respec, a Bestiary, personal records, the server's Hall of Records and a
  Weekly Recollection.
- **Relics**: generated vanilla weapons and armor in six rarities with rolled affixes
  and four Remnant signatures. Rare finds raise a beam, Epic ones are announced.
- **Parties**: `/party` with up to four players, party frames, and shared Expeditions.

### Also

- Expedition HUD, an Expeditions advancement tab, 27 new sounds, a new icon set and
  logo, and `/expedition reroll` plus a Rewrite Draft button for Second Draft.
- **Minecraft 26.3** support (Fabric and NeoForge).
- Archive creatures are tagged `#remnant_mobs:never_leveled` for Remnants: RPG Mobs,
  and Remembering grants RPG Attribute System Valor when it is installed.

### Fixes

- Fabric 1.20.1 and 1.21.1 now register the Memory loadout and Memory slot keys.
- The Waystone can be crafted on 1.21.1 again (its recipe failed to parse).

## 0.10.1 - 2026-09-12

### Existing worlds

- **Fracture Shrines now appear in already-created Overworlds.** The plan was
  already seed-derived and built on chunk load, but chunks that were already
  resident when a world first saw the mod could miss that callback. Startup now
  scans loaded Overworld chunks and queues any unbuilt shrine already in memory.
  Distant shrines still wait until you travel to them; nothing force-loads the
  192–640 ring. Backup first: a shrine carves a small ruin, and the Meridian
  Archive is still placed only when you use the Survey Map.

## 0.10.0 - 2026-09-07

### Greek GUI

- **Archive and Memory UI use a shared Greek marble atlas.** Journal, quest HUD,
  floor intro, puzzle HUD, and Memory screens draw from panels, ornaments, and
  ability icon atlases instead of flat color fills and old journal sprites.
- **Living Memory ability icons are atlas-backed.** Actives and artifacts sample
  the Greek icon sheet for a consistent bronze-on-ivory look.

## 0.9.0 - 2026-09-05

### Living Memories

- **Archive runs now draft a combat memory build.** Clearing rooms offers three
  choices; equip up to three actives and discover passives that only apply inside
  the Fractured Archive.
- **Six actives and twelve artifacts.** Echo Lance, Recall, Parallax Step,
  Resonant Guard, Reconstruct, and Memory Well, plus prism, conduit, and bulwark
  artifacts that redirect, transfer, and rebuild cover.
- **Expedition pacing.** Floor one teaches the build, later floors add sockets,
  Overwrite temptation, and a climax/extraction choice. Open the Memory screen
  from the Archivist's Journal or the new keybind.

## 0.8.0 - 2026-08-31

### Texture refresh

- **Archive floor themes have new block textures.** Catalogue, Choir, Descent,
  Gallery, Labyrinth, Unwritten, Vault, and Wake floors, floor sides, and walls
  are redrawn.
- **Key campaign items have new icons.** Archive Survey Map, Cantor Sigil,
  Chronicle Shard, Yesterglass Lens (intact and cracked), Curator Core, Memory
  Plate, and Recalled Hour use refreshed item textures.

## 0.7.1 - 2026-08-25

### Archivist's Journal

- **The Journal is now a 3D book.** It uses the former Notes Blockbench model and
  atlas; the flat PNG icon is gone.
- **Last Archivist's Notes removed.** Fracture Coffers no longer drop a second
  book. Scene lore stays on Memory Plates; the Journal remains the only guide book.
- Existing inventories that still hold `tbos:starter_tome` will show an unknown
  item after updating (no datafixer).

## 0.7.0 - 2026-08-16

### Waystones

- **Waystones save a Fractured Archive floor.** Each generated floor has exactly
  one Waystone chamber off the start. Right-click it to leave for the Overworld
  without ending the run; right-click any Waystone outside to return to that
  floor. Generated copies cannot be broken. Crafted copies (Archive Stone,
  Chronicle Bronze, Lenswork Crystal) can be placed and broken in the Overworld.
- **Dungeon Waystones always return to the Overworld.** Using one inside the
  Fractured Archive no longer teleports you to the same floor, and the run no
  longer yanks you back after you leave.

### The Last Curator

- **The Last Curator no longer locks its core behind Memory Anchors.** Crossing
  200 or 100 health seals it for three seconds, then it takes damage again.
- **The Curator fight no longer kills the 26.x client** when the core is exposed
  or the fight moves into Revision.

## 0.6.0 - 2026-08-12

### The Archive Speaks

- **The Archivist's Journal now carries the last archivist's voice.** Each story
  step still tells you what to do; the detail pane also keeps a short recollection
  of why the day was filed and never closed.
- **Fracture Shrines announce themselves.** The first time you reach one, an overlay
  names the Observatory, Curator Workshop, or Evacuation Gate. Opening its coffer
  speaks in the same voice, and the kit now includes the **Last Archivist's Notes**.
- **The Notes are readable.** Right-click the tome found in a coffer to turn six
  short pages — one for each Memory Plate scene. They are not granted on join; the
  Journal remains the spawn item.
- **Memory Plates and chamber lines are longer.** Plate tooltips hold a second
  sentence, the Parallax Atrium speaks on its first recall, and Hall, Choir,
  Meridian, and Curator begin-lines lead with voice before the how-to.
- **Echoes of the Past no longer shouts debug English.** Room intros, encounter
  waves, cache seals, and floor title cards use the Archive lexicon, including a
  one-line blurb per named floor. Sleeping in the Fractured Archive is refused with
  a proper message.

## 0.5.0 - 2026-08-09

### The Last Curator, rebuilt

- **The Overworld campaign's final boss is now a creature of its own** rather than
  a reskinned iron golem. The Last Curator fights on a two-beat rhythm: it dashes
  to close the gap, then winds up and detonates an ember burst that ignites
  everything within seven blocks. The wind-up fans its wing-arms wide well before
  the blast lands, so the burst is dodgeable by reading the boss instead of the
  health bar.
- **Fought outside its site, the Curator does not die the first time.** The first
  killing blow burns it back to half health and turns its bar red for a second,
  angrier pass. Inside the Hall it still follows the authored three-phase curve —
  the site owns that fight.
- **Minotaurs now roam the Fractured Archive's chambers**, in the Elite Echoes and
  Ruined Guardian encounter pools. They plant themselves to swing, so the danger is
  being cornered by one in a corridor rather than trading hits in the open.
- Added the **Starter Tome**, a new item.

### For contributors

- **1.20.1's GameTest suite passes for the first time.** Four causes: 1.20.1's
  vanilla mock-player helper never attaches a netty channel, which Forge's login
  path dereferences (fixed by backporting the `EmbeddedChannel` line Mojang added
  later); the mock observer was a valid combat target on 1.20.1, so mobs abandoned
  the victim each fixture handed them; `archive_run_entry` assumed the Archive
  dimension was absent, which is only true on the newer targets; and
  `phase_geometry_round_trip` leaked the armor stand it spawns as a deliberate
  obstacle, which then cancelled a *neighbouring* fixture's transition on the next
  run.
- **The GameTest world is never reset between runs.** `<version>/<loader>/run` had
  reached 151 MB, carrying leaked entities and site SavedData forward, and that
  accounted for most of what looked like flakiness. Wipe it before trusting a red
  1.20.1 result.
- Two `.gitignore` scoping bugs fixed: the root file ignored `/tools`, so the
  texture and model authoring sources were never tracked, and `1.20.1/.gitignore`
  ended with a bare `run` that also matched the mod's own `com/nightbeam/tbos/run`
  package, leaving all 16 of its files untracked.
- Adding an entity is now scripted rather than hand-repeated: `tools/models/`
  holds the Blockbench-to-Java model generator, the legacy entity port, and the
  Curator swap, each idempotent and each failing loudly if an anchor stops matching.

### Minecraft 26.2 support

- **The mod now runs on Minecraft 26.2 as well as 26.1.2**, on both loaders.
  Every release now publishes four downloads; pick the one matching your
  Minecraft version *and* your loader:
  `tbos-neoforge-26.1.2-<version>.jar`, `tbos-fabric-26.1.2-<version>.jar`,
  `tbos-neoforge-26.2-<version>.jar`, `tbos-fabric-26.2-<version>.jar`.
  Modrinth and CurseForge list each Minecraft version as its own release, so the
  launcher will not offer you a jar built for the other one.
- Gameplay, worldgen, loot and saved data are identical across all four builds —
  they are compiled from the same source. Worlds are not transferable between
  Minecraft versions, but that is a Minecraft limitation rather than a mod one.

### For contributors

- The repository was reorganised: the mod's source now lives once under
  `shared/`, and each Minecraft version has its own top-level folder (`26.1.2/`,
  `26.2/`) holding just that target's build scripts. `gradlew build` builds every
  version; `gradlew -p 26.2 :fabric:runClient` drives a single one. See
  `docs/architecture.md`.

## 0.4.0 - 2026-07-30

### Fabric support

- **The mod now ships for Fabric as well as NeoForge**, built from one shared
  codebase. Download the JAR matching your loader:
  `tbos-neoforge-26.1.2-<version>.jar` or `tbos-fabric-26.1.2-<version>.jar`.
  On Fabric you also need Fabric API. Gameplay, worldgen and saved data are
  identical on both.

### Archive floor theme textures

- All eight theme palettes (floor, wall, roof, trim) were rebuilt to match
  Archive craft: beveled tiles, ashlar masonry, panel grids, and wood shelving
  instead of dotted placeholder fills. Theme materials stay distinct per floor.

### The Archivist's Journal is readable again

- Every heading, tab label and description in the Journal was being drawn with a
  drop shadow, which on the pale parchment rendered as a second smeared copy of
  the text one pixel down and to the right. The shadows are gone.
- The inactive tab's label was dark brown on a dark olive tab — about 1.1:1
  contrast, effectively invisible. Inactive tabs now use light ink and brighten
  further on hover.
- At small window sizes or high GUI scale the Story rows and the Archive Run
  statistics ran straight through the progress bar at the bottom of the page.
  Both lists now reserve the footer and compress instead, and a long step title
  is trimmed rather than colliding with its counter.

### Breaking change: config format

- Settings moved from `config/tbos-common.toml` to `config/tbos-common.json`,
  and the client settings to `config/tbos-client.json`, so that both loaders read
  the same file. **The old `.toml` is not migrated.** If you had customised
  values, re-enter them in the new file; every default is unchanged.

## 0.3.0 - 2026-07-28

### Theme bosses and Ominous runs

- Every floor now chooses its own final boss. Seven theme creatures have been
  promoted to boss-only encounters with visible boss bars, escalated second
  phases, stronger telegraphs and theme-specific follow-up attacks. Cantor's
  Labyrinth retains the original Hour Cantor unchanged.
- Entering through the threshold with Bad Omen consumes the effect after the run
  is safely queued and creates a persistent **OMINOUS ×10** run. Ordinary combat
  uses ten capped batches; final bosses bring nine themed reinforcements without
  spawning duplicate bosses.
- The Journal and floor introduction identify Ominous runs, and procedural boss
  messages name the boss chosen for the current floor.

### Floors are built properly again

- **Abandoning a run no longer leaves a wrecked floor behind.** If a run stopped
  preparing part-way through — abandoned, failed, or removed — the build was
  dropped in silence with however much had been written left in the world.
  Corridors are the *last* thing a floor places, so what survived was a set of
  sealed rooms with nothing joining them, and the slot could be handed out again
  with the wreck still in it. The partial floor is now taken back out.
- **Stairwells no longer trail loose blocks through the air.** The tunnel between
  two levels laid its ceiling one block at a time along a diagonal, so the blocks
  only ever met at a corner and read as a line of debris. It also had no floor
  under it and put ceiling inside the rooms at either end.
- **Corridors are no longer open to the void down both sides.** They cleared a
  four-wide channel and floored two of it.
- Cobwebs stop hanging unsupported in mid-air, and breakable floor hazards no
  longer leave their catch block behind on every regeneration.

### Creatures stand properly

- Five of the sixteen floor-theme creatures were stuck holding the middle of an
  attack while idle — the Blank Chronist with both arms out sideways, the Hour
  Hand Wraith with its arm jutting out, the Gnomon Knight's shield permanently
  raised, and the Index Wight and Labyrinth Usher mid-swing.

### Boss doors read as boss doors

- A locked door into a boss room is now an **Archive Boss Gate** rather than the same
  Archive Seal used everywhere else, so it can be told apart before it is opened.

### Art

- The eight floor themes' walls, floors, roofs and trims were rebuilt to match
  the mod's hand-authored blocks instead of looking generated beside them:
  mottled faces, clean tiling edges, centred devices, coursed masonry and banded
  trims. Full-tile black outlines no longer form a grid between blocks.
- Cantor's Labyrinth and the Unwritten Hour get a fret cut into their floors.

### Under the hood

- The 1,000-seed simulation never touched the block pipeline — it only ever
  exercised graph generation, which is why floors this broken shipped with it
  reporting zero failures. A new multi-seed gate now runs real blueprints and
  checks that a floor is one connected solid, that nothing escapes its cell, and
  that every open corridor is walkable end to end.

### The floor themes look like themselves now

- **Every theme-exclusive creature has its own silhouette.** The sixteen of them
  shipped sharing one box-and-two-legs model, so a Metronome Hound and a Gallery
  Moth were the same shape in different colours. They are now sixteen distinct
  builds — a quadruped with a pendulum tail, a moth with four wings, an empty
  picture frame, a crystal that opens when it is vulnerable — each with its own
  animation, telegraph particles and voice.
- **Their textures land on them.** The old sheets were painted at coordinates
  that had nothing to do with the models, so most of each creature rendered
  blank. Every creature is now painted against its own geometry, in real
  materials — riveted plate, faceted stone, folded cloth, lit glass.
- **Their glowing cores actually glow.** Sixteen emissive textures existed and
  were never rendered.
- **Theme blocks are finished art.** All 32 palette blocks were rebuilt on the
  same craft standard as the rest of the Archive: cut tread tiles and flagstone,
  staggered ashlar, bookcase panelling, coffered ceilings and moulding profiles,
  instead of flat fills with dotted accents. Floors and roofs now have a proper
  slab edge and trims run as a course, so a floor no longer wears the same
  picture on all six faces.
- **Hazards are the shape they claim to be.** Ink pools and light dust rendered
  as solid opaque cubes you could walk through; false shelves and shatter panes
  rendered a full block around a smaller one. Each now matches its own collision.
- **Traps tell you they are armed.** Collapsing tiles fracture, brittle ash
  crumbles, resonant plates ring and parallax panels phase out visibly, instead
  of every state looking identical.
- The Prism Stalker's vulnerability window is now visible and audible rather than
  being an invisible damage check.

## 0.2.0-alpha.4 - 2026-07-27

### The Journal is one screen now

- Right-clicking the Archivist's Journal opens the quest screen directly. The
  nine-page vanilla book it used to open is gone, and the quest screen is no
  longer hidden behind shift+right-click — there is one interface, reached the
  obvious way.
- Rebuilt that screen on real artwork instead of flat coloured rectangles: a
  bronze frame over parchment, a recessed content well, tabs that read as joined
  to the panel when active and sunk when not, and proper progress bars.
- Each story step now shows a struck bronze seal for done, a lit seal for the step
  you are on, and a sealed keyhole for the ones still ahead, replacing the tick
  and diamond characters.
- Every step also shows the item it is about — the cracked Lens, the repaired
  Lens, the Survey Map, the Curator Core — so the list reads at a glance.
- Hovering a step previews it in the detail pane, and the pane returns to your
  current objective when you move away.
- The Run tab's statistics are laid out as ruled plates rather than two loose
  columns of text.

### Creature textures rebuilt

- All three creatures added last version were carrying first-pass art: flat
  fields of random speckle with the same bevel on every face. They have been
  repainted at double resolution against the Memory Leech's standard.
- The Meridian Sentinel now reads as riveted bronze plate — panels bevelled
  individually, rivets set in their corners, a specular sweep across the metal,
  and verdigris creeping out of the seams. It previously read as wooden crates.
- The Hour Cantor's robe now hangs in soft vertical folds with a stained hem, and
  its twelve hour marks are struck ticks rather than full-height bars.
- The Parallax Wraith's plates gained faceted fracture planes with a cyan seam
  running through them, and its eye slit now has a glow under the highlight.
- The emissive layers were nearly invisible before; cores now have a hot centre
  with real falloff, and the Cantor's crown reads as a lit rim rather than a
  solid block of light.

### Fixes

- Fixed the lighting on every creature. The texture generator had the cube's six
  faces mislabelled against Minecraft's own unwrap order, so every highlight was
  being painted onto an underside and every shadow onto a top face. Light now
  falls from above and to the left, as the rest of the mod's art already did.
- The texture generator now refuses to run if two boxes would share sheet space
  or fall outside it, instead of silently producing corrupt art.

## 0.2.0-alpha.3 - 2026-07-26

### The last three zombies are gone

- The Parallax Wraith, Meridian Sentinel, and Hour Cantor were re-skinned
  zombies: vanilla zombie bodies, zombie proportions, zombie walk cycles, and
  zombie sounds, including on the final boss. All three are now original
  creatures with their own geometry, animation, art, and sounds. They keep their
  names, stats, and places in every encounter pool.
- The **Parallax Wraith** has no legs. Four shard plates orbit a hollow indigo
  core and deliberately lag behind the body's own turn, so every change of
  heading smears its silhouette. Two long forelimbs scythe across the body when
  it strikes.
- The **Meridian Sentinel** is a headless bronze golem. Where a head would be,
  two counter-rotating armillary rings turn around a glowing gnomon, and it
  carries a counterweighted maul in each hand. It stomps, and the body dips on
  every footfall.
- The **Hour Cantor** hovers. It is a robed column of parchment and bronze with
  four arms, clock-hand blades, hour rings on two axes, and a caged metronome in
  its chest. The pendulum is a real tell: its swing tightens as the next refrain
  approaches, and tightens again once the Cantor is wounded.

### Enemies now telegraph their own attacks

- All three signature moves used to be run by the dungeon manager on a fixed
  timer, with no animation — a shockwave simply went off next to a monster that
  was standing still. Each creature now owns and animates its own move, so the
  windup is always visible before the damage.
- **Parallax Displacement**: the wraith's plates fly apart, it reassembles behind
  its quarry, and the plates snap shut. It deals no damage; it buys a flank.
- **Meridian Slam**: the sentinel raises both mauls to full height, holds them,
  then drives them into the floor for six blocks of knockback and damage.
- **Refrain**: the Cantor beats out four conducting strokes, its rings opening
  through the intone, then releases damage and slowness across the hall. Below
  half health the intone shortens and the rings tilt steeper.
- Balance is unchanged. Every damage, knockback, radius, slow duration, and
  cooldown value carried over exactly. The moves now require a real target in
  real range, so they no longer fire into an empty room.
- The slam and the refrain never hit other monsters, so a wave of Archive enemies
  can no longer shatter its own formation.
- Husks, vindicators, and ravagers keep the manager-driven shockwave; skeletons,
  strays, and evokers keep Echo Bolts. Lesser wardens still project ward auras.

### Art and sound

- Six new 64×64 entity textures — a base sheet and a glowing overlay for each
  creature — on the same fixed Archive palette as the block family, with hard
  pixel edges and light from the top-left. These are final, owned project art;
  `tools/textures/archive_entities.py` is their authoring source.
- Each creature now glows in the dark: the wraith's core and mask slit, the
  sentinel's gnomon and gear teeth, the Cantor's metronome, crown, and hour marks.
- Twelve new sounds. All three had been using zombie grunts; each now has its own
  ambient and hurt voice plus two cues for its signature move.

### Fixes

- The three no longer inherit zombie behaviour that never belonged in the
  Archive: they turned into Drowned underwater, hunted villagers, iron golems,
  and turtles, searched for turtle eggs to trample, walked village paths, and
  carried a zombie reinforcement-summoning attribute.
- Added three GameTests covering the displacement, the slam's radius, and the
  refrain's damage, slow, and escalation threshold.
- Fixed the long-standing `memory_leech_pounce` test flake. It built its floor
  without force-loading the chunks, so the leech never registered as standing on
  the ground and its pounce, which is gated on that, never fired. It failed 6 of 9
  runs before the fix and 0 of 5 after.

## 0.2.0-alpha.2 - 2026-07-26

### Onboarding

- Added the **Archivist's Journal**, a nine-page in-game guidebook covering
  shrine discovery, the Lens repair, the Survey Map, the five authored rooms,
  the Last Curator, the Curator Gateway, and the rules of Echoes of the Past.
  Right-click to read it; it uses the standard book interface.
- Every player now receives the Journal, a short welcome, and a shrine hint the
  first time they join a world's Overworld. The greeting is recorded per player
  in world data, so it survives death, dimension changes, and server restarts,
  and never fires twice.

### Fracture Shrines

- Shrines are now built as the world generates around them instead of all three
  at once during the first login. Their three seeded locations are unchanged and
  still fixed per world seed; each one is constructed only when its own chunk
  loads, and the build is deferred to the following server tick so chunk loading
  is never re-entered.
- The shrine plan is persisted, so a world keeps the same three sites even if
  those chunks are never visited. Temporal site data moved to schema 4; older
  saves migrate in place and re-derive their plan from the world seed, keeping
  any shrines they had already built.
- The Archive Survey Map no longer forces three distant shrine regions into
  existence. It now anchors the Meridian Archive on the seeded plan instead.
- Added `/tbos shrine locate`, `/tbos shrine list`, `/tbos shrine place [variant]`
  to force-build a shrine at your position, and `/tbos shrine place_all`. All
  four require game-master permission. `/tbos debug place_shrines` still works.
- Added `/tbos debug give_journal`.

### Utility block overhaul

- Rebuilt the Curator Gateway, Meridian Relay, Archive Core, Memory Lantern, and
  Astronomical Alignment Dial. All five were texture-swapped vanilla cubes reusing
  other blocks' textures; each now has bespoke multi-part geometry and its own
  textures.
- The Curator Gateway is now a real arch — a base and cap lintel with four bronze
  jambs and the veil suspended in the opening — rather than a hollow cube.
- Added animated textures for the gateway's veil, the relay's charged coils, the
  Archive Core's iris, the lantern's glass, and the dial's drifting glyphs.
- Authored the Archive block and item art to a final, shippable standard on one
  shared palette: 16×16, hard pixel edges, consistent top-left lighting, and
  animated frames quantised onto discrete ramps so they stay legible at block
  scale. These textures are owned original project art, no longer placeholders,
  and `tools/textures/archive_blocks.py` is their authoring source.
- Fixed z-fighting across the reworked blocks. Every model's elements were
  overlapping in volume; they now meet only at edges.
- Fixed the Archive Core, Meridian Relay, and Alignment Dial rendering as x-ray
  holes through the floor. Their models are no longer full cubes, so all three
  now declare `noOcclusion()` and neighbouring blocks stop culling against them.
- Gave the Meridian Relay and Alignment Dial full-width footings so neither reads
  as floating above its block.
- Added ambient particles: the gateway pulls portal motes inward, a powered relay
  arcs sparks around its gimbal, the Archive Core draws enchantment glyphs in, the
  lantern releases slow cyan motes, and the dial traces sparks along its ring.
- Added block-entity renderers for the Archive Core, whose inner core now spins
  and precesses inside its slotted housing, and the Alignment Dial, which gained
  two counter-rotating armillary rings and a hovering glyph. Both animations are
  cosmetic and read no puzzle state. Both stop when `reducedMotion` is enabled.
- A dormant Memory Lantern now holds one drifting mote instead of appearing inert.

## 0.2.0-alpha.1 - 2026-07-25

- Replaced the Archive victory return with endless floor progression. Runs begin
  at floor 0 and advance through floor 1, floor 2, and onward without a normal
  victory teleport to the Overworld.
- Every cleared floor receives a new deterministic seed, wholly new dungeon
  graph, and a freshly allocated isolated instance in the Fractured Archive.
- Preserved party identity, original return points, inventory, and remaining
  shared revives between floors while resetting floor-local rooms, checkpoints,
  encounters, container claims, and rewards.
- Persisted the unbounded floor counter and all retired-floor cleanup descriptors
  in Archive SavedData so generation and cleanup recover safely after restart.
- Teleport players directly to the new floor only after staged construction is
  complete, then delete every retired layout through the tick-budgeted cleanup
  queue and release its allocation slot.
- Fixed a server-tick divide-by-zero crash when generation completed and created
  the first retired-floor cleanup task in the same tick. The handoff now verifies
  a solid entrance floor and two blocks of spawn headroom before teleporting, and
  cleanup starts only after no online player remains in the retired instance.
- Updated Archive entry/status messages and replaced the former victory-return
  GameTest with floor-progression, fresh-layout, state-preservation, and codec
  coverage.

## 0.1.0-alpha.4 - 2026-07-24

- Added a dedicated **The Birth of Steve** creative tab that automatically
  includes every registered item and all authored Memory Plate variants.
- Added 38 graveyard props with block items, loot sidecars, directional
  placement, and crisp held-item models.
- Removed the half-stair floor replacements that exposed void-colored gaps;
  weathered room-floor variation now always uses full blocks.
- Extended vertical stair runs by one lower step and lowered their four-block
  side walls to seal the remaining staircase gaps.
- Made interior room dressing and props breakable during active Archive runs
  while keeping generated walls and floors protected.
- Removed roughly 440 milliseconds of leading silence from the crate-break cue
  so its impact starts when the crate disappears.
- Reworked the eight standalone item sprites into crisp hard-alpha textures and
  explicitly disabled texture blur.
- Removed generated presentation artwork and its packaged mod-logo metadata;
  project media is now limited to manually captured gameplay or separately
  commissioned original artwork.

## 0.1.0-alpha.3 - 2026-07-23

- Rebuilt Archive room dressing around an abandoned-civilization theme with
  deterministic weathered floor, wall, and ceiling patches; broken pillars;
  rubble; iron-barred relic alcoves; candle shrines; dense cobweb growth;
  ancient masonry; chains; lanterns; shelves; pots; and category-specific props.
- Increased each non-reward room to several breakable crate and barrel clusters
  while preserving clearance around entrances, stairs, encounters, puzzles,
  loot markers, bosses, and traversal routes.
- Replaced approximately 10% of every generated room floor with randomly
  oriented Archive or tuff-brick stairs to create walkable broken-floor relief,
  excluding protected gameplay tiles and doorway approaches.
- Fixed the supplied mixed crate/barrel model's unresolved barrel texture and
  added missing particle texture mappings so the new props no longer render
  magenta or emit missing-model warnings.

## 0.1.0-alpha.2 - 2026-07-23

- Added nine breakable Archive crate/barrel props from the supplied crate asset
  pack. They now appear deterministically across dungeon rooms as protected-run
  exceptions, use the supplied break SFX, and have optional loot rolls using the
  room's existing weighted dungeon loot tables.

## 0.1.0-alpha.1

- Integrated the Fractured Archive into normal progression: Fracture Shrines now
  use persistent world-seeded positions instead of the first player's location,
  their centers remain dormant, and defeating the Last Curator transforms the
  Grand Orrery's Archive Core into the real Curator Gateway. Entering now
  requires a repaired Yesterglass Lens in hand and the recovered Curator Core.
- Made every generated Archive loot cache break-to-claim. Right-click now only
  reads the seal; shared caches disappear on the first valid break, individual
  caches persist until every member claims them, and loot visibly drops at the
  cache without bypassing protected-instance rules.
- Added distinct event audio for wave starts, room clears, released doors,
  ordinary/locked/trapped/cursed/hidden caches, and the final Cantor Cache.
- Added paste-ready CurseForge page copy, media guidelines, and a ModJam
  submission checklist.
- Renamed the mod to **The Birth of Steve**, moved all Java sources under
  `com.nightbeam.tbos`, and migrated the runtime namespace, assets, data,
  configuration, command root, reports, and artifact ID to `tbos`.
- Prevented encounter seals from closing through a player by deferring the
  physical and persisted lock until every party hitbox clears the doorway.
- Rebuilt vertical connectors with Minecraft stair collision, full lower/upper
  landings, enclosed roofs, and three blocks of verified headroom.
- Added deterministic enemy mutations: telegraphed echo bolts, shockwaves,
  parallax blinks, protective ward auras, and bounded one-generation splitters.
- Added Isaac-inspired combat pickups using useful vanilla items: Echo/Soul
  healing potions, Memory Coins, Archive Keys, Ash Bombs, and Soul Charges.
- Replaced procedural Hall/Choir action-bar instructions with a stacked,
  reduced-motion-aware objective HUD featuring glyph progress, failure pulses,
  combat stages, and completion sweeps.
- Replaced the fixed linear Archive run with Echoes of the Past: a deterministic
  7–48-node, six-direction, multi-floor graph with branches, loops, secrets,
  guaranteed distant boss and sealed reward rooms, and strict reachability/
  overlap validation.
- Added twenty reusable, safely transformed room schematics covering all sixteen
  gameplay categories, functional horizontal and vertical doors, marker-driven
  encounters/loot/traps/puzzles, and tick-budgeted placement and cleanup.
- Added configurable weighted enemy pools and Minecraft loot-table rolls, nine
  functional difficulty modifiers, per-active-player scaling, shared/individual
  loot rules, per-member branch checkpoints, restart-safe state, and exactly-once
  final artifacts.
- Added the complete `/tbos dungeon` administration/debug suite, generated
  server configuration, data-pack defaults, graph export, visible boundaries and
  markers, an expanded GameTest contract, and a build-gating 1,000-seed
  simulation with zero overlaps and zero unreachable rooms.
- Initialized the NeoForge 26.1.2 / Java 25 project.
- Implemented the Milestone 1 16×16 temporal reconstruction spike foundation.
- Added codec-backed temporal site persistence, chunk indexing, interruption
  reconciliation, bounded phase geometry, compact versioned payloads, late-join
  snapshots, Lens validation, protected geometry, and guarded showcase commands.
- Added a deterministic radial particle-segment fallback with client quality and
  reduced-motion settings.
- Added twenty-two passing required GameTests and Java 25 CI.
- Added a versioned, rotation-aware authored-site definition model with persisted
  definition identity, orientation, and progress flags.
- Built the first Parallax Atrium shell with cracked masonry, meridian floor detail,
  a reconstructing fourteen-block staircase, and four remembered-state lamps.
- Added the cracked Lens onboarding item and repair recipe, plus the first four
  story advancements and a guarded debug command for acquiring the cracked Lens.
- Expanded coverage with site-definition validation, rotated marker transforms,
  and site-codec round trips.
- Added the connected Hall of Alignment: three discrete astronomical dials, three
  directional engraved targets, solid Yesterglass beam feedback, an in-world
  reset mechanism, persistent completion, and a Ruin-only reward crossing.
- Expanded site snapshots to schema `2` with authored definition, rotation,
  transition-center, and progress metadata for multiplayer late joins.
- Added the Hall story advancement plus Engraved Meridian Tile, Yesterglass, and
  Astronomical Alignment Dial blocks.
- Added the connected Choir of Hours with four patterned resonant bells, bounded
  server-timed demonstration playback, light/pitch/imprint/text redundancy,
  persisted sequence progress, safe reset and stronger two-failure hint, a
  Ruin-only reward crossing, and its story advancement.
- Added the connected Broken Meridian: alternating remembered/Ruin crossings, a
  three-position server-authoritative Meridian Relay, readable powered channels,
  authored causality, occupied-destination safety, anchor reset, fall recovery,
  cracked future remains, and its story advancement.

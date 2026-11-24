# Remnants: Roguelite Dungeons

> Every ruin has a before. Remember it, or forget it and go deeper.

Remnants: Roguelite Dungeons (formerly *The Birth of Steve*) is a roguelite
dungeon RPG for Minecraft Java Edition 1.20.1, 1.21.1, 26.2 and 26.3, on Fabric and
on NeoForge (Forge on 1.20.1), built from a single shared codebase. The mod id stays
`tbos`, so existing worlds, commands and jar names carry over.

## Which jar do I download?

Jar names are `tbos-{loader}-{minecraft}-{modVersion}.jar`. Match **both** the
Minecraft version and the loader.

| Minecraft | Java | Fabric jar (needs Fabric API) | NeoForge / Forge jar |
| --- | --- | --- | --- |
| 1.20.1 | 17+ | `tbos-fabric-1.20.1-….jar` | `tbos-forge-1.20.1-….jar` (Forge 47) |
| 1.21.1 | 21+ | `tbos-fabric-1.21.1-….jar` | `tbos-neoforge-1.21.1-….jar` |
| 26.2 | 25+ | `tbos-fabric-26.2-….jar` | `tbos-neoforge-26.2-….jar` |
| 26.3 | 25+ | `tbos-fabric-26.3-….jar` | `tbos-neoforge-26.3-….jar` |

The mod is needed on both the server and every client.

## What it is

- **The prologue.** The authored *Birth of Steve* campaign: Fracture Shrines in
  every Overworld, the Yesterglass Lens, the Meridian Archive's four puzzle sites
  and the Last Curator. Defeating the Curator opens the Curator Gateway.
- **The Fractured Archive.** A replayable, procedural, multi-floor dungeon
  dimension: eight floor themes, twenty room templates, bespoke telegraphed
  creatures, floor bosses, secrets, per-member loot and the Living Memories combat
  build.
- **1.0 "Remember or Forget".** Memory Keys with Fracture Tiers and Distortions, the
  Remember-or-Forget push-your-luck loop, Recollections of any structure, generated
  Relics, the Archive Codex (Renown, Insights, Bestiary, Hall of Records and a
  Weekly Recollection) and parties. The design and every default are in
  [`docs/remember-or-forget.md`](docs/remember-or-forget.md); why these features is
  in [`docs/market-analysis.md`](docs/market-analysis.md).

Release notes are in [`patchnotes/`](patchnotes) and [`CHANGELOG.md`](CHANGELOG.md).
The listing copy and artwork are in [`marketing/`](marketing).

## Start playing

For installation, the first expedition, cache rules, multiplayer behaviour and the
complete operator command reference, read
[`docs/getting-started.md`](docs/getting-started.md). The Archive's design and
operator guide is [`docs/echoes-of-the-past.md`](docs/echoes-of-the-past.md); the
checked-in 1,000-seed evidence is
[`docs/archive-dungeon-simulation.md`](docs/archive-dungeon-simulation.md).

## Building

Each Minecraft version is a separate MultiLoader Gradle workspace with its own
wrapper. These are the only supported targets (the NightBeam convention): 8 jars per
release, all with the same version.

| Minecraft | Loaders | Java | Folder |
| --- | --- | --- | --- |
| 1.20.1 | Forge, Fabric | 17 bytecode (Gradle on 25) | `1.20.1/{common,forge,fabric}` |
| 1.21.1 | NeoForge, Fabric | 21 (Gradle on 25) | `1.21.1/{common,neoforge,fabric}` |
| 26.2 | NeoForge, Fabric | 25 | `26.2/{common,neoforge,fabric}` |
| 26.3 | NeoForge, Fabric | 25 | `26.3/{common,neoforge,fabric}` |

```bash
./gradlew buildAll                                # every workspace, then the 8 loader jars into releases/
./gradlew build262                                # one workspace (keys: 1201, 1211, 262, 263)
./gradlew gameTest                                # every workspace's GameTest suite (gameTest262 for one)
cd 26.2 && ./gradlew :neoforge:runClient          # a single target's own tasks, with its own wrapper
cd 26.2 && ./gradlew :fabric:runClient
cd 26.2 && ./gradlew :neoforge:runGameTestServer
cd 26.2 && ./gradlew :common:runDungeonSimulation
cd 1.21.1 && ./gradlew :fabric:runGameTestServer
```

On Windows, use `gradlew.bat` instead. The root build runs every workspace's Gradle
on Java 25 (`JAVA_HOME_25_X64` or `-Pjava25Home=<jdk>`, else the current
`JAVA_HOME`); the toolchains compile 1.20.1 for Java 17 and 1.21.1 for Java 21, so
keep JDK 17, 21 and 25 installed. Jars land in
`<workspace>/<loader>/build/libs/tbos-<loader>-<minecraft>-<version>.jar`.

The one mod version, with the rest of the mod's identity, is `version=` in
`shared/mod.properties`, which every workspace reads (`./gradlew checkVersions`; set
it with `./gradlew syncVersion -PmodVersion=x.y.z`). `python3
scripts/check_targets.py workspaces` checks the targets, the shared version and the
metadata ranges. Release notes for a version are its section of `CHANGELOG.md`.

The mod's source lives once in `shared/`, in the MultiLoader-Template layout:
`shared/common` holds nearly all of the mod and compiles against vanilla, while
`shared/neoforge` and `shared/fabric` only load it and supply loader-specific
glue. Each Minecraft version gets a top-level folder (`1.20.1/`, `1.21.1/`, `26.2/`,
`26.3/`) holding only that target's build scripts, its wrapper and an
`overrides/` directory for the files that version has to do differently. The 1.0
systems reach vanilla only through three seams (`compat/RpgCompat`,
`client/rpg/Canvas` and `client/rpg/RpgScreen`), so each target overrides those
files and never forks the features. See [`docs/architecture.md`](docs/architecture.md)
for the full layout.

## Releasing

CI (`.github/workflows/ci.yml`) builds all 8 jars and runs every workspace's
GameTests on each push to `main` that touches the build. Publishing to CurseForge
(CurseForge only; the existing Modrinth project stays up as it is but gets no new
versions) is `.github/workflows/publish.yml`, run by hand (`version`, `dry_run`) or
by a `v*.*.*` tag; it never runs on a plain push. It refuses a second release of the
mod on the same day (Africa/Tunis), takes the jars from `releases/`, the GitHub
Release or a build from source, and fails unless exactly the 8 jars are found. It
needs the secrets `CURSEFORGE_TOKEN` (upload) and `CURSEFORGE_API_KEY` (Core API,
for the same-day guard) and the variable `CURSEFORGE_ID` (it falls back to this
project's ID when the variable is unset). `tools/publish-local.mjs` is the upload script it runs.

### Tools

- `tools/rpg/`: the generators behind the 1.0 resources. `build_data.py` writes the
  language entries, advancements, recipe, tags and `sounds.json`; `icons.py` paints
  the GUI icon sheet; `memory_key.py` and `logo.py` draw the item sprite and the mod
  logo; `sounds.py` synthesises the 27 sound effects. Each documents how to run it.
- `tools/qa/`: dev server and QA client control for in-game checks and the listing
  captures (RCON, xdotool and Xvfb).

## License

All Rights Reserved. See `LICENSE`. Minecraft, NeoForge, Fabric, Gradle, and
third-party components retain their respective ownership and licenses. The Cinzel
and EB Garamond fonts in `marketing/source/fonts/` are licensed under the SIL Open
Font License 1.1.

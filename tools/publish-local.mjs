/**
 * Publish loader jars to CurseForge from this machine: one file upload per jar.
 * NightBeam publishes to CurseForge only (24 Nov 2026); the existing Modrinth project stays up as it is but gets no
 * new versions.
 *
 * Usage:
 *   gradlew.bat buildAll        (copies the 8 loader jars into releases/)
 *   # load CURSEFORGE_TOKEN from Desktop\local.env or env
 *   node tools/publish-local.mjs . 1.0.2
 *
 * CI sets JAR_LIST (newline-separated paths) instead of reading releases/.
 * Fabric jars declare Fabric API as a required dependency on CurseForge.
 *
 * --dry-run prints what each jar would be uploaded as (loader, Minecraft version, dependencies) without tokens or
 * any network call; CI and the Publish workflow use it to prove the jar names parse.
 */
import fs from 'fs';
import path from 'path';

const repo = path.resolve(process.argv[2] || '.');
const version = process.argv[3];
const dryRun = process.argv.includes('--dry-run');
if (!version) {
  console.error('Usage: node tools/publish-local.mjs <repo> <version> [--dry-run]');
  process.exit(1);
}

const curseforgeId = process.env.CURSEFORGE_ID || '1621994';

const changelog = fs
  .readFileSync(path.join(repo, 'CHANGELOG.md'), 'utf8')
  .split(/^## /m)
  .find((section) => section.startsWith(version))
  ?.replace(new RegExp(`^${version.replace(/\./g, '\\.')}[^\\n]*\\n+`), '')
  ?.trim() || `Release ${version}`;

function loaderOf(jar) {
  const n = path.basename(jar).toLowerCase();
  if (n.includes('neoforge')) return 'neoforge';
  if (n.includes('quilt')) return 'quilt';
  if (n.includes('fabric')) return 'fabric';
  if (n.includes('forge')) return 'forge';
  return 'fabric';
}

function mcOf(jar) {
  const match = path.basename(jar).match(/tbos-\w+-([\d.]+)-/);
  if (!match) throw new Error('Could not parse Minecraft version from ' + jar);
  return match[1];
}

// Fabric jars need Fabric API: CurseForge slug fabric-api.
function curseForgeRelations(loader) {
  return loader === 'fabric' ? { projects: [{ slug: 'fabric-api', type: 'requiredDependency' }] } : undefined;
}

async function fetchCurseForgeVersions() {
  const res = await fetch('https://minecraft.curseforge.com/api/game/versions', {
    headers: { 'X-Api-Token': process.env.CURSEFORGE_TOKEN },
  });
  const text = await res.text();
  if (!res.ok) throw new Error('CurseForge versions ' + res.status + ' ' + text.slice(0, 300));
  return JSON.parse(text);
}

function curseForgeIdOf(flat, want) {
  const hit = flat.find((v) => v.name.toLowerCase() === want.toLowerCase());
  if (!hit) throw new Error('No CurseForge version id for ' + want);
  return hit.id;
}

function curseForgeLoaderName(loader) {
  const names = { fabric: 'Fabric', forge: 'Forge', neoforge: 'NeoForge', quilt: 'Quilt' };
  const hit = names[loader];
  if (!hit) throw new Error('Unsupported loader ' + loader);
  return hit;
}

function curseForgeGameVersions(flat, mcVersion, loader) {
  return [
    curseForgeIdOf(flat, mcVersion),
    curseForgeIdOf(flat, curseForgeLoaderName(loader)),
    curseForgeIdOf(flat, 'Client'),
    curseForgeIdOf(flat, 'Server'),
  ];
}

async function publishCurseForge(jar, cfVersions, mcVersion, loader) {
  const meta = {
    changelog,
    changelogType: 'markdown',
    displayName: path.basename(jar),
    gameVersions: curseForgeGameVersions(cfVersions, mcVersion, loader),
    releaseType: 'release',
  };
  const relations = curseForgeRelations(loader);
  if (relations) meta.relations = relations;
  const form = new FormData();
  form.append('metadata', JSON.stringify(meta));
  form.append('file', new Blob([fs.readFileSync(jar)]), path.basename(jar));
  const res = await fetch(
    `https://minecraft.curseforge.com/api/projects/${curseforgeId}/upload-file`,
    { method: 'POST', headers: { 'X-Api-Token': process.env.CURSEFORGE_TOKEN }, body: form },
  );
  const text = await res.text();
  if (!res.ok) throw new Error('CurseForge ' + res.status + ' ' + text.slice(0, 500));
  console.log('CurseForge OK', path.basename(jar), text.slice(0, 120));
}

async function publishJar(jar, cfVersions) {
  const mcVersion = mcOf(jar);
  const loader = loaderOf(jar);
  console.log(`\n== ${path.basename(jar)} ==`);
  await publishCurseForge(jar, cfVersions, mcVersion, loader);
}

function discoverJars() {
  if (process.env.JAR_LIST) {
    return process.env.JAR_LIST.split(/\n/).map((s) => s.trim()).filter(Boolean);
  }
  const jarDir = path.join(repo, 'releases');
  return fs
    .readdirSync(jarDir)
    .filter((name) => name.endsWith('.jar') && name.includes(`-${version}.jar`))
    .map((name) => path.join(jarDir, name))
    .sort();
}

const jars = discoverJars();
if (!jars.length) throw new Error(`No ${version} jars to publish`);

if (dryRun) {
  for (const jar of jars) {
    const mcVersion = mcOf(jar);
    const loader = loaderOf(jar);
    const deps = curseForgeRelations(loader)?.projects.map((d) => d.slug).join(',') || 'none';
    console.log(`${path.basename(jar)} -> loader=${loader} minecraft=${mcVersion} deps=${deps}`);
  }
  console.log(`\nDry run: ${jars.length} jar(s) for CurseForge ${curseforgeId}; nothing uploaded.`);
  process.exit(0);
}

if (!process.env.CURSEFORGE_TOKEN) {
  throw new Error('Set CURSEFORGE_TOKEN before publishing');
}

const cfVersions = await fetchCurseForgeVersions();
for (const jar of jars) {
  await publishJar(jar, cfVersions);
}

console.log('\nAll uploads complete.');

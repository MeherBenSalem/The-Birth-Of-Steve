#!/usr/bin/env python3
"""Launch test for a built Fabric jar, the way players run it (production names, not the dev environment).

Two checks, both needed because GameTests run in the dev environment, where Minecraft keeps its Mojang names and a
missing refmap can't show:

1. Refmap check (static, every Fabric jar): on obfuscated Minecraft (1.20.1, 1.21.1) every mixin config that
   fabric.mod.json lists must name a refmap that is in the jar, and every listed mixin class that uses an injector,
   accessor or invoker must have an entry in that refmap. Without it Fabric can't find the targets in production
   and the game crashes at launch with "No refMap loaded". Client mixins are covered here only, since a server
   never applies them. 26.x ships unobfuscated, so it needs no refmap and only the launch runs.
2. Server launch: a real Fabric server (Fabric's own server launcher, the loader version from the workspace's
   gradle.properties, Fabric API, and this jar) must reach "Done" with no mixin error, then it is stopped.

Usage:
  python3 scripts/fabric_launch_smoke.py --jar releases/x-fabric-1.21.1-1.0.0.jar --minecraft 1.21.1 \
      --loader 0.16.9 --fabric-api 0.109.0+1.21.1 [--java /path/to/java] [--no-launch]
"""
import argparse
import json
import os
import queue
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import urllib.request
import zipfile

INJECTOR_MARKERS = (
    b"org/spongepowered/asm/mixin/injection/",
    b"org/spongepowered/asm/mixin/gen/Accessor",
    b"org/spongepowered/asm/mixin/gen/Invoker",
    b"com/llamalad7/mixinextras/injector/",
)

FAILURE_PATTERNS = [
    re.compile(p)
    for p in (
        r"No refMap loaded",
        r"InvalidInjectionException",
        r"InvalidMixinException",
        r"MixinApplyError",
        r"Mixin apply (failed|for mod)",
        r"MixinTransformerError",
        r"Critical injection failure",
        r"Could not execute entrypoint",
        r"Incompatible mods? found",
        r"This crash report has been saved",
        r"---- Minecraft Crash Report ----",
        r"Encountered an unexpected exception",
        r"Failed to start the minecraft server",
    )
]


def fail(msg):
    print(f"::error::{msg}")
    sys.exit(1)


def obfuscated(minecraft):
    return minecraft.startswith("1.")


def mixin_configs(fmj):
    for entry in fmj.get("mixins", []):
        yield entry if isinstance(entry, str) else entry.get("config")


def check_refmaps(jar_path, minecraft):
    with zipfile.ZipFile(jar_path) as jar:
        names = set(jar.namelist())
        fmj = json.loads(jar.read("fabric.mod.json"))
        configs = [c for c in mixin_configs(fmj) if c]
        if not configs:
            print("No mixin configs listed; nothing to check.")
            return
        for config_name in configs:
            if config_name not in names:
                fail(f"{config_name} is listed in fabric.mod.json but is not in the jar")
            config = json.loads(jar.read(config_name))
            listed = [*config.get("mixins", []), *config.get("client", []), *config.get("server", [])]
            if not obfuscated(minecraft):
                print(f"{config_name}: {len(listed)} mixins; Minecraft {minecraft} is unobfuscated, no refmap needed")
                continue
            refmap_name = config.get("refmap")
            if not refmap_name:
                fail(f"{config_name} names no refmap, so Fabric crashes at launch with 'No refMap loaded'")
            if refmap_name not in names:
                fail(f"{config_name} names {refmap_name}, which is not in the jar")
            mappings = json.loads(jar.read(refmap_name)).get("mappings", {})
            package = config["package"].replace(".", "/")
            missing = []
            for mixin in listed:
                internal = f"{package}/{mixin.replace('.', '/')}"
                data = jar.read(f"{internal}.class")
                if any(marker in data for marker in INJECTOR_MARKERS) and internal not in mappings:
                    missing.append(mixin)
            if missing:
                fail(f"{refmap_name} has no entries for {', '.join(missing)} ({config_name})")
            print(f"{config_name}: refmap {refmap_name} covers all {len(listed)} mixins")


def download(url, dest):
    req = urllib.request.Request(url, headers={"User-Agent": "nightbeam-ci-fabric-launch-smoke"})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=120) as resp, open(dest, "wb") as out:
                shutil.copyfileobj(resp, out)
            return
        except Exception as exc:  # network hiccups on CI runners
            if attempt == 3:
                fail(f"download failed: {url}: {exc}")
            time.sleep(5 * (attempt + 1))


def latest_installer():
    req = urllib.request.Request(
        "https://meta.fabricmc.net/v2/versions/installer",
        headers={"User-Agent": "nightbeam-ci-fabric-launch-smoke"},
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        installers = json.load(resp)
    stable = [i for i in installers if i.get("stable")]
    return (stable or installers)[0]["version"]


def launch(jar_path, minecraft, loader, fabric_api, java, timeout):
    work = tempfile.mkdtemp(prefix=f"fabric-smoke-{minecraft}-")
    mods = os.path.join(work, "mods")
    os.makedirs(mods)
    installer = latest_installer()
    server_jar = os.path.join(work, "fabric-server-launch.jar")
    download(f"https://meta.fabricmc.net/v2/versions/loader/{minecraft}/{loader}/{installer}/server/jar", server_jar)
    download(
        f"https://maven.fabricmc.net/net/fabricmc/fabric-api/fabric-api/{fabric_api}/fabric-api-{fabric_api}.jar",
        os.path.join(mods, f"fabric-api-{fabric_api}.jar"),
    )
    shutil.copy(jar_path, mods)
    with open(os.path.join(work, "eula.txt"), "w") as f:
        f.write("eula=true\n")
    with open(os.path.join(work, "server.properties"), "w") as f:
        f.write("online-mode=false\nspawn-protection=0\nview-distance=4\nsimulation-distance=4\n")

    cmd = [java, "-Xmx2G", "-jar", server_jar, "nogui"]
    print(f"Launching Fabric {loader} server for Minecraft {minecraft} with {os.path.basename(jar_path)}")
    proc = subprocess.Popen(
        cmd, cwd=work, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1
    )
    lines = queue.Queue()

    def pump():
        for out_line in proc.stdout:
            lines.put(out_line)
        lines.put(None)

    threading.Thread(target=pump, daemon=True).start()

    deadline = time.time() + timeout
    done = False
    problems = []
    while time.time() < deadline:
        try:
            line = lines.get(timeout=5)
        except queue.Empty:
            if proc.poll() is not None:
                break
            continue
        if line is None:
            break
        sys.stdout.write(line)
        if any(p.search(line) for p in FAILURE_PATTERNS):
            problems.append(line.strip())
        if not done and re.search(r"Done \([0-9.]+s\)!", line):
            done = True
            proc.stdin.write("stop\n")
            proc.stdin.flush()
    try:
        proc.wait(timeout=120)
    except subprocess.TimeoutExpired:
        proc.kill()

    crash_dir = os.path.join(work, "crash-reports")
    if os.path.isdir(crash_dir) and os.listdir(crash_dir):
        for name in os.listdir(crash_dir):
            print(open(os.path.join(crash_dir, name), errors="replace").read())
        problems.append("a crash report was written")
    if problems:
        fail("Fabric server launch failed: " + " | ".join(problems[:5]))
    if not done:
        fail(f"Fabric server for {minecraft} never reached 'Done' within {timeout}s")
    print(f"Fabric server for Minecraft {minecraft} started and stopped cleanly with the mod loaded.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jar", required=True)
    ap.add_argument("--minecraft", required=True)
    ap.add_argument("--loader", required=True, help="Fabric Loader version")
    ap.add_argument("--fabric-api", required=True, help="Fabric API version")
    ap.add_argument("--java", default=shutil.which("java") or "java")
    ap.add_argument("--timeout", type=int, default=600)
    ap.add_argument("--no-launch", action="store_true", help="refmap check only")
    args = ap.parse_args()
    check_refmaps(args.jar, args.minecraft)
    if not args.no_launch:
        launch(args.jar, args.minecraft, args.loader, args.fabric_api, args.java, args.timeout)


if __name__ == "__main__":
    main()

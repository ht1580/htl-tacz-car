"""Arsenal 0.1.16 Opt4 handoff. Read-only, Python >=3.11. No launch, downloads or extraction."""
import argparse
from hashlib import sha256, file_digest
from io import BytesIO
import json
from pathlib import Path
import sys
import tomllib
from zipfile import ZipFile, BadZipFile

SKILL = Path(__file__).resolve().parent.parent
REF = SKILL / "references"
PIN = "d0681964e5d826b3c150887dfe4e76ab29bf3bb8b41659f90ea01aec33ebdb23"
MANIFEST = "84418e7ab4c7c12cb1f3ab2e5f1017ce82614c8f30d4912201aae23dec7c3def"
PACK = "tacz/htl_arms/"
RES = PACK + "assets/htl_arms/"
DATA = PACK + "data/htl_arms/"
GUNS = set("car flatline nemesis volt r99 wingman devotion peacekeeper".split())
NEW = {"wingman": (11,5,1), "devotion": (3,36,1), "peacekeeper": (14,5,9)}

def need(ok, what):
    if not ok:
        raise ValueError(what)

def digest(path):
    with path.open("rb") as f:
        return file_digest(f, "sha256").hexdigest()

def link(path):
    return path.is_symlink() or bool(getattr(path.lstat(), "st_file_attributes", 0) & 0x400)

def files(root):
    for p in root.iterdir():
        need(not link(p), "linked entry: " + p.name)
        if p.is_dir():
            yield from files(p)
        else:
            yield p

def jar_mods(j):
    table = tomllib.loads(j.read("META-INF/neoforge.mods.toml").decode("utf-8-sig"))
    return {m["modId"]: m["version"] for m in table["mods"]}

def ids(keys, folder):
    return {k[len(folder):-5] for k in keys if k.startswith(folder) and k.endswith(".json")}

def check_client(path, build, expected):
    need(path.is_file() and not link(path), "select the inner Client.mrpack")
    with path.open("rb") as fp:
        need(file_digest(fp, "sha256").hexdigest() == PIN, "different client archive")
        fp.seek(0)
        with ZipFile(fp) as z:
            names = z.namelist()
            need(len(names) == len(set(s.casefold() for s in names)), "duplicate entries")
            meta = json.loads(z.read("modrinth.index.json"))
            need(meta["formatVersion"] == 1 and meta["game"] == "minecraft" and not meta["files"]
                 and meta["dependencies"] == {"minecraft":"1.21.1","neoforge":"21.1.268"}, "loader metadata")
            payload = {k.removeprefix("overrides/") for k in names
                       if k.startswith(("overrides/mods/", "overrides/tacz/"))}
            need(payload == set(expected), "runtime set differs")
            def read(key):
                return z.read("overrides/" + key)
            def obj(key):
                return json.loads(read(key))
            need(obj(RES+"gunpack_info.json")["version"] == "0.1.16", "gunpack version")
            need(ids(payload,DATA+"index/guns/") == GUNS, "gun IDs")
            need(len(ids(payload,DATA+"index/ammo/")) == 5, "ammo")
            skins = ids(payload, RES+"htl_skins/")
            need(len(skins) == 76, "skin count")
            counts = dict.fromkeys(NEW,0)
            for sid in skins:
                doc = obj(RES+"htl_skins/"+sid+".json")
                for gun in doc["guns"]:
                    g = gun.removeprefix("htl_arms:")
                    need(g in GUNS, "unknown weapon in " + sid)
                    if g in counts:
                        counts[g] += 1
                levels = [s["kills"] for s in doc.get("stages",[])]
                need(levels == sorted(set(levels)), sid+" stages")
            for weapon in GUNS:
                display = obj(RES+"display/guns/"+weapon+"_display.json")
                need(display.get("model_type") == "mesh", weapon+" model type")
                if weapon in NEW:
                    data = obj(DATA+"data/guns/"+weapon+"_data.json")
                    need((counts[weapon],data["ammo_amount"],data["bullet"]["bullet_amount"]) == NEW[weapon], weapon)
            jars = {v[0]:(k,v[1]) for k,v in build["mods"].items()}
            need(len(jars)==11 and set(jars)=={k for k in expected if k.endswith(".jar")},"JAR set")
            for k,h in expected.items():
                data = read(k)
                need(sha256(data).hexdigest()==h,"runtime hash: "+k)
                if k.endswith(".json"):
                    json.loads(data)
                if k in jars:
                    mid,ver = jars[k]
                    with ZipFile(BytesIO(data)) as jar:
                        need(jar_mods(jar)=={mid:ver},k+" metadata")
                        if mid=="htltacz":
                            need(build["sourcePatchCommit"].encode() in jar.read("META-INF/arsenal-opt4.txt"), "Opt4 receipt")
                            need("com/htl/taczaddon/lib/client/IndexedMesh.class" in jar.namelist(), "index class")
                            for kind in ("recipe","advancement"):
                                need(len(ids(jar.namelist(),"data/htltacz/"+kind+"/")) == 42,kind)
                        if mid=="arsenal_acoustics":
                            hot = {ln for ln in jar.read("arsenal-hot.list").decode("utf-8-sig").splitlines()
                                   if ln and not ln.startswith("#")}
                            need(len(hot)==435 and all(RES+"tacz_sounds/"+i+".ogg" in payload for i in hot),"audio list")
    print("PACKAGE OK: 11 JARs, 1809 gunpack files, 8 guns, 76 skins, 5 ammo IDs. NOT a gameplay test.")

def check_instance(root, build, expected, allow_extra):
    need(root.is_absolute() and root.is_dir() and not link(root),"use an absolute gameDir, not a link")
    for part in ("mods","tacz","tacz/htl_arms"):
        p = root/part
        need(p.is_dir() and not link(p), "missing or linked "+part)
    inventory = {p.relative_to(root).as_posix() for p in files(root/PACK)}
    need(inventory == {k for k in expected if k.startswith(PACK)}, "gunpack files differ")
    for k,h in expected.items():
        p=root/k
        need(p.is_file() and not link(p) and digest(p)==h, "missing/modified: "+k)
    seen=set(build["mods"])
    extras=0
    for p in (root/"mods").iterdir():
        need(not link(p), "linked mod: "+p.name)
        if p.suffix.lower() != ".jar" or "mods/"+p.name in expected:
            continue
        need(allow_extra and p.is_file(), "unexpected JAR: "+p.name)
        with ZipFile(p) as jar:
            mod_ids=set(jar_mods(jar))
            need(mod_ids and seen.isdisjoint(mod_ids), "duplicate ID: "+p.name)
            seen.update(mod_ids)
        extras+=1
    print("INSTANCE FILES OK: 1820 matching, extra JARs:", extras, "(not a runtime or compatibility verdict).")

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--client", type=Path)
    parser.add_argument("--instance",type=Path)
    parser.add_argument("--allow-extra-mods",action="store_true")
    args=parser.parse_args()
    build=json.loads((REF/"build.json").read_text("utf-8-sig"))
    text=(REF/"runtime.sha256").read_text("utf-8-sig")
    need(sha256(text.encode()).hexdigest()==MANIFEST==build["manifest_sha256"] and build["mrpack_sha256"]==PIN, "unrecognized manifest")
    expected={k:h for h,k in (row.split("  ",1) for row in text.splitlines())}
    need(len(expected)==1820, "manifest length")
    path=args.client or SKILL.parents[2]/"client"/build["mrpack"]
    check_client(path,build,expected)
    if args.instance:
        check_instance(args.instance,build,expected,args.allow_extra_mods)
    return 0

if __name__=="__main__":
    try:
        sys.exit(main())
    except (OSError,ValueError,KeyError,RuntimeError,BadZipFile) as problem:
        print("STOP: "+str(problem),file=sys.stderr)
        sys.exit(1)

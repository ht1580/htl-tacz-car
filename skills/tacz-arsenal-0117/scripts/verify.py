"""Arsenal 0.1.17 Opt13 handoff. Read-only, Python >=3.11. No launch, downloads or extraction."""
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
PIN = "547999f0b4e2ac065d7233502e8f61b632dec0c0f2a53be70e7d42371b9f9533"
MANIFEST = "ce6486051045584c43e8026fc3502e117c12d8208f20609af0340969035270db"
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
            need(meta["versionId"] == "0.1.17-opt13-local" and meta["formatVersion"] == 1 and meta["game"] == "minecraft" and not meta["files"]
                 and meta["dependencies"] == {"minecraft":"1.21.1","neoforge":"21.1.268"}, "loader metadata")
            payload = {k.removeprefix("overrides/") for k in names
                       if k.startswith(("overrides/mods/", "overrides/tacz/"))}
            need(payload == set(expected), "runtime set differs")
            need(len(names) == 1829, "unexpected file count")
            guide = z.read("overrides/Arsenal-Info/Three-Guns.md")
            need(len(guide.splitlines()) >= 140 and b"Opt13" in guide and guide == (REF/"three-guns.md").read_bytes(), "guide mismatch")
            inner = "overrides/Arsenal-Info/SHA256SUMS.txt"
            checks = {s:h for h,s in (l.split("  ",1) for l in z.read(inner).decode("utf-8").splitlines())}
            need(len(checks) == 1827 and {"overrides/"+k for k in checks} == set(names)-{inner,"modrinth.index.json"}, "internal manifest")
            for k,v in checks.items():
                if k in expected:
                    need(v == expected[k], "manifest mismatch: "+k)
                else:
                    need(k.startswith("Arsenal-Info/") and sha256(z.read("overrides/"+k)).hexdigest()==v, "notice digest: "+k)
            def read(key):
                return z.read("overrides/" + key)
            def obj(key):
                return json.loads(read(key))
            need(obj(RES+"gunpack_info.json")["version"] == "0.1.17", "gunpack version")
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
                            need(build["sourcePatchCommit"].encode() in jar.read("META-INF/arsenal-opt13.txt"), "Opt13 receipt")
                            names = jar.namelist()
                            need(len(names) == len({n.casefold() for n in names}), "ambiguous entries")
                            need(not any(n.startswith(("testneo/", "META-INF/arsenal-opt4")) for n in names), "unexpected probe or receipt")
                            for cls in ["Opt13Mesh","Opt11Spin","Opt9Animation","Opt6Geometry","Opt5Bake$Reuse","IndexedMesh","FlatlineMaterial"]:
                                need("com/htl/taczaddon/lib/client/"+cls+".class" in names, "missing "+cls)
                            for skin in ["fl_heat_sink","fl_heavy_metal","fl_overheat","fl_top_tier"]:
                                need("materials/"+skin+".mat" in names,"missing material "+skin)
                            cfg = json.loads(jar.read("htltacz.mixins.json"))
                            classes = [c for side in ["mixins","server","client"] for c in cfg.get(side,[])]
                            need(len(classes)==len(set(classes))==74,"mixin count")
                            need(all((cfg["package"]+"."+c).replace(".","/")+".class" in names for c in classes),"mixin class")
                            for kind in ("recipe","advancement"):
                                need(len(ids(jar.namelist(),"data/htltacz/"+kind+"/")) == 41,kind)
                                need(not any("energy_choke" in k for k in jar.namelist() if k.startswith("data/htltacz/"+kind+"/")), "obsolete choke "+kind)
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
            if "META-INF/neoforge.mods.toml" in jar.namelist():
                mod_ids=set(jar_mods(jar))
            else:
                # Wrapper-only dependency JARs: no top-level mods.toml. Check
                # embedded descriptors without extracting files to disk.
                mod_ids=set()
                for inner in jar.infolist():
                    if not inner.filename.startswith("META-INF/jarjar/") or not inner.filename.endswith(".jar"):
                        continue
                    need(inner.file_size < 33554432, "oversized nested JAR")
                    with ZipFile(BytesIO(jar.read(inner))) as sub:
                        if "META-INF/neoforge.mods.toml" not in sub.namelist():
                            continue
                        declared=set(jar_mods(sub))
                        need(mod_ids.isdisjoint(declared), "ambiguous nested mods: "+p.name)
                        mod_ids.update(declared)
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
    need(len(text.splitlines())==1820, "trailing manifest rows")
    expected={k:h for h,k in (row.split("  ",1) for row in text.splitlines())}
    need(len(expected)==1820, "manifest length")
    path=args.client or SKILL.parents[1]/build["mrpack"]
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

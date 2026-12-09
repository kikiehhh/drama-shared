#!/usr/bin/env python3
"""drama-shared harvest (runs in drama-shared's own Actions, GITHUB_TOKEN only):
pull NEW characters and voice lines from the public repos bayu-projek / nicolas-projek into drama-shared.
- roster: characters whose id is not in cast/roster.json yet are appended (shared copy wins for existing ids)
- cast_looks: same, by key
- memory: each series' per-character memory (bible.json characters/relations/timeline) -> cast/memory/<series>.json
- voice bank: drama_assets/v3/audio/<ep>/line_*.wav -> voice_bank/audio/<series>/<ep>/ (copy, never overwrite/delete)
  plus manifest entries (paths prefixed with <series>/) -> voice_bank/manifest.json
"""
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def jl(p, d=None):
    try:
        return json.loads(Path(p).read_text())
    except Exception:  # noqa
        return d


def main(srcs):
    roster_p = ROOT / "cast" / "roster.json"
    roster = jl(roster_p, {"cast": []})
    ids = {c["id"] for c in roster["cast"]}
    looks_p = ROOT / "cast" / "cast_looks.json"
    looks = jl(looks_p, {})
    man_p = ROOT / "voice_bank" / "manifest.json"
    man = jl(man_p, {"version": 1, "entries": {}})
    added, lines = [], 0
    for series, path in srcs:
        src = Path(path)
        r = jl(src / "drama_auto" / "roster.json", {"cast": []})
        for c in r.get("cast", []):
            if c.get("id") and c["id"] not in ids:
                roster["cast"].append(c)
                ids.add(c["id"])
                added.append(f"{series}:{c['id']}")
        lk = jl(src / "drama_auto" / "cast_looks.json", {})
        if isinstance(lk, dict) and isinstance(looks, dict):
            for k, v in lk.items():
                looks.setdefault(k, v)
        b = jl(src / "drama_auto" / "world" / "bible.json", {})
        if b:
            mem = {k: b[k] for k in ("characters", "relations", "timeline", "running_gags") if k in b}
            (ROOT / "cast" / "memory").mkdir(parents=True, exist_ok=True)
            (ROOT / "cast" / "memory" / f"{series}.json").write_text(json.dumps(mem, indent=1, ensure_ascii=False) + "\n")
        audio = src / "drama_assets" / "v3" / "audio"
        if audio.is_dir():
            for w in audio.glob("*/line_*.wav"):
                if w.parent.name in ("_shared", "rejected"):
                    continue
                dst = ROOT / "voice_bank" / "audio" / series / w.parent.name / w.name
                if not dst.exists():
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(w, dst)
                    lines += 1
        m = jl(src / "drama_assets" / "v3" / "voice_bank_manifest.json", {})
        for k, e in (m.get("entries") or {}).items():
            if e.get("shared") or k in man["entries"]:
                continue
            files = [f"{series}/{f}" for f in e.get("files", []) if not f.startswith("_shared/")
                     and (ROOT / "voice_bank" / "audio" / series / f).is_file()]
            if files:
                man["entries"][k] = dict(e, files=files, series=series)
    roster_p.write_text(json.dumps(roster, indent=2, ensure_ascii=False) + "\n")
    if isinstance(looks, dict):
        looks_p.write_text(json.dumps(looks, indent=2, ensure_ascii=False) + "\n")
    man_p.parent.mkdir(parents=True, exist_ok=True)
    man_p.write_text(json.dumps(man, indent=1, ensure_ascii=False, sort_keys=True))
    print(f"harvest: new characters {added or 'none'}, new voice lines {lines}, bank entries {len(man['entries'])}")


if __name__ == "__main__":
    args = sys.argv[1:]
    main([tuple(a.split("=", 1)) for a in args])

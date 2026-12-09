"""Idempotent: add the Kisah Nicol Arc 2 cast (Bang Jago, Kardi) to the shared roster + looks.
Source: /workspace/nicol_arcs/ROSTER_PATCH.json (+ looks from build/build.py). 'niko' is NOT removed here
(older configs still list it); nicolas-projek simply never casts it. Usage: python3 tools/apply_nicol_patch.py <cast_dir>"""
import json
import sys
from pathlib import Path

ROSTER = {
    "jago": {"id": "jago", "name": "Bang Jago", "tier": "backup", "age": 52,
             "role": "Mantan komandan terminal, kini pensiun dan jual nasi uduk; kawan lama Nicol",
             "bio": "Pria 52 tahun bertubuh besar, kepala plontos, kumis tebal, jaket kulit hitam lusuh. Dulu komandan terminal yang disegani, sekarang jual nasi uduk. Bicara pelan dan berat, jarang senyum, tapi diam-diam lembut; takut istri dan panci.",
             "catchphrases": ["Dulu kami dorong truk, masa motor nggak bisa.", "Sangarnya nggak pensiun."],
             "voice": "Orus", "voice_style": "Cowok Jakarta umur lima puluhan, suara berat dalam, bicara pelan dan berwibawa, jeda panjang, humor kering.",
             "props": []},
    "kardi": {"id": "kardi", "name": "Kardi", "tier": "backup", "age": 45,
              "role": "Mantan penagih pasar, kini tukang jamu keliling; kawan lama Nicol",
              "bio": "Pria 45 tahun gempal, rambut cepak, kaos loreng, bawa termos jamu. Dulu penagih pasar, sekarang tukang jamu. Ramah, heboh, suka memeluk orang, selalu menyebut kangen.",
              "catchphrases": ["Kangen setengah mati!", "Yang pegang botol, bukan golok."],
              "voice": "Sadaltager", "voice_style": "Cowok umur empat puluhan, suara ramah dan heboh, cepat, logat Jawa-Jakarta, suka tertawa.",
              "props": []},
}
LOOKS = {
    "jago": {"base": "udin", "name": "Bang Jago", "skin": [160, 112, 80], "face": "wide", "stache": "thick", "top": "jaket",
             "top_c": [28, 28, 32], "height": 1.08, "width": 1.25},
    "kardi": {"base": "udin", "name": "Kardi", "skin": [150, 104, 74], "face": "wide", "top": "kaos", "top_c": [78, 96, 58],
              "height": 1.0, "width": 1.2},
}


def apply(cast_dir: Path) -> list:
    done = []
    rp, lp = cast_dir / "roster.json", cast_dir / "cast_looks.json"
    r = json.loads(rp.read_text(encoding="utf-8"))
    have = {c["id"] for c in r["cast"]}
    for cid, c in ROSTER.items():
        if cid not in have:
            r["cast"].append(c); done.append(f"roster+{cid}")
    rp.write_text(json.dumps(r, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    l = json.loads(lp.read_text(encoding="utf-8"))
    for cid, v in LOOKS.items():
        if cid not in l.setdefault("looks", {}):
            l["looks"][cid] = v; done.append(f"looks+{cid}")
    lp.write_text(json.dumps(l, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return done


if __name__ == "__main__":
    print(apply(Path(sys.argv[1] if len(sys.argv) > 1 else "cast")))

#!/usr/bin/env python3
"""Brand files built from Tools/dropbox_labels.json: label and SDS data transcribed from the maintainer's
own label archive (plus brand websites where the archive was incomplete). Each product names its source.
Run: python3 Tools/make_dropbox_packs.py (then Tools/make_library_packs.py to refresh the index)."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "Library")
FILES = os.path.join(HERE, "dropbox_files.txt")

def slug(t): return re.sub(r"[^a-z0-9]+", "-", t.lower().replace("'", "")).strip("-")

data = json.load(open(os.path.join(HERE, "dropbox_labels.json")))
names = []
for brand, b in data.items():
    subs, ids = [], {}
    for p in b["products"]:
        a = {k: v for k, v in p["analysis"].items() if v}
        if "Urea" in a: a["NH4"] = round(a.get("NH4", 0) + a.pop("Urea"), 4)
        src = p["source"] + (f". {p['notes'].strip()}" if p.get("notes") else "")
        e = {"id": slug(p["name"]), "name": p["name"], "analysis": a, "keywords": brand}
        if p.get("liquid"):
            e["liquid"] = True
            e["density"] = p.get("density") or 1.0
            if not p.get("density"): src += ". Density not published; 1.0 assumed"
        if "Urea" in p["analysis"]: src += ". Urea N entered as NH4"
        e["source"] = src
        subs.append(e); ids[p["name"]] = e["id"]
    f = {"format": "nutelab", "version": 1, "substances": subs,
         "publisher": {"name": brand, "id": slug(brand), **({"website": b["website"]} if b.get("website") else {})}}
    progs = []
    for pr in b.get("programs", []):
        stages = [{"name": s["name"], "doses": {ids[k]: v for k, v in s["doses"].items() if v}} for s in pr["stages"]]
        p = {"id": slug(pr["name"]), "brand": brand, "name": pr["name"], "per": pr["per"], "source": pr["source"],
             "products": sorted({k for s in stages for k in s["doses"]}), "stages": stages}
        if pr.get("notes"): p["notes"] = pr["notes"]
        progs.append(p)
    if progs: f["programs"] = progs
    name = brand + ".nutelab"
    json.dump(f, open(os.path.join(OUT, name), "w"), indent=1, sort_keys=True, ensure_ascii=False)
    names.append(name)
    print(brand, len(subs), "products", len(progs), "programs")
open(FILES, "w").write("\n".join(names) + "\n")

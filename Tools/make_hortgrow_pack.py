#!/usr/bin/env python3
"""Library/HortGrow.nutelab: HortGrow's own file for its Base, Build and Bulk nutrient line, published by HortGrow.

Everything is worked out from the INPUTS below, which follow HortGrow's formulation workbook and its feed chart.
When HortGrow changes a recipe, a label or a feed chart, edit INPUTS, bump REVISION, and run:
    python3 Tools/make_hortgrow_pack.py
    python3 Tools/make_library_packs.py        (refreshes Library/index.json)
Item ids never change, so growers who re-import the file get the update in place."""
import json, os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Library", "HortGrow.nutelab")

# ---------------------------------------------------------------- INPUTS
REVISION = "HortGrow Nutrient Feed Chart rev 1.1 (Dec 2026), calculated from HortGrow formulation workbook rev 1.1"
LB, GAL = 453.592, 3.78541

# Each product's ppm at its workbook design point (1 lb/gal stock injected at `ratio`), from the workbook's
# HydroBuddy results. Base N is split nitrate:ammonium by `nh4_share` (Cal Prime, 0.167 : 0.003).
PRODUCTS = {
    "base": dict(name="HortGrow Base (Cal+Micro)", grade="16-0-0", part="A", ratio=100, solubility=360,
                 ppm=dict(N=190.6, Ca=263.5, Fe=3.6, Mn=2.4, Zn=1.2, B=0.8, Cu=0.6, Mo=0.1, Na=0.9), nh4_share=0.003 / 0.170,
                 sds="HGS-003", label="Label guarantee 16-0-0 with 22% Ca; stock tank A", limit="3 lb/gal",
                 keywords="HortGrow, Base, calcium nitrate, micronutrients"),
    "build": dict(name="HortGrow Build (Veg)", grade="0-6-20", part="B", ratio=100, solubility=240,
                  ppm=dict(P=33.0, K=201.8, Mg=66.0, S=148.3),
                  sds="HGS-001", label="Label guarantee 0-6-20 with 5% Mg and 12% S; stock tank B", limit="2 lb/gal, potassium sulfate limited",
                  keywords="HortGrow, Build, Veg"),
    "bulk": dict(name="HortGrow Bulk (Bloom)", grade="0-9-24", part="B", ratio=75, solubility=180,
                  ppm=dict(P=66.0, K=327.1, Mg=72.0, S=190.2),
                  sds="HGS-002", label="Label guarantee 0-9-24 with 4% Mg and 12% S; stock tank B", limit="1.5 lb/gal, potassium sulfate limited",
                  keywords="HortGrow, Bulk, Bloom, Flower"),
}
# Calculated EC at the two design points (Base + Build, Base + Bulk), and the Base share of the veg EC
# (limiting equivalent conductance ratio, Base 1.464 : Build 1.254 per g/L).
EC_VEG, EC_BLOOM, BASE_SHARE = 2.216, 2.531, 1.464 / (1.464 + 1.254)
BULK_PER_BASE = 4 / 3           # flower ratio Base : Bulk = 3 : 4 by weight; veg Base : Build = 1 : 1

STAGES = ["Prop", "Veg W1", "Veg W2", "Veg W3", "Veg W4"] + [f"Flower W{i}" for i in range(1, 9)] + ["Fade"]
VEG_STAGES = 5                  # the first five stages use Build, the rest Bulk
PROGRAMS = {                    # target EC per stage, fertilizer contribution above source water
    "Light":    [0.8, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.8, 1.8, 1.8, 1.6, 1.4, 0.8],
    "Standard": [1.0, 1.6, 1.8, 2.0, 2.2, 2.3, 2.5, 2.5, 2.5, 2.5, 2.5, 2.2, 1.8, 1.0],
    "Heavy":    [1.2, 2.0, 2.2, 2.4, 2.6, 2.8, 3.0, 3.0, 3.2, 3.2, 3.0, 2.6, 2.2, 1.2],
}
EC_TABLE = [0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5]
NOTES = ("Grams per gallon of irrigation water for batch tanks. EC is the fertilizer contribution above source water. "
         "For stock injection, mix 1 lb per gallon of finished stock (119.8 g/L): Base in stock tank A, Build or Bulk in stock tank B; "
         "mL of stock per gallon equals grams per gallon times 8.345. Input pH 5.7 to 6.1. "
         "Vegetative ratio Base to Build 1:1 by weight; flower ratio Base to Bulk 3:4.")
# ---------------------------------------------------------------- END INPUTS

ref = {k: LB / p["ratio"] for k, p in PRODUCTS.items()}                 # design-point dose, g/gal
ids = {k: "hortgrow-" + k for k in PRODUCTS}

def analysis(key):
    p = PRODUCTS[key]
    pct = {e: v / (ref[key] / GAL) / 10 for e, v in p["ppm"].items()}  # % by weight = ppm / (g/L) / 10
    if "N" in pct:
        n = pct.pop("N")
        pct["NO3"], pct["NH4"] = n * (1 - p["nh4_share"]), n * p["nh4_share"]
    return {e: round(v, 4) for e, v in pct.items()}

k_base = EC_VEG * BASE_SHARE / ref["base"]                              # mS/cm per g/gal
k_build = EC_VEG * (1 - BASE_SHARE) / ref["build"]
k_bulk = (EC_BLOOM - EC_VEG * BASE_SHARE) / ref["bulk"]

def veg(ec):
    x = ec / (k_base + k_build)
    return {ids["base"]: round(x, 1), ids["build"]: round(x, 1)}

def bloom(ec):
    x = ec / (k_base + BULK_PER_BASE * k_bulk)
    return {ids["base"]: round(x, 1), ids["bulk"]: round(BULK_PER_BASE * x, 1)}

substances = []
for key, p in PRODUCTS.items():
    substances.append(dict(
        id=ids[key], name=p["name"], formula=p["grade"], part=p["part"], solubility=p["solubility"],
        analysis=analysis(key), keywords=p["keywords"],
        source=(f"Elemental analysis calculated from the HortGrow formulation workbook rev 1.1 (HydroBuddy results at "
                f"the 1:100 and 1:75 design points); SDS {p['sds']}. {p['label']}. "
                f"Solubility is the practical stock limit ({p['limit']}).")))

programs = []
for name, ecs in PROGRAMS.items():
    programs.append(dict(
        id=name.lower() + "-program", brand="HortGrow", name="HortGrow " + name, per="gal", source=REVISION,
        notes=NOTES + " Target EC by stage: " + ", ".join(f"{s} {e}" for s, e in zip(STAGES, ecs)) + ".",
        products=list(ids.values()),
        stages=[dict(name=s, doses=(veg if i < VEG_STAGES else bloom)(ec)) for i, (s, ec) in enumerate(zip(STAGES, ecs))]))
for label, fn, part, ratio in (("Veg", veg, "build", "Base and Build 1:1"), ("Bloom", bloom, "bulk", "Base and Bulk 3:4")):
    programs.append(dict(
        id="by-target-ec-" + label.lower(), brand="HortGrow", name=f"HortGrow by target EC ({label})", per="gal",
        source=REVISION, notes=ratio + " by weight. EC is above source water.",
        products=[ids["base"], ids[part]], stages=[dict(name=f"EC {e}", doses=fn(e)) for e in EC_TABLE]))

def reference(part):
    base = PRODUCTS["base"]
    out = {e: v for e, v in base["ppm"].items() if e != "N"}
    out["NO3"] = round(base["ppm"]["N"] * (1 - base["nh4_share"]), 1)
    out["NH4"] = round(base["ppm"]["N"] * base["nh4_share"], 1)
    out.update(PRODUCTS[part]["ppm"])
    return out

formulations = [
    dict(id="reference-veg", name="HortGrow Veg reference (EC 2.2)", group="HortGrow", ppm=reference("build"),
         notes=f"Base and Build at 1:100 from 1 lb/gal stock (4.54 g/gal each); calculated EC {EC_VEG}."),
    dict(id="reference-bloom", name="HortGrow Bloom reference (EC 2.5)", group="HortGrow", ppm=reference("bulk"),
         notes=f"Base at 1:100 and Bulk at 1:75 from 1 lb/gal stock (4.54 and 6.05 g/gal); calculated EC {EC_BLOOM}."),
]

file = dict(format="nutelab", version=1, publisher=dict(name="HortGrow", id="hortgrow", website="https://hortgrow.com"),
            substances=substances, formulations=formulations, programs=programs)
with open(OUT, "w") as f:
    json.dump(file, f, indent=1, sort_keys=True, ensure_ascii=False)
    f.write("\n")
print(f"HortGrow: {len(substances)} products, {len(programs)} programs, "
      f"{sum(len(p['stages']) for p in programs)} stages, {len(formulations)} formulations")

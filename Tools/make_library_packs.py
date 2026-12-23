#!/usr/bin/env python3
"""Builds Library/<Brand>.nutelab: one downloadable file per nutrient brand, holding its products and feed
programs, plus Library/index.json listing them and the salt-supplier files for the website.
Run `make library` to rebuild everything in order.

New installs don't include these. Users download the brands they use and open the file (double-click, or
File > Import...). Label analyses are % w/w as printed (P as P2O5, K as K2O). Doses are per the program's unit.
The files are self-contained: this script reads no user data, and no prices.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "Library")
CARRIED_SOURCE = "Label analysis carried over from the earlier library; confirm against the current label"

def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower().replace("'", "")).strip("-")


products = []


def label(name, brand, liquid, density, source, formula="", **ga):
    products.append(dict(name=name, brand=brand, formula=formula, isLiquid=liquid, density=density,
                         label=ga, source=source))


# ---- Researched labels -------------------------------------------------------------
GH_LBL = "General Hydroponics label (1000bulbs.com product label PDF)"
NUTE = "Nute-O-Rama for density"
label("General Hydroponics FloraMicro", "General Hydroponics", True, 1.227, f"{GH_LBL}; {NUTE}",
      NO3=4.7, NH4=0.3, K2O=1.0, Ca=5.0, B=0.01, Co=0.0005, Cu=0.01, Fe=0.1, Mn=0.05, Mo=0.0008, Zn=0.015)
label("General Hydroponics FloraGro", "General Hydroponics", True, 1.112, f"GH label 2-1-6; {NUTE}",
      NO3=1.75, NH4=0.25, P2O5=1.0, K2O=6.0, Mg=0.5)
label("General Hydroponics FloraBloom", "General Hydroponics", True, 1.149, f"GH label 0-5-4; {NUTE}",
      P2O5=5.0, K2O=4.0, Mg=1.5, S=1.0)
label("General Hydroponics FloraNova Grow", "General Hydroponics", True, 1.5, f"{GH_LBL} (GH1622); density from GH SDS (SG 1.5)",
      NO3=6.1, NH4=0.9, P2O5=4.0, K2O=10.0, Ca=4.0, Mg=1.5, S=2.0, B=0.01, Co=0.002, Cu=0.01, Fe=0.1, Mn=0.03, Mo=0.003, Zn=0.02)
label("General Hydroponics FloraNova Bloom", "General Hydroponics", True, 1.5, f"{GH_LBL} (GH1632); density from GH SDS (SG 1.5)",
      NO3=3.75, NH4=0.25, P2O5=8.0, K2O=7.0, Ca=4.0, Mg=2.0, S=2.0, B=0.01, Co=0.002, Cu=0.01, Fe=0.1, Mn=0.03, Mo=0.003, Zn=0.01)
label("General Hydroponics MaxiGro", "General Hydroponics", False, 1, "GH label 10-5-14 (Nute-O-Rama)",
      NO3=8.5, NH4=1.5, P2O5=5.0, K2O=14.0, Ca=6.0, Mg=2.0, S=3.0, Fe=0.12, Mn=0.05)
label("General Hydroponics MaxiBloom", "General Hydroponics", False, 1, "GH label 5-15-14 (Nute-O-Rama)",
      NO3=4.5, NH4=0.5, P2O5=15.0, K2O=14.0, Ca=5.0, Mg=3.5, S=4.0, Fe=0.1)
label("Heavy 16 Veg A", "Heavy 16", True, 1, CARRIED_SOURCE,
      NO3=3.7, NH4=0.3, K2O=1.0, Ca=5.0, Fe=0.1, Zn=0.0101, Mo=0.001)
label("Heavy 16 Veg B", "Heavy 16", True, 1, "Heavy 16 label 1.25-2.7-5.8 (1000bulbs.com PDF)",
      NO3=1.2, NH4=0.05, P2O5=2.7, K2O=5.8, Mg=1.5, S=2.0)
label("Heavy 16 Bud A", "Heavy 16", True, 1, "Heavy 16 label 4.0-0-2.0 (1000bulbs.com PDF)",
      NO3=3.96, NH4=0.04, K2O=2.0, Ca=4.2, Fe=0.1, Mo=0.0008)
label("Heavy 16 Bud B", "Heavy 16", True, 1, "Heavy 16 label 1.25-3.7-6.0 (1000bulbs.com PDF)",
      NO3=1.2, NH4=0.05, P2O5=3.7, K2O=6.0, Mg=1.5, S=2.0)
label("Jack's 5-12-26 Part A (2023)", "Jack's Nutrients", False, 1, "Jack's label F1313 Rev. 12/23 (bfgsupply.com PDF)",
      NO3=5.0, P2O5=12.0, K2O=26.0, Mg=6.2, S=8.5, B=0.05, Cu=0.02, Fe=0.3, Mn=0.05, Mo=0.02, Zn=0.015)
label("Jack's 15-0-0 Cal-Nit Part B", "Jack's Nutrients", False, 1,
      "Derived from Jack's 3-2-1 chart (Part B supplies 93 ppm NO3-N, 7 ppm NH4-N, 120 ppm Ca at 2.55 g/gal)",
      NO3=13.8, NH4=1.04, Ca=17.8)

# ---- Products with analyses carried over from the earlier library ----------------------
# Label-style analysis, % w/w. Confirm each against the manufacturer's current label.
# name, brand, formula, liquid, density, analysis
CARRIED_OVER = [
    ('Athena Pro Core', 'Athena', '14-0-0', False, 1, {'NO3': 14, 'Ca': 17, 'Fe': 0.07, 'Mn': 0.025, 'Zn': 0.01, 'B': 0.015, 'Cu': 0.01, 'Mo': 0.002}),
    ('Athena Pro Grow', 'Athena', '2-8-20', False, 1, {'NO3': 2, 'Mg': 3, 'S': 8, 'Fe': 0.1, 'P2O5': 8.0, 'K2O': 20.0}),
    ('Athena Pro Bloom', 'Athena', '0-12-24', False, 1, {'Mg': 3, 'S': 9, 'Fe': 0.1, 'P2O5': 12.0, 'K2O': 24.0}),
    ('GH FloraPro Grow', 'General Hydroponics', 'Grow', False, 1, {'NO3': 7, 'NH4': 3, 'Mg': 3.5, 'S': 4.5, 'P2O5': 12.0, 'K2O': 22.0}),
    ('GH FloraPro Bloom', 'General Hydroponics', 'Bloom', False, 1, {'NO3': 6.5, 'NH4': 0.5, 'Mg': 5, 'S': 6.5, 'P2O5': 12.0, 'K2O': 27.0}),
    ('GH FloraPro Late Bloom', 'General Hydroponics', 'Late Bloom', False, 1, {'Mg': 4, 'S': 9, 'P2O5': 24.0, 'K2O': 26.0}),
    ('GH FloraPro Calcium + Micros', 'General Hydroponics', 'CaNO3+Micros', False, 1, {'NO3': 13.1, 'Ca': 17, 'Fe': 0.3, 'Mn': 0.09, 'Zn': 0.02, 'B': 0.06, 'Cu': 0.02, 'Mo': 0.007}),
    ('HGV Base (19% Ca)', 'HGV', 'HGV Base', False, 1, {'NO3': 14.5, 'Ca': 19}),
    ('HGV Growth', 'HGV', 'HGV Growth', False, 1, {'NO3': 3, 'Mg': 2.5, 'Fe': 0.15, 'Mn': 0.035, 'Zn': 0.018, 'B': 0.02, 'Cu': 0.015, 'Mo': 0.008, 'P2O5': 6.0, 'K2O': 22.0}),
    ('HGV Bloom', 'HGV', 'Bloom', False, 1, {'Mg': 2.5, 'Fe': 0.15, 'Mn': 0.035, 'Zn': 0.018, 'B': 0.02, 'Cu': 0.015, 'Mo': 0.008, 'P2O5': 10.0, 'K2O': 26.001}),
    ('Front Row Ag Part A', 'Front Row Ag', 'Front Row Ag Part A', False, 1, {'NO3': 14, 'Ca': 14, 'Fe': 0.35, 'Mn': 0.1, 'Zn': 0.05, 'B': 0.05, 'Cu': 0.05, 'Mo': 0.003, 'K2O': 8.0}),
    ('Front Row Ag Part B', 'Front Row Ag', 'Front Row Ag Part B', False, 1, {'NO3': 2, 'Mg': 5, 'S': 7, 'P2O5': 13.0, 'K2O': 17.0}),
    ('Front Row Ag Bloom', 'Front Row Ag', 'Front Row Ag Bloom', False, 1, {'Mg': 1.5, 'S': 4, 'P2O5': 35.0, 'K2O': 29.0}),
    ('JR Crop Tech Vegetative', 'JR Crop Tech', '9-17-28', False, 1, {'NO3': 7, 'NH4': 2, 'Mg': 2.8, 'Fe': 0.3, 'Mn': 0.1, 'Zn': 0.05, 'B': 0.05, 'Cu': 0.018, 'Mo': 0.01, 'P2O5': 17.0, 'K2O': 28.0}),
    ('JR Crop Tech Flower', 'JR Crop Tech', '0-21-26', False, 1, {'Mg': 5.25, 'S': 11, 'Fe': 0.14, 'Mn': 0.07, 'Zn': 0.04, 'B': 0.03, 'Cu': 0.01, 'Mo': 0.006, 'P2O5': 21.0, 'K2O': 26.0}),
    ('Americore Vegetative', 'Americore', '8-14-26', False, 1, {'NO3': 5, 'NH4': 3, 'Mg': 2.8, 'Fe': 0.3, 'Mn': 0.1, 'Zn': 0.03, 'B': 0.05, 'Cu': 0.018, 'Mo': 0.01, 'P2O5': 14.0, 'K2O': 26.0}),
    ('Americore Flowering', 'Americore', '0-18-26', False, 1, {'Mg': 4, 'S': 10, 'Fe': 0.14, 'Mn': 0.07, 'Zn': 0.02, 'B': 0.03, 'Cu': 0.01, 'Mo': 0.006, 'P2O5': 18.0, 'K2O': 26.0}),
    ('Americal Calcium Nitrate', 'Americore', '13-0-0-18 Ca', False, 1, {'NO3': 13, 'Ca': 18}),
    ('MasterBlend Cannabis', 'MasterBlend', '0-20-42', False, 1, {'S': 9, 'Fe': 0.35, 'Mn': 0.09, 'Zn': 0.02, 'B': 0.03, 'Cu': 0.02, 'Mo': 0.01, 'P2O5': 20.0, 'K2O': 42.0}),
    ('Jacks 5-12-26', "Jack's Nutrients", '5-12-26', False, 1, {'NO3': 5, 'Mg': 6.3, 'S': 8.5, 'Fe': 0.3, 'Mn': 0.05, 'Zn': 0.015, 'B': 0.05, 'Cu': 0.015, 'Mo': 0.019, 'P2O5': 12.0, 'K2O': 26.0}),
    ('drip hydro powder a', 'drip hydro', 'drip hydro powder a', False, 1, {'NO3': 15, 'Ca': 19}),
    ('drip hydro powder b', 'drip hydro', 'drip hydro powder b', False, 1, {'Mg': 4.65, 'S': 13.1, 'P2O5': 7.0, 'K2O': 25.0}),
    ('drip hydro powder c', 'drip hydro', 'drip hydro powder c', False, 1, {'Mg': 2.96, 'S': 7.28, 'P2O5': 32.0, 'K2O': 32.0}),
    ('drip hydro powder d', 'drip hydro', 'drip hydro powder d', False, 1, {'Fe': 8.13, 'Mn': 2.6, 'Zn': 1.3, 'B': 0.98, 'Cu': 0.25, 'Mo': 0.98}),
    ('King Solomon Veg A', 'King Solomon', 'King Solomon Veg A', False, 1, {'NO3': 14, 'Ca': 17, 'Fe': 0.3, 'K2O': 2.0}),
    ('King Solomon Veg B', 'King Solomon', 'King Solomon Veg B', False, 1, {'Mg': 5.5, 'Mn': 0.2, 'Zn': 0.04, 'B': 0.07, 'Cu': 0.01, 'Mo': 0.006, 'P2O5': 18.0, 'K2O': 23.0}),
    ('Calcium Nitrate (Yara)', 'Salts', '5Ca(NO3)2.NH4NO3.10H2O', False, 1, {'NO3': 14.1, 'NH4': 1.4, 'Ca': 18.5}),
    ('Epsom Salt (9.6% Mg, 12% S)', 'Salts', 'MgSO4.7H2O', False, 1, {'Mg': 9.6, 'S': 12}),
]
for name, brand, formula, liquid, density, ga in CARRIED_OVER:
    label(name, brand, liquid, density, CARRIED_SOURCE, formula, **ga)
# ---- Branded pH adjusters (moved out of the app's starter) ---------------------------------
label("GH pH Down (Phosphoric)", "General Hydroponics", True, 1.13,
      "General Hydroponics SDS: phosphoric acid, citric acid and MAP, specific gravity 1.13. Modeled as ~17% "
      "phosphoric acid (P = 17% of 31.61%); confirm with a meter.", "H3PO4", P=5.374)
label("Advanced Nutrients pH Down (Phosphoric)", "Advanced Nutrients", True, 1.58,
      "Retailer label: 55% P2O5 from phosphoric acid (about 75% H3PO4).", "H3PO4", P2O5=55)
label("N-pHuric 10/55", "Loveland Products", True, 1.53,
      "Loveland label 10-0-0-18S, all urea N; 12.77 lb/gal. Urea N is listed under NH4.", "CO(NH2)2.H2SO4", NH4=10, S=18)
label("N-pHuric 15/49", "Loveland Products", True, 1.47,
      "Loveland label 15-0-0-16S, all urea N. Density estimated; check your container. Urea N is listed under NH4.",
      "CO(NH2)2.H2SO4", NH4=15, S=16)
label("Calcium Chloride (34% Ca, 60% Cl)", "Salts", False, 1, "JR CropTech feed chart specification (jrcroptech.com/resources)",
      "CaCl2", Ca=34, Cl=60)

# ---- Programs -----------------------------------------------------------------------
programs = []


def program(brand, name, unit, source, stages, notes="", id=None):
    programs.append(dict(brand=brand, name=name, unit=unit, source=source, notes=notes, id=id or slug(name),
                         stages=[dict(name=n, doses={k: v for k, v in d.items() if v}) for n, d in stages]))


# GH Flora Series 3-Part weekly charts (all amounts per US gallon)
GH_WEEKS = ["Grow W1 Seedling/Clone", "Grow W2 Early", "Grow W3 Early", "Grow W4 Late",
            "Bloom W1 Early", "Bloom W2 Early", "Bloom W3 Mid", "Bloom W4 Mid", "Bloom W5 Mid",
            "Bloom W6 Late", "Bloom W7 Late", "Bloom W8 Ripen"]
flora = {
    "Aggressive": ([2.5, 5.2, 7.0, 8.5, 7.6, 7.6, 6.6, 6.6, 6.6, 4.7, 4.7, 2.8],
                   [2.5, 4.8, 6.5, 8.0, 6.6, 6.6, 6.6, 6.6, 6.6, 4.7, 4.7, 2.8],
                   [2.5, 3.7, 4.8, 6.0, 8.5, 8.5, 9.5, 9.5, 9.5, 5.7, 5.7, 4.5]),
    "Medium": ([2.0, 4.2, 5.6, 6.8, 6.1, 6.1, 5.3, 5.3, 5.3, 3.8, 3.8, 2.3],
               [2.0, 3.8, 5.2, 6.4, 5.3, 5.3, 5.3, 5.3, 5.3, 3.8, 3.8, 2.3],
               [2.0, 3.0, 3.8, 4.8, 6.8, 6.8, 7.6, 7.6, 7.6, 4.5, 4.6, 3.6]),
}
for strength, (micro, gro, bloom) in flora.items():
    program("General Hydroponics", f"Flora Series 3-Part — {strength}", "ml/gal",
            "GH FloraSeries Professional 3-Part Weekly Feedchart (generalhydroponics.com)",
            [(GH_WEEKS[i], {"General Hydroponics FloraMicro": micro[i], "General Hydroponics FloraGro": gro[i],
                            "General Hydroponics FloraBloom": bloom[i]}) for i in range(12)],
            "Add FloraMicro first. Week 9 is a plain-water flush.")

nova = {
    "Aggressive": ([2.5, 5.0, 6.0, 7.5], [7.5, 7.5, 6.3, 6.3, 6.3, 5.0, 5.0, 4.2]),
    "Medium": ([2.0, 4.0, 4.8, 6.0], [6.0, 6.0, 5.0, 5.0, 5.0, 4.0, 4.0, 3.5]),
    "Light": ([1.8, 3.5, 4.2, 5.3], [5.3, 5.3, 4.4, 4.4, 4.4, 3.5, 3.5, 3.0]),
}
for strength, (grow, bloom) in nova.items():
    stages = [(GH_WEEKS[i], {"General Hydroponics FloraNova Grow": grow[i]}) for i in range(4)]
    stages += [(GH_WEEKS[4 + i], {"General Hydroponics FloraNova Bloom": bloom[i]}) for i in range(8)]
    program("General Hydroponics", f"FloraNova 1-Part — {strength}", "ml/gal",
            "GH FloraNova Professional 1-Part Weekly Feedchart (generalhydroponics.com)", stages, "Shake well.")

for strength, (g, b) in {"Aggressive": (6.5, 5.5), "Medium": (5.2, 4.4), "Light": (4.6, 3.9)}.items():
    program("General Hydroponics", f"MaxiSeries — {strength}", "g/gal",
            "GH MaxiSeries Growth Stage Feedchart (generalhydroponics.com)",
            [("Grow", {"General Hydroponics MaxiGro": g}), ("Bloom", {"General Hydroponics MaxiBloom": b})])

# FloraPro Powder Standard: chart doses are mL of 1 lb/gal stock per gallon -> g/gal
STOCK = 453.592 / 3785.41
fp = [("Propagation", 7.0, 9.0, 0, 0), ("Vegetative", 30.0, 35.0, 0, 0), ("Early Flower", 30.0, 0, 31.5, 8.0),
      ("Mid Flower", 26.5, 0, 27.5, 14.0), ("Late Flower", 18.5, 0, 15.5, 24.0), ("Finish", 12.5, 0, 0, 29.0)]
program("General Hydroponics", "FloraPro Powder — Standard", "g/gal",
        "GH FloraPro Powder Standard Feed Program (generalhydroponics.com)",
        [(n, {"GH FloraPro Calcium + Micros": round(c * STOCK, 3), "GH FloraPro Grow": round(g * STOCK, 3),
              "GH FloraPro Bloom": round(b * STOCK, 3), "GH FloraPro Late Bloom": round(l * STOCK, 3)})
         for n, c, g, b, l in fp],
        "GH lists mL of 1 lb/gal stock per gallon; converted here to grams of powder per gallon.")

# Athena Pro Line (grams per 10 L)
athena = {"Light": (3.2, 5.0, 4.8, 7.9, 2.4, 4.0), "Normal": (5.5, 9.2, 7.9, 13.2, 4.0, 6.6),
          "Heavy": (7.9, 13.2, 10.6, 17.7, 4.0, 6.6)}
for strength, (vc, vg, fc, fb, lc, lb) in athena.items():
    stages = [(f"Veg W{w}", {"Athena Pro Core": vc, "Athena Pro Grow": vg}) for w in range(1, 5)]
    stages += [(f"Flower W{w}", {"Athena Pro Core": fc, "Athena Pro Bloom": fb}) for w in range(1, 8)]
    stages += [("Flower W8", {"Athena Pro Core": lc, "Athena Pro Bloom": lb})]
    program("Athena", f"Pro Line — {strength}", "g/10L",
            "Athena Pro feeding charts (Athena distributor chart, London Grow)", stages,
            "Pro Line amounts are grams per 10 L. Balance is used as pH up; Cleanse not included.")
athena_ec = [(1.0, 1.5, 2.5), (1.5, 2.2, 3.6), (2.0, 3.0, 5.0), (2.5, 3.6, 6.0), (3.0, 4.3, 7.2)]
program("Athena", "Pro Line — by target EC (Grow)", "g/gal", "Athena Pro EC table (grams per gallon)",
        [(f"EC {ec}", {"Athena Pro Core": c, "Athena Pro Grow": g}) for ec, c, g in athena_ec])
program("Athena", "Pro Line — by target EC (Bloom)", "g/gal", "Athena Pro EC table (grams per gallon)",
        [(f"EC {ec}", {"Athena Pro Core": c, "Athena Pro Bloom": g}) for ec, c, g in athena_ec])

program("Heavy 16", "Heavy 16 Base A+B", "ml/gal", "Heavy 16 Veg and Bud A&B labels (midpoint of each range)",
        [("Clones", {"Heavy 16 Veg A": 4, "Heavy 16 Veg B": 4}),
         ("Early Veg", {"Heavy 16 Veg A": 6.5, "Heavy 16 Veg B": 6.5}),
         ("Late Veg", {"Heavy 16 Veg A": 9, "Heavy 16 Veg B": 9}),
         ("Early Bud", {"Heavy 16 Bud A": 9, "Heavy 16 Bud B": 9}),
         ("Mid Bud", {"Heavy 16 Bud A": 11, "Heavy 16 Bud B": 11}),
         ("Late Bud", {"Heavy 16 Bud A": 13.5, "Heavy 16 Bud B": 13.5})],
        "Labels give ranges: clones 3-5, early veg 5-8, late veg 8-10, early bud 8-10, mid 10-12, late 12-15 mL/gal.")

program("Jack's Nutrients", "Jack's 3-2-1 (official, 2023)", "g/gal", "Jack's 5-12-26 label F1313 Rev. 12/23",
        [("Constant feed", {"Jack's 5-12-26 Part A (2023)": 3.78, "Jack's 15-0-0 Cal-Nit Part B": 2.55})],
        "150 ppm N / 120 ppm Ca. The redesigned Part A includes Mg and S; add Epsom only if you want more Mg.")

# ---- Programs estimated from a grower comparison sheet -------------------------------
# Doses solved from the ppm on a grower's comparison sheet, not published by the brand. Each is named
# "(estimated)" and says so in its notes. The id keeps the earlier name so re-imports still match.
SHEET = "Estimated: back-calculated from a grower's nutrient comparison sheet (fits within 1.3%)"
CN, EP = "Calcium Nitrate (Yara)", "Epsom Salt (9.6% Mg, 12% S)"


def estimate(brand, name, stages, notes="", by=None):
    text = f"Estimated by NuteLab from a grower's comparison sheet; not published by {by or brand}."
    program(brand, f"{name} (estimated)", "g/gal", SHEET, stages, f"{text} {notes}".strip(), id=slug(name))


estimate("HGV", "HGV",
         [("Veg", {"HGV Base (19% Ca)": 4.2, "HGV Growth": 7.0}), ("Flower", {"HGV Base (19% Ca)": 4.2, "HGV Bloom": 7.0})])
estimate("Front Row Ag", "Front Row Ag",
         [("Veg", {"Front Row Ag Part A": 5.3, "Front Row Ag Part B": 3.5}),
          ("Flower", {"Front Row Ag Part A": 3.5, "Front Row Ag Part B": 2.3, "Front Row Ag Bloom": 2.3})],
         "Front Row's official charts are generated per target EC at frontrowag.com.")
program("JR Crop Tech", "JR Crop Tech", "g/gal", "JR CropTech published feed charts (jrcroptech.com/resources)",
        [("Veg", {"JR Crop Tech Vegetative": 4.0, CN: 3.0}),
         ("Flower", {"JR Crop Tech Flower": 7.0, CN: 3.5, "Calcium Chloride (34% Ca, 60% Cl)": 0.35})],
        "Veg is JR's EC 2.0 chart and Flower is its EC 3.0 chart. Flower uses anhydrous calcium chloride.")
estimate("Americore", "Americore",
         [("Veg", {"Americore Vegetative": 4.0, "Americal Calcium Nitrate": 3.0}),
          ("Flower", {"Americore Flowering": 7.0, "Americal Calcium Nitrate": 4.2})])
estimate("MasterBlend", "MasterBlend 4-18-38",
         [("Flower", {"MasterBlend Cannabis": 3.0, CN: 4.0, EP: 2.3})])
# Jack's 3-2-1 classic was dropped (Dec 8): the official Jack's 3-2-1 chart above replaces it.
estimate("drip hydro", "drip hydro powder",
         [("Veg", {"drip hydro powder a": 5.0, "drip hydro powder b": 5.0, "drip hydro powder d": 0.2}),
          ("Flower", {"drip hydro powder a": 5.0, "drip hydro powder b": 4.0, "drip hydro powder c": 2.0,
                      "drip hydro powder d": 0.2})])
program("King Solomon", "King Solomon veg (estimated)", "g/gal", SHEET,
        [("Veg", {"King Solomon Veg A": 5.0, "King Solomon Veg B": 3.6})],
        "Estimated by NuteLab from a grower's comparison sheet; not published by King Solomon. "
        "Flower column on the sheet didn't match the library labels, so it isn't included.", id=slug("King Solomon (veg)"))

# ---- Validate and write --------------------------------------------------------------
by_name = {p["name"]: p for p in products}
assert len(by_name) == len(products), "duplicate product names"
missing = sorted({k for pr in programs for st in pr["stages"] for k in st["doses"] if k not in by_name})
if missing:
    sys.exit(f"Programs reference unknown products: {missing}")


def per(unit):
    return "gal" if unit.endswith("/gal") else "10 L" if unit.endswith("/10L") else "L"


def substance(p):
    entry = dict(id=slug(p["name"]), name=p["name"], analysis=p["label"], source=p["source"])
    if p["formula"]: entry["formula"] = p["formula"]
    if p["isLiquid"]: entry.update(liquid=True, density=p["density"])
    if p["brand"] != "Salts": entry["keywords"] = p["brand"]
    return entry


# Files made by other scripts (salt suppliers) that this one keeps and lists in the index.
OTHER_FILES = {"Custom Hydro.nutelab": ("salts", "Tools/make_customhydro_pack.py")}
# Brand files transcribed from labels by Tools/make_label_packs.py; kept and listed like the generated ones.
LABEL_FILES = ["CropSalt.nutelab", "House & Garden.nutelab", "Plant Life Co.nutelab", "PowerSi.nutelab", "Vital Garden Supply.nutelab", "Cutting Edge Solutions.nutelab", "FloraFlex.nutelab", "Key Grow Solutions.nutelab", "Mills Nutrients.nutelab", "Rx Green.nutelab"]
LABEL_FILES += open(os.path.join(HERE, "dropbox_files.txt")).read().splitlines()
# Files a brand publishes itself, each built by its own script (HortGrow: Tools/make_hortgrow_pack.py).
LABEL_FILES += ["HortGrow.nutelab"]
os.makedirs(OUT, exist_ok=True)
for old in os.listdir(OUT):
    if old.endswith(".nutelab") and old not in OTHER_FILES and old not in LABEL_FILES: os.remove(os.path.join(OUT, old))
index = []
brands = {pr["brand"] for pr in programs} | {p["brand"] for p in products if p["brand"] != "Salts"}
for brand in sorted(brands, key=str.lower):
    progs = [pr for pr in programs if pr["brand"] == brand]
    used = []
    for pr in progs:
        for st in pr["stages"]:
            for n in sorted(st["doses"]):
                if n not in used: used.append(n)
    used += [p["name"] for p in products if p["brand"] == brand and p["name"] not in used]
    file = dict(format="nutelab", version=1, publisher=dict(name=brand, id=slug(brand)),
                substances=[substance(by_name[n]) for n in used],
                programs=[dict(id=pr["id"], brand=brand, name=pr["name"], per=per(pr["unit"]),
                               source=pr["source"], notes=pr["notes"] or None,
                               products=[slug(n) for n in dict.fromkeys(n for st in pr["stages"] for n in st["doses"])],
                               stages=[dict(name=st["name"], doses={slug(n): v for n, v in st["doses"].items()})
                                       for st in pr["stages"]])
                          for pr in progs])
    for pr in file["programs"]:
        if pr["notes"] is None: del pr["notes"]
    name = f"{brand}.nutelab"
    with open(os.path.join(OUT, name), "w") as f:
        json.dump(file, f, indent=1, ensure_ascii=False, sort_keys=True)
        f.write("\n")
    index.append(dict(file=name, brand=brand, kind="feed programs" if progs else "products", products=len(file["substances"]),
                      programs=len(file["programs"]), stages=sum(len(p["stages"]) for p in file["programs"])))

for name in LABEL_FILES:
    path = os.path.join(OUT, name)
    if not os.path.exists(path): sys.exit(f"{name} is missing; run Tools/make_label_packs.py first (or make library)")
    data = json.load(open(path))
    progs = data.get("programs", [])
    index.append(dict(file=name, brand=data["publisher"]["name"], kind="feed programs" if progs else "products",
                      products=len(data["substances"]), programs=len(progs), stages=sum(len(p["stages"]) for p in progs)))
index.sort(key=lambda e: e["brand"].lower())

for name, (kind, script) in OTHER_FILES.items():
    path = os.path.join(OUT, name)
    if not os.path.exists(path): sys.exit(f"{name} is missing; run {script} first (or make library)")
    data = json.load(open(path))
    index.insert(0, dict(file=name, brand=data["publisher"]["name"], kind=kind, products=len(data["substances"]),
                         priced=sum(1 for s in data["substances"] if "cost" in s), recommended=True))

with open(os.path.join(OUT, "index.json"), "w") as f:
    json.dump(dict(files=index), f, indent=1, ensure_ascii=False)
    f.write("\n")
print(f"Wrote {len(index) - len(OTHER_FILES)} brand files ({len(products)} products, {len(programs)} programs) to {os.path.normpath(OUT)}")

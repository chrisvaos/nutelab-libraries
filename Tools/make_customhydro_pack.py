#!/usr/bin/env python3
"""Builds Library/Custom Hydro.nutelab: the fertilizer salts, chelates and acids sold by Custom Hydro
(customhydronutrients.com), with each product's published analysis and Custom Hydro's list price.

This is the recommended download for new users. The app itself ships only generic, unpriced salts
(Resources/starter_library.json); this file adds the commercial grades that people actually weigh out,
priced so the Cost sections work straight away. Importing never replaces a price the user entered.

Prices come from Tools/customhydro_listings.json, a snapshot of Custom Hydro's public product list:
  python3 Tools/make_customhydro_pack.py            # rebuild from the committed snapshot
  python3 Tools/make_customhydro_pack.py --refresh  # download a fresh snapshot first, then rebuild

Price rule: the cheapest in-stock listing per kg (per litre for liquids) whose net size is at most about
25 kg / 55 lb (5 US gal for liquids), excluding shipping. A product with nothing in stock is listed without
a price. Analyses are the label's guaranteed analysis, % w/w (P as P2O5, K as K2O, Si as SiO2), unless a
formula and purity are given, in which case the percentages are for the pure compound.

Not included: N-P-K blends and brand lines (those are brand files), urea and organic nitrogen (not tracked),
biostimulants, cleaners, soil amendments (lime, dolomite, pelletized gypsum, wollastonite, TSP), and liquids
whose density isn't published.
"""
import json, os, re, sys, time, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SNAPSHOT = os.path.join(HERE, "customhydro_listings.json")
OUT = os.path.join(HERE, "..", "Library", "Custom Hydro.nutelab")
SITE = "https://customhydronutrients.com"
MAX_KG, MAX_L = 25.5, 5 * 3.78541 + 0.01

entries = []


def item(name, patterns, analysis, formula=None, keywords="", purity=None, liquid=False, density=None,
         note=None, exclude=None):
    """patterns: regexes matched against Custom Hydro listing titles (any match counts)."""
    entries.append(dict(name=name, patterns=patterns, exclude=exclude, analysis=analysis, formula=formula,
                        keywords=keywords, purity=purity, liquid=liquid, density=density, note=note))


# ---- Calcium and nitrogen ------------------------------------------------------------
item("Calcium Nitrate 15.5-0-0 (19% Ca)", [r"^Calcium Nitrate 15\.5-0-0", r"YaraLiva CalciNit",
     r"Haifa Cal GG 15\.5", r"Hi-Yield Calcium Nitrate"],
     dict(NO3=14.4, NH4=1.1, Ca=19), "5Ca(NO3)2.NH4NO3.10H2O", "calnit calcinit Yara Haifa")
item("Calcium Nitrate 17-0-0 Low-Ammonium (Haifa Cal Prime)", [r"Calcium Nitrate 17-0-", r"Haifa Cal Prime"],
     dict(NO3=16.7, NH4=0.3, Ca=23.5), "Ca(NO3)2", "calnit low ammonium")
item("Calcium Nitrate 13-0-0 Ammonium-Free (PureCal)", [r"13-0-0 Ammonium-Free Calcium Nitrate"],
     dict(NO3=13, Ca=18), "Ca(NO3)2", "calnit ammonium-free purecal")
item("Calcium Chloride 93% Anhydrous", [r"Calcium Chloride 93%"], dict(Ca=33, Cl=59), "CaCl2", "CaCl2")
item("Calcium Sulfate (Solution Grade Gypsum)", [r"Solution Grade Gypsum", r"Valu-Fil 650", r"Premium 97 Powdered Gypsum"],
     dict(Ca=22, S=17), "CaSO4.2H2O", "gypsum")
item("Calcium EDTA 9.7%", [r"Calcium EDTA chelated 9\.7", r"REXOLIN Calcium EDTA"], dict(Ca=9.7), "CaEDTA",
     "chelate Dissolvine Rexolin E-Ca-10")
item("Calcium Formate 30% Ca", [r"Calcium Formate"], dict(Ca=30), "Ca(HCOO)2", "formate")
item("Magnesium Nitrate 11-0-0", [r"Magnesium Nitrate Fertilizer 11-0-0", r"Magnisal"], dict(NO3=11, Mg=9.6),
     "Mg(NO3)2.6H2O", "magnisal")
item("Ammonium Sulfate 21-0-0 (SoluGreen)", [r"Ammonium Sulfate SoluGreen", r"SoluGreen Ammonium Sulfate"],
     dict(NH4=21, S=24), "(NH4)2SO4", "AMS")
item("Monoammonium Phosphate 12-61-0", [r"Monoammonium Phosphate 12-61-0", r"Haifa MAP 12-61-0"],
     dict(NH4=12, P2O5=61), "NH4H2PO4", "MAP")
item("Monoammonium Phosphate 11-52-0 (Bolifor)", [r"BOLIFOR MAP 11-52-0"], dict(NH4=11, P2O5=52), "NH4H2PO4",
     "MAP granular")
item("Nitric Acid 67%", [r"67% Nitric Acid"], dict(NO3=22.23), "HNO3", "pH down acid", purity=0.67, liquid=True,
     density=1.40, note="label guarantees 14-0-0")

# ---- Potassium and phosphate ----------------------------------------------------------
item("Potassium Nitrate (Greenhouse Grade, Haifa Multi-K GG)", [r"Potassium Nitrate Fertilizer – Greenhouse Grade",
     r"Multi-K GG"], dict(NO3=13.5, K=38.4), "KNO3", "saltpeter KNO3")
item("Potassium Nitrate (Hydroponic Grade, Haifa Multi-K RECI)", [r"Potassium Nitrate Fertilizer – Hydroponic Grade",
     r"Multi-K RECI"], dict(NO3=13.5, K=38.6), "KNO3", "saltpeter KNO3")
item("Monopotassium Phosphate 0-52-34", [r"Monopotassium Phosphate MKP", r"PeaK MKP 0-52-34"],
     dict(P2O5=52, K2O=34), "KH2PO4", "MKP")
item("Dipotassium Phosphate 0-40-53 (Haifa DKP)", [r"DKP 0-40-53"], dict(P2O5=40, K2O=53), "K2HPO4", "DKP")
item("Dipotassium Phosphate 0-41-54", [r"DKP 0-41-54"], dict(P2O5=41, K2O=54), "K2HPO4", "DKP")
item("PeKacid 0-60-20", [r"PeKacid 0-60-20"], dict(P2O5=60, K2O=20), "KH5(PO4)2", "acid phosphate ICL")
item("MagPhos 0-55-18 (4.2% Mg)", [r"MagPhos 0-55-18"], dict(P2O5=55, K2O=18, Mg=4.2), None, "magnesium phosphate")
item("Phosphoric Acid 75%", [r"Phosphoric Acid 75%"], dict(P=31.61), "H3PO4", "pH down acid", purity=0.75,
     liquid=True, density=1.579, note="label 0-54-0")
item("Potassium Sulfate 0-0-51 (Greenhouse Grade)", [r"Potassium Sulfate 0-0-51 Greenhouse", r"Haifa SOP GG 0-0-51"],
     dict(K2O=51, S=18), "K2SO4", "SOP")
item("Potassium Sulfate 0-0-53 (Protassium+ 3IX)", [r"0-0-53 Crystalline Potassium Sulfate", r"SOP 3IX 0-0-53"],
     dict(K2O=53, S=18), "K2SO4", "SOP crystalline")
item("Potassium Sulfate 0-0-50 (Organic Fines)", [r"Organic SOP 0-0-50", r"Sulfate of Potash Ultra Fines"],
     dict(K2O=50, S=17), "K2SO4", "SOP OMRI")
item("Potassium Sulfate 0-0-51.5 (SoluPotasse)", [r"SoluPotasse"], dict(K2O=51.5, S=18.7), "K2SO4", "SOP")
item("Potassium Sulfate 0-0-52 (Haifa SOP BIO)", [r"Haifa SOP BIO"], dict(K2O=52, S=18), "K2SO4", "SOP OMRI")
item("Potassium Magnesium Sulfate (KMS UltraFines)", [r"KMS UltraFines"], dict(K2O=21.5, Mg=10.8, S=22),
     "K2SO4.2MgSO4", "langbeinite sul-po-mag",
     note="Diamond K's own listing prints 26% K2O; Custom Hydro's repack page uses the 2026 product sheet's 21.5%")
item("Sul-Po-Mag 0-0-22 (K-Mag)", [r"Sul-Po-Mag"], dict(K2O=22, Mg=10.8, S=22), "K2SO4.2MgSO4",
     "langbeinite granular")
item("Potassium Carbonate 0-0-57 (DCAD Plus)", [r"Potassium Carbonate 0-0-57"], dict(K2O=57), "K2CO3.1.5H2O",
     "pH up")
item("Potassium Hydroxide Flake 0-0-75 (90%)", [r"Potassium Hydroxide Flake", r"OxyChem Potassium Hydroxide"],
     dict(K2O=75), "KOH", "pH up caustic potash")
item("Potassium Hydroxide 45% Liquid", [r"Potassium Hydroxide 45% Liquid"], dict(K=69.69), "KOH",
     "pH up caustic potash", purity=0.45, liquid=True, density=1.456)
item("Potassium Chloride 0-0-62", [r"Potassium Chloride"], dict(K2O=62, Cl=47), "KCl", "MOP muriate of potash")
item("Potassium Silicate (AgSil 16H)", [r"AgSil 16H"], dict(K2O=32, SiO2=52.8), "K2SiO3", "silica")
item("Potassium Silicate (Silica Pro)", [r"Silica Pro Potassium Silicate"], dict(K2O=33, SiO2=53), "K2SiO3", "silica")
item("Sulfuric Acid 40%", [r"Sulfuric Acid 40%"], dict(S=32.69), "H2SO4", "pH down acid", purity=0.40,
     liquid=True, density=1.30, note="label 13.0% S")

# ---- Magnesium ---------------------------------------------------------------------
item("Magnesium Sulfate Heptahydrate (9.5% Mg)", [r"^Magnesium Sulfate", r"Magriculture Magnesium Sulfate",
     r"Hi-Yield Magnesium Sulfate"], dict(Mg=9.5, S=12.5), "MgSO4.7H2O", "epsom salt")
item("Magnesium Sulfate (Haifa BitterMag)", [r"BitterMag"], dict(Mg=9.8, S=13), "MgSO4.7H2O", "epsom salt")
item("Magnesium Sulfate (K+S)", [r"K\+S Magnesium Sulfate"], dict(Mg=9.6, S=13), "MgSO4.7H2O", "epsom salt")
item("Magnesium Sulfate (Peñoles)", [r"Peñoles Magnesium Sulfate"], dict(Mg=9.8, S=12.9), "MgSO4.7H2O",
     "epsom salt Penoles")
item("Magnesium EDTA 6%", [r"Magnesium EDTA 6%", r"E-Mg-6"], dict(Mg=6.2), "MgEDTA", "chelate Rexolin")

# ---- Micronutrients ------------------------------------------------------------------
item("Iron DTPA 11%", [r"Iron DTPA Chelate 11% Fe", r"Sequestar® 11% Fe DTPA", r"Haifa Micro Fe DTPA 11%"],
     dict(Fe=11), "FeDTPA", "chelate")
item("Iron DTPA 11.6% (Dissolvine D-Fe-11)", [r"Dissolvine Iron DTPA"], dict(Fe=11.6), "FeDTPA", "chelate")
item("Iron EDTA 13.2% (Sequestar)", [r"Sequestar 13\.2% Fe EDTA"], dict(Fe=13.2), "FeEDTA", "chelate")
item("Iron EDDHA 6%", [r"Iron EDDHA Chelate 6%", r"Sequestar 6% Fe EDDHA"], dict(Fe=6), "FeEDDHA", "chelate")
item("Iron Sulfate Heptahydrate 20% Fe", [r"Iron Sulfate Heptahydrate"], dict(Fe=20, S=12), "FeSO4.7H2O",
     "ferrous sulfate copperas")
item("Iron Sulfate Monohydrate 30% Fe", [r"Ferrous Sulfate Monohydrate, 30% Iron"], dict(Fe=30, S=18), "FeSO4.H2O",
     "ferrous sulfate")
item("Copper Sulfate Pentahydrate 25% Cu", [r"Copper Sulfate"], dict(Cu=25, S=12.84), "CuSO4.5H2O", "bluestone")
item("Copper EDTA 15%", [r"Copper EDTA Chelate \| 15%", r"Dissolvine Copper EDTA 15%"], dict(Cu=15), "CuEDTA",
     "chelate Dissolvine")
item("Copper EDTA 14% (Brandt Sequestar)", [r"Sequestar 14% Copper EDTA"], dict(Cu=14), "CuEDTA", "chelate")
item("Manganese EDTA 13%", [r"Manganese EDTA 13%", r"Manganese EDTA Chelate \| 13%", r"Sequestar 13% Manganese EDTA",
     r"Dissolvine Manganese EDTA 13%"], dict(Mn=13), "MnEDTA", "chelate")
item("Manganese Sulfate 32% Mn, 19% S (Tecmangam)", [r"Tecmangam Gen 2", r"Tecmangam Manganese Sulfate Mini Granule"],
     dict(Mn=32, S=19), "MnSO4.H2O", "Tecmangam")
item("Manganese Sulfate 32% Mn, 18% S (Tecmangam Soluble Powder)", [r"Tecmangam Manganese Sulfate Soluble Powder"],
     dict(Mn=32, S=18), "MnSO4.H2O", "Tecmangam")
item("Manganese Sulfate 29% Mn", [r"^Manganese Sulfate fertilizer"], dict(Mn=29, S=17), "MnSO4.H2O", "",
     note="S estimated from the Mn:S ratio of manganese sulfate monohydrate")
item("Zinc EDTA 14%", [r"Zinc EDTA Chelate 14%", r"Sequestar 14% Zinc EDTA"], dict(Zn=14), "ZnEDTA", "chelate")
item("Zinc EDTA 15% (Dissolvine)", [r"Dissolvine Zinc EDTA 15%"], dict(Zn=15), "ZnEDTA", "chelate")
item("Zinc Sulfate Monohydrate 35.5% Zn", [r"^Zinc Sulfate", r"Maximo 36\d", r"Old Bridge Zinc Sulfate"],
     dict(Zn=35.5, S=17.5), "ZnSO4.H2O", "")
item("Boric Acid 17.5% B", [r"Boric Acid Powder"], dict(B=17.5), "H3BO3", "")
item("Solubor 20.5% B", [r"Solubor"], dict(B=20.5, Na=10.9), "Na2B8O13.4H2O", "disodium octaborate",
     note="Na from the formula")
item("Sodium Molybdate 39.5% Mo", [r"Sodium Molybdate"], dict(Mo=39.5, Na=19), "Na2MoO4.2H2O", "")
item("Chelated Micronutrient Mix (Plant-Prod)", [r"Chelated Micronutrient Mix"],
     dict(Fe=7, Mn=2, Zn=0.4, Cu=0.1, B=1.3, Mo=0.06), None, "micros trace elements")


# ---- Snapshot -------------------------------------------------------------------------
def matches(e, title):
    return any(re.search(p, title, re.I) for p in e["patterns"]) and not (
        e["exclude"] and re.search(e["exclude"], title, re.I))


def refresh():
    products, page = [], 1
    while True:
        req = urllib.request.Request(f"{SITE}/products.json?limit=250&page={page}", headers={
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 "
                          "(KHTML, like Gecko) Version/17.0 Safari/605.1.15",
            "Accept": "application/json"})
        batch = json.load(urllib.request.urlopen(req, timeout=60))["products"]
        if not batch: break
        products += batch
        page += 1
        time.sleep(1)
    keep = [dict(title=p["title"], vendor=p["vendor"], handle=p["handle"],
                 variants=[dict(title=v["title"], price=v["price"], available=v["available"]) for v in p["variants"]])
            for p in products if any(matches(e, p["title"]) for e in entries)]
    keep.sort(key=lambda p: p["title"].lower())
    with open(SNAPSHOT, "w") as f:
        json.dump(dict(fetched=time.strftime("%Y-%m-%d"), source=f"{SITE}/products.json", listings=keep), f,
                  indent=1, ensure_ascii=False)
        f.write("\n")
    print(f"Snapshot: {len(keep)} of {len(products)} listings")


UNITS = {"lb": 0.45359237, "oz": 0.028349523, "kg": 1, "g": 0.001, "gal": 3.78541, "qt": 0.946353, "l": 1}
ALIAS = {"lbs": "lb", "pound": "lb", "pounds": "lb", "ounce": "oz", "ounces": "oz", "gallon": "gal", "gallons": "gal",
         "quart": "qt", "quarts": "qt", "liter": "l", "liters": "l", "litre": "l", "litres": "l"}
SIZE = re.compile(r"(\d+(?:\.\d+)?)\s*-?\s*(lbs?|pounds?|ounces?|oz|kg|g|gal(?:lon)?s?|quarts?|qt|l|liters?|litres?)\b",
                  re.I)


def size(text):
    """Net size in kg (dry) or L (liquid) from a title like '20 lb.' or '2.5 gallon'; None if absent."""
    found = SIZE.findall(text)
    if not found: return None
    qty, unit = found[-1]
    unit = ALIAS.get(unit.lower(), unit.lower())
    return float(qty) * UNITS[unit], unit in ("gal", "qt", "l")


def price(e, listings):
    best = None
    for p in listings:
        if not matches(e, p["title"]): continue
        for v in p["variants"]:
            if not v["available"]: continue
            s = size(v["title"]) if v["title"] != "Default Title" else None
            s = s or size(p["title"])
            if not s: continue
            amount, is_volume = s
            if e["liquid"] != is_volume: continue
            if amount > (MAX_L if e["liquid"] else MAX_KG): continue
            per = float(v["price"]) / amount
            if best is None or per < best[0]:
                label = p["title"] if v["title"] == "Default Title" else f"{p['title']}, {v['title']}"
                best = (per, label, float(v["price"]))
    return best


def main():
    if "--refresh" in sys.argv: refresh()
    snap = json.load(open(SNAPSHOT))
    listings = snap["listings"]
    unmatched = [e["name"] for e in entries if not any(matches(e, p["title"]) for p in listings)]
    if unmatched: sys.exit(f"No Custom Hydro listing matches: {unmatched}")
    claimed = {}
    for e in entries:
        for p in listings:
            if matches(e, p["title"]): claimed.setdefault(p["title"], []).append(e["name"])
    clashes = {t: n for t, n in claimed.items() if len(n) > 1}
    if clashes: sys.exit(f"Listings matched by more than one entry: {clashes}")

    slug = lambda t: re.sub(r"[^a-z0-9]+", "-", t.lower().replace("ñ", "n").replace("'", "")).strip("-")
    subs = []
    for e in entries:
        s = dict(id=slug(e["name"]), name=e["name"], analysis=e["analysis"],
                 keywords=" ".join(filter(None, ["Custom Hydro", e["keywords"]])))
        if e["formula"]: s["formula"] = e["formula"]
        if e["purity"]: s["purity"] = e["purity"]
        if e["liquid"]: s.update(liquid=True, density=e["density"])
        best = price(e, listings)
        notes = [e["note"]] if e["note"] else []
        if best:
            per, label, paid = best
            if e["liquid"]:
                s.update(cost=round(per * 3.78541, 2), costUnit="gal")
            else:
                s.update(cost=round(per * 0.45359237, 2), costUnit="lb")
            s["source"] = "; ".join([f"Custom Hydro: {label}, ${paid:.2f} on {snap['fetched']}, before shipping"] + notes)
        else:
            s["source"] = "; ".join([f"Custom Hydro (out of stock on {snap['fetched']}, no price)"] + notes)
        subs.append(s)
    file = dict(format="nutelab", version=1,
                publisher=dict(name="Custom Hydro", id="custom-hydro", website=SITE),
                substances=subs)
    with open(OUT, "w") as f:
        json.dump(file, f, indent=1, ensure_ascii=False, sort_keys=True)
        f.write("\n")
    priced = sum(1 for s in subs if "cost" in s)
    print(f"Wrote {len(subs)} Custom Hydro products ({priced} priced) to {os.path.normpath(OUT)}")


if __name__ == "__main__":
    main()

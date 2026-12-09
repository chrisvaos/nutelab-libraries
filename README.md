# NuteLab Libraries

Product and feed-program files for [NuteLab](https://nutelab.org), the nutrient calculator for Mac.
Each file in `Library/` is one nutrient brand or salt supplier. Download the ones you use and open them
in NuteLab: double-click the file, or use File > Import.

Importing adds the file's products and feed programs to your library. If something with the same name is
already there and differs, NuteLab asks which version to keep.

## Files

| File | What's in it |
| --- | --- |
| Custom Hydro | Fertilizer salts, chelates and acids, with list prices (recommended to start) |
| General Hydroponics, Athena, Heavy 16, Jack's Nutrients, JR Crop Tech | Products and the brand's published feed charts |
| Cutting Edge Solutions | Products and feed programs from the labels |
| HGV, Front Row Ag, Americore, MasterBlend, drip hydro, King Solomon | Products, plus a feed program marked "(estimated)" |
| Advanced Nutrients, FloraFlex, Key Grow Solutions, Loveland Products, Rx Green | Products only |

`Library/index.json` lists every file with its counts.

## Where the numbers come from

Every product and program carries a `source` saying where its numbers came from, usually the product
label or the brand's feed chart. Label analyses are % by weight as printed (P as P2O5, K as K2O).

Programs marked **(estimated)** were not published by the brand. Their doses were worked out from the
ppm listed on a grower's comparison sheet. Check them against your own readings.

Custom Hydro prices are its public list prices on the date in `Tools/customhydro_listings.json`, and they
change. NuteLab keeps any price you've entered yourself.

## Rebuilding

The files are generated. Edit the scripts in `Tools/`, then run them in this order:

```
python3 Tools/make_customhydro_pack.py
python3 Tools/make_label_packs.py
python3 Tools/make_library_packs.py
```

Brand names belong to their owners. NuteLab is not affiliated with any brand listed here.

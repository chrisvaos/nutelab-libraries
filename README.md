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
| CropSalt | Veg A/B, Bloom A/B and Cake from the bag labels, with the soluble feed chart |
| House & Garden | The 3-part dry base (CalMag, Grow, Bloom Powder) with its 8-week chart, plus boosters and additives |
| Ambrosia Cropz, Rare Dankness | Dry bases from the labels, with the brand's feed chart |
| Botanicare, Brandt, Dyna-Gro, Dutch Master, Elite Nutrients, Europonic, Eurosolids, FoxFarm, Grow More, Haifa, Hydrodynamics, Hydroponic Research, ICL, Nectar of the Gods, Rock Nutrients, TPS Nutrients, Yara | Products from their labels and SDS sheets |
| Plant Life Co | Base salts, Cal-Mag, silica, finishers and micros from the labels on its product pages |
| PowerSi, Vital Garden Supply | Additives; analyses from retailer listings or grades only (see each product's source) |
| HortGrow | Published by HortGrow: Base, Build and Burst with the Light, Standard and Heavy weekly charts, charts by target EC, and the veg and bloom reference formulations |
| Mills Nutrients | Basis A and B from Mills' datasheets, with the Regular chart for tap and RO water (A+B only; the additives have no published analysis) |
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
python3 Tools/make_hortgrow_pack.py
python3 Tools/make_library_packs.py
```

## Terms

1. **Ownership.** Each library file belongs to its publisher. Listing a file here does not transfer it.
2. **Publishers.** By submitting a file you confirm you have the right to share its contents, and you
   allow NuteLab to host and distribute it free of charge. You can ask for it to be removed at any time.
3. **Growers.** You may download library files and use them in NuteLab for your own growing. You may not
   sell or republish them, or use them to suggest a brand endorses you.
4. **Files compiled by NuteLab.** Some files are compiled from public labels and feed charts. They are
   marked as such, are not checked or endorsed by the brand, and are corrected or removed on the brand's
   request.
5. **Trademarks.** Brand and product names belong to their owners. NuteLab is not affiliated with them.
6. **No warranty.** Always check values against the current product label.

To ask for a correction or removal, or with any question about these terms, write to
[nutelab@perfectink.org](mailto:nutelab@perfectink.org). The NuteLab app has its own
[license](https://nutelab.org/license/).

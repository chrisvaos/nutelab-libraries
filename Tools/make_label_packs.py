#!/usr/bin/env python3
"""Brand files transcribed from product labels (guaranteed analysis, density, label mixing rates).

Each product names the label it came from. Run: python3 Tools/make_label_packs.py (or make library)."""
import json,os,sys
O=os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Library")
D=""
def sub(i,name,src,liquid=False,density=None,kw="",**a):
    d={"id":i,"name":name,"analysis":{k:v for k,v in a.items()},"source":src,"liquid":liquid,"keywords":kw}
    if density: d["density"]=density
    return d
LB=8.345
packs={
"Cutting Edge Solutions":("cutting-edge-solutions","https://www.cuttingedgesolutions.com",[
 sub("louder-powder-grow-a","Louder Powder Grow A 15-0-0",D+"Louder Powder Grow A label, Oct 2024",NO3=14,NH4=1,Ca=14,Mg=1.9),
 sub("louder-powder-grow-b","Louder Powder Grow B 8-13-31",D+"Louder Powder Grow B label, Oct 2024",NO3=6.3,NH4=1.7,P2O5=13,K2O=31,Mg=0.7,S=4,B=0.05,Fe=0.2,Mn=0.13),
 sub("louder-powder-bloom-a","Louder Powder Bloom A 14-0-0",D+"Louder Powder Bloom A label, Oct 2024",NO3=13.2,NH4=0.8,Ca=14.4,Mg=2.26,Fe=0.1),
 sub("louder-powder-bloom-b","Louder Powder Bloom B 0-25-24",D+"Louder Powder Bloom B label, Oct 2024",P2O5=25,K2O=24,Mg=2.8,S=6,Fe=0.2,Mn=0.06,Mo=0.0015),
 sub("ascent-grow-sp","Ascent Grow SP 6-3-8",D+"Ascent Grow SP label, Mar 2025; N is organic (corn and soy), entered as NH4",NH4=6,P2O5=3,K2O=8,Ca=0.4,Mg=1.2,S=3.8,B=0.026,Cu=0.011,Fe=0.31,Mn=0.29,Mo=0.003,Zn=0.02),
 sub("ascent-bloom-sp","Ascent Bloom SP 5-4-9",D+"Ascent Bloom SP label, Mar 2025; N is organic (corn and soy), entered as NH4",NH4=5,P2O5=4,K2O=9,Ca=0.2,Mg=3.4,S=4.9,B=0.027,Cu=0.008,Fe=0.36,Mn=0.31,Mo=0.003,Zn=0.04),
 sub("cal-mag-amplified-sp","Cal-Mag Amplified SP 12-0-0",D+"Cal-Mag Amplified SP label, Aug 2024",NO3=11.09,NH4=0.91,Ca=9.42,Mg=4,S=4,Fe=0.05),
 sub("uncle-johns-blend-sp","Uncle John's Blend SP 4-0-27",D+"Uncle John's Blend SP label, Aug 2024; N from soy protein, entered as NH4",NH4=4,K2O=27,S=9.5,Fe=0.47,Mn=3.9,Zn=0.49),
 sub("sour-dee-sp","Sour Dee SP 0-0-24",D+"Sour Dee SP label, Aug 2024",K2O=24,S=8.5),
 sub("sugaree-sp","Sugaree SP 0-0-24",D+"Sugaree SP label, Aug 2024",K2O=24,S=8.5),
],[
 ("louder-powder-grow","Louder Powder Grow (label rate)",[("Grow",{"louder-powder-grow-a":4.54,"louder-powder-grow-b":4.54})]),
 ("louder-powder-bloom","Louder Powder Bloom (label rate)",[("Bloom",{"louder-powder-bloom-a":4.54,"louder-powder-bloom-b":4.54})]),
]),
"Rx Green":("rx-green","https://www.rxgreentechnologies.com",[
 sub("part-a-4-16-21","Rx Green Part A 4-16-21",D+"Part A 25 lb label v1.0",NO3=2.8,NH4=1.2,P2O5=16,K2O=21,Mg=7,S=11,B=0.14,Cu=0.06,Fe=0.4,Mn=0.05,Mo=0.008,Zn=0.06),
 sub("part-b-14-0-6","Rx Green Part B 14-0-6",D+"Part B 25 lb label v1.0",NO3=13.3,NH4=0.7,K2O=6,Ca=14.6,Mg=0.8),
 sub("pk-1-44-35","Rx Green PK 1-44-35",D+"PK 25 lb label v1.0",NO3=1,P2O5=44,K2O=35,S=1),
 sub("grow-a-2","Rx Green Grow A 2.0 4-0-2",D+"Grow A 2.0 label 9/30/24",True,10.1/LB,NO3=3.81,NH4=0.19,K2O=2,Ca=5.2,Mg=0.5),
 sub("grow-b-2","Rx Green Grow B 2.0 1-2-4",D+"Grow B 2.0 label 9/30/24",True,9.2/LB,NO3=1,P2O5=2,K2O=4,Mg=2.2,S=2,Mo=0.002),
 sub("bloom-a-2","Rx Green Bloom A 2.0 3-0-2",D+"Bloom A 2.0 label 9/30/24",True,9.4/LB,NO3=2.83,NH4=0.17,K2O=2,Ca=3,Mo=0.002),
 sub("bloom-b-2","Rx Green Bloom B 2.0 1-8-7",D+"Bloom B 2.0 label 9/30/24",True,9.9/LB,NO3=1,P2O5=8,K2O=7,Mg=1,S=1),
 sub("bulk-2","Rx Green Bulk 2.0 1-15-6",D+"Bulk 2.0 label 9/30/24",True,10.4/LB,NO3=0.87,NH4=0.13,P2O5=15,K2O=6,Ca=2.2),
 sub("e-plus-2","Rx Green E-Plus 2.0 3-0-1",D+"E-Plus 2.0 label 9/30/24",True,10.3/LB,NO3=2.76,NH4=0.24,K2O=1,Ca=4),
],[]),
"FloraFlex":("floraflex","https://floraflex.com",[
 sub("v1","FloraFlex V1 14-0-4",D+"FloraFlex V1 guaranteed analysis",NO3=13,NH4=1,K2O=4,Ca=15,Mo=0.001),
 sub("v2","FloraFlex V2 6-17-25",D+"FloraFlex V2 guaranteed analysis",NO3=4,NH4=2,P2O5=17,K2O=25,Mg=2,S=6),
 sub("b1","FloraFlex B1 14-0-22",D+"FloraFlex B1 guaranteed analysis",NO3=13,NH4=1,K2O=22,Ca=7,Mo=0.001),
 sub("b2","FloraFlex B2 0-28-18",D+"FloraFlex B2 guaranteed analysis",P2O5=28,K2O=18,Mg=7,S=11),
],[]),
"Key Grow Solutions":("key-grow-solutions","https://keygrowsolutions.com",[
 sub("blue-butterfly-6-4-5","Blue Butterfly 6-4-5",D+"Blue Butterfly 1 gal label 2021 V3 (density from its net weight, 10.06 lb/gal); urea and other N entered as NH4",True,10.06/LB,NH4=6,P2O5=4,K2O=5,B=0.075,Cu=0.15,Fe=0.2,Mn=0.75,Mo=0.001,Zn=0.75),
],[]),
"Mills Nutrients":("mills-nutrients","https://mills-nutrients.com",[
 sub("basis-a","Mills Basis A 3.5-0-1.3",D+"Mills Basis A product datasheet v2.0 (cdn.shopify.com PDS_-_Mills_-_Basis_A_-_EN_-_2.0.pdf); Ca from CaO 5.1% x 0.7147",True,1.14,NO3=3.2,NH4=0.3,K2O=1.3,Ca=3.645,Fe=0.042),
 sub("basis-b","Mills Basis B 0-4.3-3",D+"Mills Basis B product datasheet v2.0 (cdn.shopify.com PDS_-_Mills_-_Basis_B_-_EN_-_2.0.pdf); Mg from MgO 1.1% x 0.6030, S from SO3 2.2% x 0.4005",True,1.1,P2O5=4.3,K2O=3.0,Mg=0.663,S=0.881,B=0.0045,Cu=0.0025,Mn=0.02,Mo=0.001,Zn=0.01),
],[
 ("regular-tap","Mills Regular, tap water (Basis A+B only)",[(f"Week {i+1}",{"basis-a":v,"basis-b":v}) for i,v in enumerate([1,1,2,2.5,3.5,4,3.5,3.5,3,3,2])],
  "L","Mills Regular growth chart, tap water with EC 0.7 (mills-nutrients.com/growth-charts)",
  "Basis A and B only: Start-R, C4, Ultimate PK and Vitalize are left out because Mills publishes no analysis for them. The chart's weeks run from early growth to late bloom; check the chart for which weeks are growth and which are bloom. Target EC climbs from 1.3-1.5 to 2.6-2.8, then 1.8-2.0 in the last week. Add Vitalize first, then Basis A, then Basis B; pH 5.5-6.5."),
 ("regular-osmosis","Mills Regular, RO water (Basis A+B only)",[(f"Week {i+1}",{"basis-a":v,"basis-b":v}) for i,v in enumerate([2.5,2.5,4,4,5,5.5,5,5,4.5,4.5,3.5])],
  "L","Mills Regular growth chart, osmosis water with EC 0.0 (mills-nutrients.com/growth-charts)",
  "Basis A and B only: Start-R, C4, Ultimate PK and Vitalize are left out because Mills publishes no analysis for them. The chart's weeks run from early growth to late bloom; check the chart for which weeks are growth and which are bloom. Add Vitalize first, then Basis A, then Basis B; pH 5.5-6.5."),
]),
"CropSalt":("cropsalt","https://cropsalt.com",[
 sub("veg-a","CropSalt Veg A 3-7-16",D+"CropSalt Veg A bag label (cropsalt.com 5 lb set photo, Dec 2026)",NO3=2.7,NH4=0.3,P2O5=7,K2O=16,Mg=6,S=8,B=0.03,Fe=0.15,Mo=0.005),
 sub("veg-b","CropSalt Veg B 14-0-0",D+"CropSalt Veg B bag label (cropsalt.com 5 lb set photo, Dec 2026)",NO3=13.1,NH4=0.9,Ca=19),
 sub("bloom-a","CropSalt Bloom A 3-12-22",D+"CropSalt Bloom A bag label (cropsalt.com 5 lb set photo, Dec 2026)",NO3=2.7,NH4=0.3,P2O5=12,K2O=22,Mg=5,S=9,B=0.02,Fe=0.15,Mo=0.005),
 sub("bloom-b","CropSalt Bloom B 13-0-0",D+"CropSalt Bloom B bag label (cropsalt.com 5 lb set photo, Dec 2026)",NO3=12.1,NH4=0.9,Ca=18),
 sub("cake","CropSalt Cake 0-0-4",D+"CropSalt Cake bag label (cropsalt.com 5 lb set photo, Dec 2026); derived from potassium sulfate, only K2O is guaranteed",K2O=4),
],[
 ("soluble-feed-chart","CropSalt Soluble Feed Chart",
  [(f"Veg W{i}",{"veg-a":4.6,"veg-b":3.1}) for i in range(1,5)]
  +[(f"Flower W{i}",{"veg-a":4.6,"veg-b":3.1}) for i in range(1,4)]
  +[(f"Flower W{i}",{"bloom-a":5.1,"bloom-b":2.6}) for i in range(4,8)]
  +[(f"Flower W{i}",{"cake":3.0}) for i in range(8,10)],
  "gal","CropSalt soluble feed chart, grams per US gallon (cropsalt.com feed charts, Nov 2026)",
  "Dissolve A fully, then add B; never mix the dry powders. Veg longer than 4 weeks: repeat week 4. Flower longer than 9 weeks: keep Bloom A+B until the last 2.5 weeks, then Cake alone. CropSalt's coco chart targets EC 2.1-2.5 with RO water, pH about 6.2."),
]),
"PowerSi":("powersi","https://power.si",[
 sub("power-si-original","Power Si Original 1-3-1",D+"Guaranteed analysis from a retailer listing (provisiongardens.com), not the maker; density not published, 1.0 assumed. Urea N entered as NH4",True,1.0,NH4=1.0,P2O5=3,K2O=1,Mo=0.008,Si=2.21),
 sub("power-si-bloom","Power Si Bloom 1-2-0.5",D+"Power Si Bloom label (maintainer's label archive); 0.8% urea + 0.2% other N entered as NH4; density not published (SDS range 1.08-1.15), 1.0 assumed",True,1.0,NH4=1.0,P2O5=2,K2O=0.5,B=0.007,Zn=0.3,Si=0.66),
],[]),
"Vital Garden Supply":("vital-garden-supply","https://vitalgardensupply.com",[
 sub("vital-veg","Vital Veg 5-0-2",D+"Grade from vitalgardensupply.com; density 1.13 from its SDS. Organic N entered as NH4; no other nutrients guaranteed",True,1.13,NH4=5,K2O=2),
 sub("vital-bloom","Vital Bloom 2-5-1",D+"Grade from vitalgardensupply.com (fish hydrolysate, potassium sulfate, phosphoric acid); density not published, 1.0 assumed. Organic N entered as NH4",True,1.0,NH4=2,P2O5=5,K2O=1),
 sub("vital-fish-hydrolysate","Vital Fish Hydrolysate 2-4-0",D+"Grade from vitalgardensupply.com; density not published, 1.0 assumed. Organic N entered as NH4",True,1.0,NH4=2,P2O5=4),
 sub("vital-fish-powder","Vital Fish Powder 15-0-0.5",D+"Grade from vitalgardensupply.com (fish protein hydrolysate). Organic N entered as NH4",NH4=15,K2O=0.5),
 sub("vital-flower-powder","Vital Flower Powder 4-5-13",D+"Grade from vitalgardensupply.com (fish protein, sulfate of potash, bone meal). Organic N entered as NH4; Ca and S not guaranteed",NH4=4,P2O5=5,K2O=13),
 sub("vital-kelp","Vital Kelp 0.5-0-17",D+"Grade from vitalgardensupply.com (Ascophyllum nodosum, potassium hydroxide extractant). Organic N entered as NH4",NH4=0.5,K2O=17),
],[]),
"Plant Life Co":("plant-life-co","https://www.plantlifeco.com",[
 sub("ruby-grow","Ruby Grow 4-15-30",D+"Ruby Grow Plant Life Co label, plantlifeco.com product page (Dec 2026)",NO3=4,P2O5=15,K2O=30,Mg=4.9,S=8.85,B=0.05,Cu=0.02,Fe=0.25,Mn=0.04,Mo=0.01,Zn=0.03),
 sub("emerald-bloom","Emerald Bloom 1-15-30",D+"Emerald Bloom Plant Life Co label, plantlifeco.com product page (Dec 2026)",NO3=1,P2O5=15,K2O=30,Mg=4.87,S=9.98,B=0.05,Cu=0.02,Fe=0.25,Mn=0.04,Mo=0.01,Zn=0.03),
 sub("platinum-pro-grow","Platinum Pro Grow 18-8-16",D+"Platinum Pro Grow Plant Life Co label, plantlifeco.com product page (Dec 2026)",NO3=10.6,NH4=7.4,P2O5=8,K2O=16,Mg=2.7,S=3.55,B=0.15,Cu=0.02,Fe=0.2,Mn=0.11,Mo=0.005,Zn=0.07),
 sub("exotic-ag-grow","Exotic Ag Grow 4-16-32",D+"Exotic Ag Grow Plant Life Co label, plantlifeco.com product page (Dec 2026)",NO3=4,P2O5=16,K2O=32,Mg=4.2,S=8.47,B=0.03,Cu=0.02,Fe=0.2,Mn=0.04,Mo=0.01,Zn=0.03),
 sub("exotic-ag-bloom","Exotic Ag Bloom 0-16-34",D+"Exotic Ag Bloom Plant Life Co label, plantlifeco.com product page (Dec 2026)",P2O5=16,K2O=34,Mg=3.5,S=13.32,B=0.02,Cu=0.01,Fe=0.25,Mn=0.05,Mo=0.01,Zn=0.01),
 sub("jade-grow","Jade Grow 20-5-10",D+"Jade Grow Plant Life Co label, plantlifeco.com product page (Dec 2026)",NO3=12,NH4=8,P2O5=5,K2O=10,Mg=2.7,S=2.43,B=0.02,Cu=0.05,Fe=0.1,Mn=0.05,Mo=0.0005,Zn=0.05),
 sub("pearl-bloom","Pearl Bloom 5-20-25",D+"Pearl Bloom Plant Life Co label, plantlifeco.com product page (Dec 2026). The label's N sub-lines (6% nitrate, 4% ammoniacal) add to 10%, not the 5% total; split here 3% / 2% in that ratio. Confirm with Plant Life Co",NO3=3,NH4=2,P2O5=20,K2O=25,Mg=3.45,S=8.46,B=0.02,Cu=0.05,Fe=0.1,Mn=0.05,Mo=0.0005,Zn=0.05),
 sub("agate-grow","Agate Grow 30-5-15",D+"Agate Grow Plant Life Co label, plantlifeco.com product page (Dec 2026); outdoor fertilizer, urea N (27.86%) entered as NH4",NO3=2.14,NH4=27.86,P2O5=5,K2O=15,S=1.7,B=0.02,Cu=0.05,Fe=0.5,Mn=0.25,Zn=0.05),
 sub("sapphire-fe-cal-mag","Sapphire + Fe Cal Mag 5-0-0",D+"Sapphire + Fe Cal Mag Plant Life Co label, plantlifeco.com product page (Dec 2026); density 8.8 lb/gal",True,8.8/LB,NO3=5,Ca=4,Mg=2,Fe=0.15),
 sub("topaz-finale","Topaz Finale 0-0-0 (Calcium Thiosulfate)",D+"Topaz Finale Plant Life Co label, plantlifeco.com product page (Dec 2026); density 10.43 lb/gal",True,10.43/LB,Ca=6,S=10),
 sub("zircon-silica","Zircon Silica 2-0-10",D+"Zircon Silica Plant Life Co label, plantlifeco.com product page (Dec 2026); density 10.75 lb/gal. The label guarantees no silicon, so Si is left at 0",True,10.75/LB,NH4=2,K2O=10),
 sub("tanzanite-defend","Tanzanite Defend 0-0-27",D+"Tanzanite Defend Plant Life Co label, plantlifeco.com product page (Dec 2026); density 12.5 lb/gal. Phosphite: its P is not guaranteed and not counted",True,12.5/LB,K2O=27),
 sub("onyx-root-boost","Onyx Root Boost + 1-0-1",D+"Onyx Root Boost + Plant Life Co label, plantlifeco.com product page (Dec 2026); density 8.8 lb/gal; also 23% humic acids",True,8.8/LB,NH4=1,K2O=1,S=1),
 sub("diamond-burst","Diamond Burst 1-5-5",D+"Diamond Burst Plant Life Co label, plantlifeco.com product page (Dec 2026); density 10.4 lb/gal. Mn and Zn use the label totals (its chelate sub-lines disagree)",True,10.4/LB,NO3=0.5,NH4=0.5,P2O5=5,K2O=5,B=0.001,Cu=0.002,Fe=0.005,Mn=0.002,Zn=0.007),
 sub("crystal-finish","Crystal 2-0-0",D+"Crystal Plant Life Co label, plantlifeco.com product page (Dec 2026); density 9.0 lb/gal; N form not stated, entered as NH4; 61% glycine betaine",True,9.0/LB,NH4=2),
 sub("terra-trace","Terra Trace Micronutrient Super Mix",D+"Terra Trace Plant Life Co label, plantlifeco.com product page (Dec 2026); density 10.8 lb/gal; glucoheptonate chelates",True,10.8/LB,Mg=1,S=3.5,B=0.02,Cu=0.25,Fe=4,Mn=1,Mo=0.005,Zn=0.6),
 sub("tigers-eye-ph-down","Tiger's Eye pH Down (Sulfuric)",D+"Tiger's Eye pH Down Plant Life Co label, plantlifeco.com product page (Dec 2026); density 12.7 lb/gal",True,12.7/LB,S=16),
],[]),
"House & Garden":("house-and-garden","https://house-garden.us",[
 sub("calmag-powder","H&G CalMag Powder 12-0-0",D+"CalMag Powder House & Garden US label, house-garden.us product page (Dec 2026)",NO3=11.9,NH4=0.1,Ca=10,Mg=3),
 sub("grow-powder","H&G Grow Powder 2-12-28",D+"Grow Powder House & Garden US label, house-garden.us product page (Dec 2026)",NH4=2,P2O5=12,K2O=28,S=9,B=0.05,Cu=0.15,Fe=0.7,Mn=0.35,Mo=0.007,Zn=0.25),
 sub("bloom-powder","H&G Bloom Powder 1-18-32",D+"Bloom Powder House & Garden US label, house-garden.us product page (Dec 2026)",NH4=1,P2O5=18,K2O=32,S=8,B=0.05,Cu=0.15,Fe=0.5,Mn=0.25,Mo=0.0012,Zn=0.15),
 sub("magnesium-boost","H&G Magnesium Boost 5-0-0",D+"Magnesium Boost House & Garden US label, house-garden.us product page (Dec 2026); density not published, 1.0 assumed",True,1.0,NO3=5,Mg=5),
 sub("nitrogen-boost","H&G Nitrogen Boost 1.6-0-0",D+"Nitrogen Boost House & Garden US label, house-garden.us product page (Dec 2026); density not published, 1.0 assumed",True,1.0,NO3=0.56,NH4=1.04),
 sub("bud-xl","H&G Bud-XL 0.4-0-0.2",D+"Bud-XL House & Garden US label, house-garden.us product page (Dec 2026); density not published, 1.0 assumed",True,1.0,NO3=0.38,NH4=0.02,K2O=0.2),
 sub("multi-zen","H&G Multi Zen 0.2-0-0.7",D+"Multi Zen House & Garden US label, house-garden.us product page (Dec 2026); density not published, 1.0 assumed",True,1.0,NO3=0.18,NH4=0.02,K2O=0.7),
 sub("top-booster","H&G Top Booster 0-0.7-0.6",D+"Top Booster House & Garden US label, house-garden.us product page (Dec 2026); density not published, 1.0 assumed",True,1.0,P2O5=0.7,K2O=0.6),
 sub("amino-treatment","H&G Amino Treatment 1-0-4",D+"Amino Treatment House & Garden US label, house-garden.us product page (Dec 2026); density not published, 1.0 assumed; amino N entered as NH4",True,1.0,NH4=1,K2O=4),
 sub("drip-clean","H&G Drip Clean 0-0.18-0.6",D+"Drip Clean House & Garden US label, house-garden.us product page (Dec 2026); density not published, 1.0 assumed",True,1.0,P2O5=0.18,K2O=0.6),
],[
 ("dry-3-part-8-week","H&G 3-Part Dry Base, 8 weeks (RO water)",[('Cuttings/Seedlings', {'calmag-powder': 2.6, 'grow-powder': 1.4, 'drip-clean': 0.4}), ('Veg 1', {'calmag-powder': 4.5, 'grow-powder': 2.5, 'drip-clean': 0.4}), ('Veg 2', {'calmag-powder': 5.2, 'grow-powder': 2.7, 'drip-clean': 0.4}), ('Flower 1', {'calmag-powder': 4.4, 'bloom-powder': 3.5, 'drip-clean': 0.4}), ('Flower 2', {'calmag-powder': 5.0, 'bloom-powder': 3.9, 'drip-clean': 0.4}), ('Flower 3', {'calmag-powder': 5.4, 'bloom-powder': 4.5, 'drip-clean': 0.4}), ('Flower 4', {'calmag-powder': 6.1, 'bloom-powder': 4.9, 'drip-clean': 0.4, 'bud-xl': 3.8}), ('Flower 5', {'calmag-powder': 5.9, 'bloom-powder': 4.7, 'drip-clean': 0.4, 'bud-xl': 3.8}), ('Flower 6', {'calmag-powder': 5.0, 'bloom-powder': 4.0, 'drip-clean': 0.4, 'bud-xl': 3.8}), ('Flower 7', {'calmag-powder': 5.0, 'bloom-powder': 4.0, 'drip-clean': 0.4, 'bud-xl': 3.8}), ('Flower 8', {'calmag-powder': 5.0, 'bloom-powder': 4.0, 'drip-clean': 0.4, 'bud-xl': 3.8})],
  "gal","House & Garden 8 Week Dry 3-Part Base Feed Chart (house-garden.us, Sep 2025), RO water",
  "Grams of powder and mL of liquid per US gallon. EC targets 1.2 (cuttings), 2.0, 2.2, then flower 2.2, 2.5, 2.7, 3.0, 2.8, 2.4, 2.4, 2.4. Keep each powder in its own stock tank. Optional 3-5 day flush after week 8."),
]),
}
for brand,(pid,site,subs,progs) in packs.items():
    for s in subs:
        s["keywords"]=brand
        if "Sulfuric" in s["name"]: s["formula"]="H2SO4"
        if not s["liquid"]: s.pop("density",None)
    f={"format":"nutelab","version":1,"publisher":{"name":brand,"id":pid,"website":site},"substances":subs}
    if progs:
        f["programs"]=[]
        for i,n,st,*more in progs:
            per,src,notes=(more+[None,None,None])[:3]
            pr={"brand":brand,"id":i,"name":n,"per":per or "gal","products":sorted({k for _,d in st for k in d}),
                "source":src or "Label mixing rate (reservoir feeding)","stages":[{"name":a,"doses":d} for a,d in st]}
            if notes: pr["notes"]=notes
            f["programs"].append(pr)
    json.dump(f,open(os.path.join(O,brand+".nutelab"),"w"),indent=1,sort_keys=True,ensure_ascii=False)
    print(brand,len(subs),"products",len(progs),"programs")

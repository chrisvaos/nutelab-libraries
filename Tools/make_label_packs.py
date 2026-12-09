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
}
for brand,(pid,site,subs,progs) in packs.items():
    for s in subs:
        s["keywords"]=brand
        if not s["liquid"]: s.pop("density",None)
    f={"format":"nutelab","version":1,"publisher":{"name":brand,"id":pid,"website":site},"substances":subs}
    if progs:
        f["programs"]=[{"brand":brand,"id":i,"name":n,"per":"gal","products":sorted({k for _,d in st for k in d}),
          "source":"Label mixing rate (reservoir feeding)","stages":[{"name":a,"doses":d} for a,d in st]} for i,n,st in progs]
    json.dump(f,open(os.path.join(O,brand+".nutelab"),"w"),indent=1,sort_keys=True,ensure_ascii=False)
    print(brand,len(subs),"products",len(progs),"programs")

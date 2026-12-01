"""Membuat data.js untuk prototipe: teks soal persis dari spesifikasi dan statistik dari food.csv
memakai fungsi buatan sendiri pada notebook (sel 10)."""
import json, math, re
import pandas as pd

SPEC = "../Spesifikasi Tugas Besar IF2120 2026_2027 (Food).md"
NB = "../AAA_13524044.ipynb"

nb = json.load(open(NB))
code10 = "".join(nb["cells"][10]["source"])
ns = {"math": math, "pd": pd}
exec(code10.split("def frequency_table")[0], ns)

lines = open(SPEC).read().split("\n")

def clean(t):
    t = t.replace("\\_", "_").replace("\\>", ">").replace("\\!", "!").replace("\\", "")
    t = re.sub(r"\*+", "", t)
    t = t.replace("Soal 3 Jelaskan", "Soal 3. Jelaskan").replace("> 0 )", "> 0)")
    return re.sub(r"\s+", " ", t).strip()

def grab(start, count):
    out = []
    i = start
    while len(out) < count:
        m = re.match(r"^\s*\d+\.\s+(.*)", lines[i])
        if m and len(lines[i].strip()) > 40:
            out.append(clean(m.group(1)))
        i += 1
    return out

g_start = next(i for i, l in enumerate(lines) if "Kerjakan keempat soal" in l) + 1
general = grab(g_start, 4)
s5 = next(i for i, l in enumerate(lines) if "Soal 5: Hipotesis Satu Sampel" in l) + 1
s6 = next(i for i, l in enumerate(lines) if "Soal 6: Hipotesis Dua Sampel" in l) + 1
five = grab(s5, 4)
six = grab(s6, 4)

data = pd.read_csv("../food.csv")
cols = ["energy", "fat", "saturated_fat", "carbohydrates", "sugars", "fiber", "proteins", "salt", "additives_count", "nutrition_score"]
desc = []
for c in cols:
    x = data[c].tolist()
    desc.append({"col": c, "mean": ns["f_mean"](x), "median": ns["f_median"](x), "std": ns["f_std"](x),
                 "iqr": ns["f_iqr"](x), "skew": ns["f_skew"](x), "kurt": ns["f_kurt"](x)})

out = {"general": general, "five": five, "six": six, "desc": desc}
open("data.js", "w").write("window.DATA = " + json.dumps(out, ensure_ascii=False, indent=1) + ";\n")
for q in general + five + six:
    print("-", q[:110])
for d in desc:
    print(d["col"], round(d["mean"], 4), round(d["median"], 4), round(d["std"], 4), round(d["iqr"], 4), round(d["skew"], 4), round(d["kurt"], 4))

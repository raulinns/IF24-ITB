"""Efek ukuran dan selang kepercayaan 95% untuk setiap uji pada Nomor 5 dan 6.

Fungsi hitung ditulis sendiri. scipy.stats hanya dipakai untuk ppf (nilai kritis),
sama seperti pada notebook AAA_13524044.ipynb.
"""
import math
import pandas as pd
from scipy import stats

ALPHA = 0.05


def f_mean(x):
    return sum(x) / len(x)


def f_var(x):
    m = f_mean(x)
    total = 0
    for v in x:
        total += (v - m) ** 2
    return total / (len(x) - 1)


def f_std(x):
    return math.sqrt(f_var(x))


def cohen_d_one_sample(x, mu0):
    return (f_mean(x) - mu0) / f_std(x)


def ci_mean(x):
    n = len(x)
    margin = stats.t.ppf(1 - ALPHA / 2, n - 1) * f_std(x) / math.sqrt(n)
    return f_mean(x) - margin, f_mean(x) + margin


def cohen_h(p1, p2):
    return 2 * math.asin(math.sqrt(p1)) - 2 * math.asin(math.sqrt(p2))


def ci_proportion(successes, n):
    p = successes / n
    margin = stats.norm.ppf(1 - ALPHA / 2) * math.sqrt(p * (1 - p) / n)
    return p - margin, p + margin


def ci_std(x):
    n = len(x)
    df = n - 1
    lower = math.sqrt(df * f_var(x) / stats.chi2.ppf(1 - ALPHA / 2, df))
    upper = math.sqrt(df * f_var(x) / stats.chi2.ppf(ALPHA / 2, df))
    return lower, upper


def cohen_d_two_sample(x, y):
    sd_rata = math.sqrt((f_var(x) + f_var(y)) / 2)
    return (f_mean(x) - f_mean(y)) / sd_rata


def ci_mean_diff_welch(x, y):
    n1 = len(x)
    n2 = len(y)
    term1 = f_var(x) / n1
    term2 = f_var(y) / n2
    se = math.sqrt(term1 + term2)
    df = (term1 + term2) ** 2 / (term1 ** 2 / (n1 - 1) + term2 ** 2 / (n2 - 1))
    margin = stats.t.ppf(1 - ALPHA / 2, df) * se
    diff = f_mean(x) - f_mean(y)
    return diff - margin, diff + margin


def ci_diff_proportion(s1, n1, s2, n2):
    p1 = s1 / n1
    p2 = s2 / n2
    se = math.sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)
    margin = stats.norm.ppf(1 - ALPHA / 2) * se
    return (p1 - p2) - margin, (p1 - p2) + margin


def ci_variance_ratio(x, y):
    df1 = len(x) - 1
    df2 = len(y) - 1
    f_stat = f_var(x) / f_var(y)
    lower = f_stat / stats.f.ppf(1 - ALPHA / 2, df1, df2)
    upper = f_stat / stats.f.ppf(ALPHA / 2, df1, df2)
    return lower, upper


if __name__ == "__main__":
    data = pd.read_csv("food.csv")
    hasil = {}

    sugars = data["sugars"].tolist()
    hasil["5.1"] = {"efek": cohen_d_one_sample(sugars, 12.5), "ci": ci_mean(sugars)}

    salt = data["salt"].tolist()
    hasil["5.2"] = {"efek": cohen_d_one_sample(salt, 1), "ci": ci_mean(salt)}

    n = len(data)
    palm = int((data["palm_oil"] == "Yes").sum())
    hasil["5.3"] = {"efek": cohen_h(palm / n, 0.10), "ci": ci_proportion(palm, n)}

    sugary_fat = data[data["food_group"] == "Sugary snacks"]["fat"].tolist()
    hasil["5.4"] = {"efek": f_var(sugary_fat) / 144, "ci": ci_std(sugary_fat)}

    palm_yes = data[data["palm_oil"] == "Yes"]["nutrition_score"].tolist()
    palm_no = data[data["palm_oil"] == "No"]["nutrition_score"].tolist()
    hasil["6.1"] = {"efek": cohen_d_two_sample(palm_yes, palm_no), "ci": ci_mean_diff_welch(palm_yes, palm_no)}

    fish = data[data["food_group"] == "Fish meat eggs"]["nutrition_score"].tolist()
    dairy = data[data["food_group"] == "Milk and dairy products"]["nutrition_score"].tolist()
    hasil["6.2"] = {"efek": cohen_d_two_sample(fish, dairy), "ci": ci_mean_diff_welch(fish, dairy)}

    composite = data[data["food_group"] == "Composite foods"]["additives_count"]
    cereals = data[data["food_group"] == "Cereals and potatoes"]["additives_count"]
    s1 = int((composite > 0).sum())
    s2 = int((cereals > 0).sum())
    hasil["6.3"] = {
        "efek": cohen_h(s1 / len(composite), s2 / len(cereals)),
        "ci": ci_diff_proportion(s1, len(composite), s2, len(cereals)),
    }

    sugary = data[data["food_group"] == "Sugary snacks"]["fat"].tolist()
    salty = data[data["food_group"] == "Salty snacks"]["fat"].tolist()
    hasil["6.4"] = {"efek": f_var(sugary) / f_var(salty), "ci": ci_variance_ratio(sugary, salty)}

    for nomor, nilai in hasil.items():
        print(nomor, "efek =", round(nilai["efek"], 4), "CI95 =", round(nilai["ci"][0], 4), round(nilai["ci"][1], 4))

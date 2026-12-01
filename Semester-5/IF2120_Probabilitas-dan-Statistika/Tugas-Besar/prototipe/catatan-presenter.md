# Catatan presenter, Tugas Besar IF2120 (Kelompok AAA)
Pembicara: Narendra Dharma Wistara M. (13524044). Naskah dihitung pada 130 kata per menit.
Sel notebook dihitung dari atas, semua jenis sel, mulai dari 1.

## Slide 1  [0:00 sampai 0:12]
Selamat datang. Saya Narendra Dharma Wistara M., NIM 13524044, Kelompok AAA. Pada video ini saya menjelaskan analisis statistik deskriptif dan pengujian hipotesis pada dataset food.csv.
> Buka notebook AAA_13524044.ipynb di tab lain dan jalankan semua sel terlebih dahulu. Sel kode Nomor 5 dan 6 tidak menyimpan output di berkas, jadi output baru muncul setelah dijalankan.

## Slide 2  [0:12 sampai 0:43]
Saya mulai dari ringkasannya. Dari delapan uji pada alfa 0,05, enam menolak H nol dan dua tidak. Rata-rata gula dan skor gizi daging dibandingkan susu tidak berbeda. Rata-rata garam di bawah 1 gram, proporsi produk bersawit di bawah 10 persen, dan lemak camilan manis tidak seragam. Datanya 4.758 produk tanpa nilai kosong. Outlier saya pertahankan karena variasi alami, dan uji khi-kuadrat serta F memakai asumsi normal dari soal.

**Tunjukkan di notebook, Sel #7: memuat data dan data.info()**

```python
data = pd.read_csv(output)
data.info()
```

## Slide 3  [0:43 sampai 1:06]
Soal 1 meminta statistik deskriptif. Saya menghitung empat belas statistik dengan fungsi buatan sendiri, lalu mencocokkannya dengan pandas dan scipy, dan hasilnya sama. Pada sepuluh kolom numerik, rata-rata selalu di atas median. Garam paling miring, skewness 18,16 dan excess kurtosis 652,40, karena sedikit produk sangat asin menarik ekor kanan.

**Tunjukkan di notebook, Sel #11: fungsi buatan sendiri (tunjukkan f_mean sampai f_kurt)**

```python
NUMERICAL_COLS = ["energy", "fat", "saturated_fat", "carbohydrates", "sugars", "fiber", "proteins", "salt", "additives_count", "nutrition_score"]
CATEGORICAL_COLS = ["food_group", "nutri_score", "palm_oil"]

def f_mean(x):
  return sum(x) / len(x)

def f_median(x):
  s = sorted(x)
  n = len(s)
  m = n // 2

  median_x = s[m] if n % 2 else (s[m - 1] + s[m]) / 2
  return median_x

def f_mode(x):
  count = {}
  for v in x:
    count[v] = count.get(v, 0) + 1
  c_max = max(count.values())

  mode_x = []
  for v, c in count.items():
    if c == c_max:
      mode_x.append(v)

  return sorted(mode_x)

def f_var(x):
  x = list(x)
  m = f_mean(x)

  sigma_kuadrat = 0
  for v in x:
    sigma_kuadrat += (v - m) ** 2
  return sigma_kuadrat / (len(x) - 1)

# ... (lanjutan ada di notebook)
```

**Tunjukkan di notebook, Sel #12: tabel statistik deskriptif**

```python
def deskriptif(kolom):
  x = kolom.tolist()
  return {
    "mean": f_mean(x), "median": f_median(x), "modus": f_mode(x),
    "std": f_std(x), "var": f_var(x), "range": f_range(x),
    "min": min(x), "max": max(x),
    "Q1": f_quartile(x, 0.25), "Q2": f_quartile(x, 0.50), "Q3": f_quartile(x, 0.75),
    "IQR": f_iqr(x), "skewness": f_skew(x), "ex_kurtosis": f_kurt(x),
  }

hasil = {}
for c in NUMERICAL_COLS:
  hasil[c] = deskriptif(data[c])

tabel_desk = pd.DataFrame(hasil).T
display(tabel_desk.round(3))

for c in CATEGORICAL_COLS:
  print(f"\nKolom: {c}")
  display(frequency_table(data[c]).round(2))
```

**Tunjukkan di notebook, Sel #14: pembanding library**

```python
hasil_lib = {}
for c in NUMERICAL_COLS:
  hasil_lib[c] = {
      "mean": data[c].mean(),
      "median": data[c].median(),
      "modus": data[c].mode().tolist(),
      "std": data[c].std(),
      "var": data[c].var(),
      "range": data[c].max() - data[c].min(),
      "min": data[c].min(),
      "max": data[c].max(),
      "Q1": data[c].quantile(0.25),
      "Q2": data[c].quantile(0.50),
      "Q3": data[c].quantile(0.75),
# ... (lanjutan ada di notebook)
```

## Slide 4  [1:06 sampai 1:29]
Soal 2 meminta identifikasi outlier. Saya memakai aturan Tukey, yaitu pagar IQR. Outlier hanya ada di sisi atas, paling banyak pada lemak jenuh, 559 produk atau 11,75 persen, lalu gula 475 produk. Pemeriksaan kewajaran tidak menemukan nilai mustahil, jadi data tidak diubah, karena menghapusnya membuang produk sah dan menggeser rata-rata.

**Tunjukkan di notebook, Sel #17: tabel outlier dan box plot**

```python
# Perhitungan Outlier
def outlier_bound(x):
  q1 = f_quartile(x, 0.25)
  q3 = f_quartile(x, 0.75)
  iqr = q3 - q1

  lower_bound = q1 - 1.5 * iqr
  upper_bound = q3 + 1.5 * iqr

  return lower_bound, upper_bound

def count_outlier(x):
  lower_bound, upper_bound = outlier_bound(x)
  lower_outlier = 0
  upper_outlier = 0

  for v in x:
      if v < lower_bound:
          lower_outlier += 1
      elif v > upper_bound:
          upper_outlier += 1

  return lower_bound, upper_bound, lower_outlier, upper_outlier

baris = []
for c in NUMERICAL_COLS:
# ... (lanjutan ada di notebook)
```

## Slide 5  [1:29 sampai 1:53]
Soal 3 meminta histogram dan bar chart. Jumlah interval memakai aturan Sturges, yaitu empat belas. Interval pertama paling padat: lemak memuat 58,4 persen produk dan garam 98,5 persen. Pada nutrition score, interval tertinggi memuat 858 produk. Kategori terbanyak adalah Sugary snacks 816 produk, nutri-score A 1.161 produk, dan palm oil No 4.402 produk.

**Tunjukkan di notebook, Sel #20: histogram dan bar chart**

```python
n = len(data)
k = math.ceil(1 + math.log2(n))   # Sturges' rule

def get_bins(column, column_name):
  if column_name == "additives_count":
      return np.arange(-0.5, column.max() + 1.5, 1)   # one integer value per bin
  return k

def interval_table(column, column_name):
  freqs, edges = np.histogram(column, bins=get_bins(column, column_name))

  rows = []
  for j in range(len(freqs)):
      interval = f"[{edges[j]:.2f}, {edges[j + 1]:.2f})"
      percentage = freqs[j] / n * 100
      rows.append((interval, int(freqs[j]), percentage))

  table = pd.DataFrame(rows, columns=["interval", "frequency", "percentage (%)"])
  return table, freqs

# Table 1: range and top interval summary
summary_rows = []
interval_tables = {}
for col in NUMERICAL_COLS:
# ... (lanjutan ada di notebook)
```

## Slide 6  [1:53 sampai 2:11]
Soal 4 meminta bentuk distribusi. Sembilan dari sepuluh kolom miring ke kanan dengan satu puncak di interval pertama, dan tidak satu pun mendekati normal. Nutrition score simetris secara angka, skewness 0,29, tetapi memiliki dua puncak, jadi tetap tidak normal.

**Tunjukkan di notebook, Sel #23: analisis bentuk distribusi**

```python
def smooth(freqs):
  result = []
  for j in range(len(freqs)):
      start = max(0, j - 1)
      end = min(len(freqs), j + 2)
      total = 0
      for t in range(start, end):
          total += freqs[t]
      result.append(total / (end - start))
  return result

def count_peaks(freqs, threshold=0.10):
  smoothed = smooth(freqs)
  max_height = max(smoothed)
  peaks = 0
  for j in range(len(smoothed)):
      left = smoothed[j - 1] if j > 0 else 0
      right = smoothed[j + 1] if j < len(smoothed) - 1 else 0
      if smoothed[j] > left and smoothed[j] >= right and smoothed[j] >= threshold * max_height:
          peaks += 1
  return peaks

def empirical_rule(x, m):
  mean = f_mean(x)
# ... (lanjutan ada di notebook)
```

## Slide 7  [2:11 sampai 2:29]
Soal 5.1 menguji apakah rata-rata gula tidak sama dengan 12,5 gram. Variansi populasi tidak diketahui dan n besar, jadi saya memakai uji t dua arah. Statistik uji t sama dengan x-bar dikurangi mu nol, dibagi s per akar n.

**Tunjukkan di notebook, Sel #30: panggilan uji 5.1**

```python
sugars = data["sugars"].tolist()
result = one_sample_t_test(sugars, 12.5, "two-sided")

print(f"n = {result['n']}, mean = {result['mean']:.4f}, std = {result['std']:.4f}")
print(f"t = {result['stat']:.4f}, df = {result['df']}")
print(f"critical region: |t| > {result['critical']:.4f}")
print(f"p-value = {result['p_value']:.4f}")
print("Decision:", decision(result["p_value"]))
```

**Tunjukkan di notebook, Sel #27: fungsi one_sample_t_test**

```python
def one_sample_t_test(x, mu0, alternative):
    n = len(x)
    t_stat = (f_mean(x) - mu0) / (f_std(x) / math.sqrt(n))
    df = n - 1
    if alternative == "two-sided":
        p_value = 2 * stats.t.sf(abs(t_stat), df)
        critical = stats.t.ppf(1 - ALPHA / 2, df)
    elif alternative == "less":
        p_value = stats.t.cdf(t_stat, df)
        critical = stats.t.ppf(ALPHA, df)
    else:
        p_value = stats.t.sf(t_stat, df)
        critical = stats.t.ppf(1 - ALPHA, df)
    return {"n": n, "mean": f_mean(x), "std": f_std(x), "stat": t_stat,
            "df": df, "critical": critical, "p_value": p_value}
```

## Slide 8  [2:29 sampai 3:01]
Langkahnya: H nol mu sama dengan 12,5, H satu mu tidak sama dengan 12,5, alfa 0,05. Dengan derajat kebebasan 4757, tolak H nol jika nilai mutlak t di atas 1,9605. Rata-rata 12,4412 dan simpangan baku 17,3934 memberi t minus 0,2331 dengan nilai-P 0,8157. H nol tidak ditolak. Efek ukuran d minus 0,003, nyaris nol, dan selang 95 persen 11,95 sampai 12,94 memuat 12,5. Angka di buku saku masih dapat dipercaya.

**Tunjukkan di notebook, Sel #30: jalankan, lalu tunjukkan outputnya**

```python
sugars = data["sugars"].tolist()
result = one_sample_t_test(sugars, 12.5, "two-sided")

print(f"n = {result['n']}, mean = {result['mean']:.4f}, std = {result['std']:.4f}")
print(f"t = {result['stat']:.4f}, df = {result['df']}")
print(f"critical region: |t| > {result['critical']:.4f}")
print(f"p-value = {result['p_value']:.4f}")
print("Decision:", decision(result["p_value"]))
```

**Tunjukkan di notebook, Sel #32: pembanding library**

```python
print(stats.ttest_1samp(data["sugars"], 12.5))
```

## Slide 9  [3:01 sampai 3:13]
Soal 5.2 menguji apakah rata-rata garam kurang dari 1 gram. Ini uji t satu arah ekor kiri, sehingga nilai-P adalah peluang ekor kiri distribusi t.

**Tunjukkan di notebook, Sel #35: panggilan uji 5.2**

```python
salt = data["salt"].tolist()
result = one_sample_t_test(salt, 1, "less")

print(f"n = {result['n']}, mean = {result['mean']:.4f}, std = {result['std']:.4f}")
print(f"t = {result['stat']:.4f}, df = {result['df']}")
print(f"critical region: t < {result['critical']:.4f}")
print(f"p-value = {result['p_value']:.3e}")
print("Decision:", decision(result["p_value"]))
```

**Tunjukkan di notebook, Sel #27: fungsi one_sample_t_test**

```python
def one_sample_t_test(x, mu0, alternative):
    n = len(x)
    t_stat = (f_mean(x) - mu0) / (f_std(x) / math.sqrt(n))
    df = n - 1
    if alternative == "two-sided":
        p_value = 2 * stats.t.sf(abs(t_stat), df)
        critical = stats.t.ppf(1 - ALPHA / 2, df)
    elif alternative == "less":
        p_value = stats.t.cdf(t_stat, df)
        critical = stats.t.ppf(ALPHA, df)
    else:
        p_value = stats.t.sf(t_stat, df)
        critical = stats.t.ppf(1 - ALPHA, df)
    return {"n": n, "mean": f_mean(x), "std": f_std(x), "stat": t_stat,
            "df": df, "critical": critical, "p_value": p_value}
```

## Slide 10  [3:13 sampai 3:40]
H nol mu sama dengan 1, H satu mu kurang dari 1, alfa 0,05. Daerah kritis t di bawah minus 1,6452. Rata-rata 0,7013 dan simpangan baku 1,3555 memberi t minus 15,1979, dengan nilai-P sekitar 2,83 kali 10 pangkat minus 51. H nol ditolak. Efek ukuran d minus 0,22 tergolong kecil, selang 0,66 sampai 0,74. Target pemerintah Prancis terpenuhi.

**Tunjukkan di notebook, Sel #35: jalankan, lalu tunjukkan outputnya**

```python
salt = data["salt"].tolist()
result = one_sample_t_test(salt, 1, "less")

print(f"n = {result['n']}, mean = {result['mean']:.4f}, std = {result['std']:.4f}")
print(f"t = {result['stat']:.4f}, df = {result['df']}")
print(f"critical region: t < {result['critical']:.4f}")
print(f"p-value = {result['p_value']:.3e}")
print("Decision:", decision(result["p_value"]))
```

**Tunjukkan di notebook, Sel #37: pembanding library**

```python
print(stats.ttest_1samp(data["salt"], 1, alternative="less"))
```

## Slide 11  [3:40 sampai 3:56]
Soal 5.3 menguji apakah proporsi produk bersawit kurang dari 10 persen. Karena n kali p nol dan n kali q nol besar, saya memakai uji z proporsi ekor kiri, dan membandingkannya dengan uji binomial eksak.

**Tunjukkan di notebook, Sel #40: panggilan uji 5.3**

```python
n = len(data)
successes = int((data["palm_oil"] == "Yes").sum())
print(f"syarat pendekatan normal: n*p0 = {n * 0.10:.1f}, n*q0 = {n * 0.90:.1f}")

result = one_sample_proportion_test(successes, n, 0.10, "less")

print(f"successes = {successes}, n = {n}, p_hat = {result['p_hat']:.4f}")
print(f"z = {result['stat']:.4f}")
print(f"critical region: z < {result['critical']:.4f}")
print(f"p-value = {result['p_value']:.3e}")
print("Decision:", decision(result["p_value"]))
```

**Tunjukkan di notebook, Sel #27: fungsi one_sample_proportion_test**

```python
def one_sample_proportion_test(successes, n, p0, alternative):
    p_hat = successes / n
    z_stat = (p_hat - p0) / math.sqrt(p0 * (1 - p0) / n)
    if alternative == "two-sided":
        p_value = 2 * stats.norm.sf(abs(z_stat))
        critical = stats.norm.ppf(1 - ALPHA / 2)
    elif alternative == "less":
        p_value = stats.norm.cdf(z_stat)
        critical = stats.norm.ppf(ALPHA)
    else:
        p_value = stats.norm.sf(z_stat)
        critical = stats.norm.ppf(1 - ALPHA)
    return {"n": n, "successes": successes, "p_hat": p_hat, "stat": z_stat,
            "critical": critical, "p_value": p_value}
```

## Slide 12  [3:56 sampai 4:18]
H nol p sama dengan 0,10, H satu p kurang dari 0,10. Dari 4758 produk, 356 mengandung sawit, jadi p-topi 0,0748 dan z minus 5,7893, nilai-P 3,53 kali 10 pangkat minus 9. H nol ditolak. Cohen h minus 0,09 sangat kecil, selang 6,73 sampai 8,23 persen. Dugaan Bomori benar.

**Tunjukkan di notebook, Sel #40: jalankan, lalu tunjukkan outputnya**

```python
n = len(data)
successes = int((data["palm_oil"] == "Yes").sum())
print(f"syarat pendekatan normal: n*p0 = {n * 0.10:.1f}, n*q0 = {n * 0.90:.1f}")

result = one_sample_proportion_test(successes, n, 0.10, "less")

print(f"successes = {successes}, n = {n}, p_hat = {result['p_hat']:.4f}")
print(f"z = {result['stat']:.4f}")
print(f"critical region: z < {result['critical']:.4f}")
print(f"p-value = {result['p_value']:.3e}")
print("Decision:", decision(result["p_value"]))
```

**Tunjukkan di notebook, Sel #42: pembanding library**

```python
print(stats.binomtest(successes, n, 0.10, alternative="less"))
```

## Slide 13  [4:18 sampai 4:32]
Soal 5.4 menguji apakah simpangan baku lemak Sugary snacks lebih dari 12 gram. Saya ubah ke variansi, yaitu 144, lalu memakai uji khi-kuadrat ekor kanan dengan asumsi normal dari soal.

**Tunjukkan di notebook, Sel #45: panggilan uji 5.4**

```python
sugary_fat = data[data["food_group"] == "Sugary snacks"]["fat"].tolist()
result = chi_square_variance_test(sugary_fat, 12 ** 2, "greater")

print(f"n = {result['n']}, std = {result['std']:.4f}, var = {result['var']:.4f}")
print(f"chi2 = {result['stat']:.4f}, df = {result['df']}")
print(f"critical region: chi2 > {result['critical']:.4f}")
print(f"p-value = {result['p_value']:.4f}")
print("Decision:", decision(result["p_value"]))
```

**Tunjukkan di notebook, Sel #27: fungsi chi_square_variance_test**

```python
def chi_square_variance_test(x, sigma0_squared, alternative):
    n = len(x)
    df = n - 1
    chi_stat = df * f_var(x) / sigma0_squared
    if alternative == "two-sided":
        p_value = 2 * min(stats.chi2.cdf(chi_stat, df), stats.chi2.sf(chi_stat, df))
        critical = (stats.chi2.ppf(ALPHA / 2, df), stats.chi2.ppf(1 - ALPHA / 2, df))
    elif alternative == "less":
        p_value = stats.chi2.cdf(chi_stat, df)
        critical = stats.chi2.ppf(ALPHA, df)
    else:
        p_value = stats.chi2.sf(chi_stat, df)
        critical = stats.chi2.ppf(1 - ALPHA, df)
    return {"n": n, "std": f_std(x), "var": f_var(x), "stat": chi_stat,
            "df": df, "critical": critical, "p_value": p_value}
```

## Slide 14  [4:32 sampai 4:53]
H nol sigma kuadrat 144, H satu lebih dari 144. Dengan n 816 dan s kuadrat 160,2382, khi-kuadrat 906,9036 melampaui batas 882,5255, nilai-P 0,0135. H nol ditolak, simpangan baku 12,66 gram. Catatan: lemak miring ke kanan, jadi kesimpulan ini bergantung pada asumsi normal dari soal.

**Tunjukkan di notebook, Sel #45: jalankan, lalu tunjukkan outputnya**

```python
sugary_fat = data[data["food_group"] == "Sugary snacks"]["fat"].tolist()
result = chi_square_variance_test(sugary_fat, 12 ** 2, "greater")

print(f"n = {result['n']}, std = {result['std']:.4f}, var = {result['var']:.4f}")
print(f"chi2 = {result['stat']:.4f}, df = {result['df']}")
print(f"critical region: chi2 > {result['critical']:.4f}")
print(f"p-value = {result['p_value']:.4f}")
print("Decision:", decision(result["p_value"]))
```

**Tunjukkan di notebook, Catatan**

```python
# scipy.stats tidak menyediakan fungsi untuk uji ini, jadi tidak ada pembanding library.
```

## Slide 15  [4:53 sampai 5:08]
Soal 6.1 menguji apakah selisih rata-rata skor gizi produk bersawit dan tanpa sawit lebih dari 8 poin. Variansi tidak diasumsikan sama, jadi saya memakai uji t Welch dengan selisih nol sama dengan 8.

**Tunjukkan di notebook, Sel #49: panggilan uji 6.1**

```python
palm_yes = data[data["palm_oil"] == "Yes"]["nutrition_score"].tolist()
palm_no = data[data["palm_oil"] == "No"]["nutrition_score"].tolist()
result = welch_t_test(palm_yes, palm_no, 8, "greater")

print(f"n1 = {result['n1']}, mean1 = {result['mean1']:.4f}, var1 = {result['var1']:.4f}")
print(f"n2 = {result['n2']}, mean2 = {result['mean2']:.4f}, var2 = {result['var2']:.4f}")
print(f"difference = {result['diff']:.4f}")
print(f"t' = {result['stat']:.4f}, df = {result['df']:.2f}")
print(f"critical region: t' > {result['critical']:.4f}")
print(f"p-value = {result['p_value']:.3e}")
print("Decision:", decision(result["p_value"]))
```

**Tunjukkan di notebook, Sel #27: fungsi welch_t_test**

```python
def welch_t_test(x, y, d0, alternative):
    n1 = len(x)
    n2 = len(y)
    term1 = f_var(x) / n1
    term2 = f_var(y) / n2
    t_stat = (f_mean(x) - f_mean(y) - d0) / math.sqrt(term1 + term2)
    df = (term1 + term2) ** 2 / (term1 ** 2 / (n1 - 1) + term2 ** 2 / (n2 - 1))
    if alternative == "two-sided":
        p_value = 2 * stats.t.sf(abs(t_stat), df)
        critical = stats.t.ppf(1 - ALPHA / 2, df)
    elif alternative == "less":
        p_value = stats.t.cdf(t_stat, df)
        critical = stats.t.ppf(ALPHA, df)
    else:
        p_value = stats.t.sf(t_stat, df)
        critical = stats.t.ppf(1 - ALPHA, df)
    return {"n1": n1, "n2": n2, "mean1": f_mean(x), "mean2": f_mean(y),
            "diff": f_mean(x) - f_mean(y), "var1": f_var(x), "var2": f_var(y),
            "stat": t_stat, "df": df, "critical": critical, "p_value": p_value}
```

## Slide 16  [5:08 sampai 5:31]
H nol selisih 8, H satu selisih lebih dari 8. Rata-rata 15,1320 untuk produk bersawit dan 5,7631 untuk lainnya, selisih 9,3690. Statistik t aksen 3,4822 dengan derajat kebebasan 444,54 melampaui 1,6483, nilai-P 2,73 kali 10 pangkat minus 4. H nol ditolak. Efek d 1,20 besar, selang selisih 8,60 sampai 10,14.

**Tunjukkan di notebook, Sel #49: jalankan, lalu tunjukkan outputnya**

```python
palm_yes = data[data["palm_oil"] == "Yes"]["nutrition_score"].tolist()
palm_no = data[data["palm_oil"] == "No"]["nutrition_score"].tolist()
result = welch_t_test(palm_yes, palm_no, 8, "greater")

print(f"n1 = {result['n1']}, mean1 = {result['mean1']:.4f}, var1 = {result['var1']:.4f}")
print(f"n2 = {result['n2']}, mean2 = {result['mean2']:.4f}, var2 = {result['var2']:.4f}")
print(f"difference = {result['diff']:.4f}")
print(f"t' = {result['stat']:.4f}, df = {result['df']:.2f}")
print(f"critical region: t' > {result['critical']:.4f}")
print(f"p-value = {result['p_value']:.3e}")
print("Decision:", decision(result["p_value"]))
```

**Tunjukkan di notebook, Sel #51: pembanding library**

```python
# Sampel pertama digeser sebesar 8 agar H0 menjadi selisih = 0
shifted = np.array(palm_yes) - 8
print(stats.ttest_ind(shifted, palm_no, equal_var=False, alternative="greater"))
```

## Slide 17  [5:31 sampai 5:42]
Soal 6.2 membandingkan skor gizi Fish meat eggs dengan Milk and dairy products. Saya memakai uji t Welch dua arah dengan selisih nol.

**Tunjukkan di notebook, Sel #54: panggilan uji 6.2**

```python
fish = data[data["food_group"] == "Fish meat eggs"]["nutrition_score"].tolist()
dairy = data[data["food_group"] == "Milk and dairy products"]["nutrition_score"].tolist()
result = welch_t_test(fish, dairy, 0, "two-sided")

print(f"n1 = {result['n1']}, mean1 = {result['mean1']:.4f}, var1 = {result['var1']:.4f}")
print(f"n2 = {result['n2']}, mean2 = {result['mean2']:.4f}, var2 = {result['var2']:.4f}")
print(f"t' = {result['stat']:.4f}, df = {result['df']:.2f}")
print(f"critical region: |t'| > {result['critical']:.4f}")
print(f"p-value = {result['p_value']:.4f}")
print("Decision:", decision(result["p_value"]))
```

**Tunjukkan di notebook, Sel #27: fungsi welch_t_test**

```python
def welch_t_test(x, y, d0, alternative):
    n1 = len(x)
    n2 = len(y)
    term1 = f_var(x) / n1
    term2 = f_var(y) / n2
    t_stat = (f_mean(x) - f_mean(y) - d0) / math.sqrt(term1 + term2)
    df = (term1 + term2) ** 2 / (term1 ** 2 / (n1 - 1) + term2 ** 2 / (n2 - 1))
    if alternative == "two-sided":
        p_value = 2 * stats.t.sf(abs(t_stat), df)
        critical = stats.t.ppf(1 - ALPHA / 2, df)
    elif alternative == "less":
        p_value = stats.t.cdf(t_stat, df)
        critical = stats.t.ppf(ALPHA, df)
    else:
        p_value = stats.t.sf(t_stat, df)
        critical = stats.t.ppf(1 - ALPHA, df)
    return {"n1": n1, "n2": n2, "mean1": f_mean(x), "mean2": f_mean(y),
            "diff": f_mean(x) - f_mean(y), "var1": f_var(x), "var2": f_var(y),
            "stat": t_stat, "df": df, "critical": critical, "p_value": p_value}
```

## Slide 18  [5:42 sampai 6:01]
Rata-rata 7,2145 untuk ikan, daging, telur dan 7,0823 untuk susu. Statistik t aksen 0,2526, nilai-P 0,8007. H nol tidak ditolak. Efek d 0,02 nyaris nol dan selang selisih minus 0,90 sampai 1,16 memuat nol. Kedua lorong setara dari sisi skor gizi.

**Tunjukkan di notebook, Sel #54: jalankan, lalu tunjukkan outputnya**

```python
fish = data[data["food_group"] == "Fish meat eggs"]["nutrition_score"].tolist()
dairy = data[data["food_group"] == "Milk and dairy products"]["nutrition_score"].tolist()
result = welch_t_test(fish, dairy, 0, "two-sided")

print(f"n1 = {result['n1']}, mean1 = {result['mean1']:.4f}, var1 = {result['var1']:.4f}")
print(f"n2 = {result['n2']}, mean2 = {result['mean2']:.4f}, var2 = {result['var2']:.4f}")
print(f"t' = {result['stat']:.4f}, df = {result['df']:.2f}")
print(f"critical region: |t'| > {result['critical']:.4f}")
print(f"p-value = {result['p_value']:.4f}")
print("Decision:", decision(result["p_value"]))
```

**Tunjukkan di notebook, Sel #56: pembanding library**

```python
print(stats.ttest_ind(fish, dairy, equal_var=False))
```

## Slide 19  [6:01 sampai 6:13]
Soal 6.3 menguji apakah proporsi produk beraditif pada Composite foods lebih besar daripada Cereals and potatoes. Saya memakai uji z dua proporsi ekor kanan dengan proporsi gabungan.

**Tunjukkan di notebook, Sel #59: panggilan uji 6.3**

```python
composite = data[data["food_group"] == "Composite foods"]["additives_count"]
cereals = data[data["food_group"] == "Cereals and potatoes"]["additives_count"]

successes1 = int((composite > 0).sum())
successes2 = int((cereals > 0).sum())
n1 = len(composite)
n2 = len(cereals)

result = two_proportion_test(successes1, n1, successes2, n2, "greater")

print(f"p1 = {result['p1']:.4f} ({successes1}/{n1}), p2 = {result['p2']:.4f} ({successes2}/{n2})")
print(f"p pooled = {result['p_pooled']:.4f}")
print(f"z = {result['stat']:.4f}")
print(f"critical region: z > {result['critical']:.4f}")
print(f"p-value = {result['p_value']:.3e}")
print("Decision:", decision(result["p_value"]))
```

**Tunjukkan di notebook, Sel #27: fungsi two_proportion_test**

```python
def two_proportion_test(successes1, n1, successes2, n2, alternative):
    p1 = successes1 / n1
    p2 = successes2 / n2
    p_pooled = (successes1 + successes2) / (n1 + n2)
    z_stat = (p1 - p2) / math.sqrt(p_pooled * (1 - p_pooled) * (1 / n1 + 1 / n2))
    if alternative == "two-sided":
        p_value = 2 * stats.norm.sf(abs(z_stat))
        critical = stats.norm.ppf(1 - ALPHA / 2)
    elif alternative == "less":
        p_value = stats.norm.cdf(z_stat)
        critical = stats.norm.ppf(ALPHA)
    else:
        p_value = stats.norm.sf(z_stat)
        critical = stats.norm.ppf(1 - ALPHA)
    return {"p1": p1, "p2": p2, "p_pooled": p_pooled, "stat": z_stat,
            "critical": critical, "p_value": p_value}
```

## Slide 20  [6:13 sampai 6:34]
Proporsi Composite foods 419 dari 609, atau 68,80 persen, dan Cereals 303 dari 775, atau 39,10 persen, gabungan 0,5217. Statistik z 10,9813 dengan nilai-P 2,35 kali 10 pangkat minus 28. H nol ditolak. Cohen h 0,61 tergolong sedang, selang selisih 24,67 sampai 34,74 poin persen.

**Tunjukkan di notebook, Sel #59: jalankan, lalu tunjukkan outputnya**

```python
composite = data[data["food_group"] == "Composite foods"]["additives_count"]
cereals = data[data["food_group"] == "Cereals and potatoes"]["additives_count"]

successes1 = int((composite > 0).sum())
successes2 = int((cereals > 0).sum())
n1 = len(composite)
n2 = len(cereals)

result = two_proportion_test(successes1, n1, successes2, n2, "greater")

print(f"p1 = {result['p1']:.4f} ({successes1}/{n1}), p2 = {result['p2']:.4f} ({successes2}/{n2})")
print(f"p pooled = {result['p_pooled']:.4f}")
print(f"z = {result['stat']:.4f}")
print(f"critical region: z > {result['critical']:.4f}")
print(f"p-value = {result['p_value']:.3e}")
print("Decision:", decision(result["p_value"]))
```

**Tunjukkan di notebook, Catatan**

```python
# scipy.stats tidak menyediakan fungsi untuk uji ini, jadi tidak ada pembanding library.
```

## Slide 21  [6:34 sampai 6:45]
Soal 6.4 menguji apakah variansi lemak Sugary snacks sama dengan Salty snacks. Saya memakai uji F dua arah dengan asumsi normal dari soal.

**Tunjukkan di notebook, Sel #62: panggilan uji 6.4**

```python
sugary = data[data["food_group"] == "Sugary snacks"]["fat"].tolist()
salty = data[data["food_group"] == "Salty snacks"]["fat"].tolist()
result = f_variance_test(sugary, salty, "two-sided")
lower, upper = result["critical"]

print(f"var1 = {result['var1']:.4f}, var2 = {result['var2']:.4f}")
print(f"f = {result['stat']:.4f}, df = ({result['df1']}, {result['df2']})")
print(f"critical region: f < {lower:.4f} or f > {upper:.4f}")
print(f"p-value = {result['p_value']:.4f}")
print("Decision:", decision(result["p_value"]))
```

**Tunjukkan di notebook, Sel #27: fungsi f_variance_test**

```python
def f_variance_test(x, y, alternative):
    df1 = len(x) - 1
    df2 = len(y) - 1
    f_stat = f_var(x) / f_var(y)
    if alternative == "two-sided":
        p_value = 2 * min(stats.f.cdf(f_stat, df1, df2), stats.f.sf(f_stat, df1, df2))
        critical = (stats.f.ppf(ALPHA / 2, df1, df2), stats.f.ppf(1 - ALPHA / 2, df1, df2))
    elif alternative == "less":
        p_value = stats.f.cdf(f_stat, df1, df2)
        critical = stats.f.ppf(ALPHA, df1, df2)
    else:
        p_value = stats.f.sf(f_stat, df1, df2)
        critical = stats.f.ppf(1 - ALPHA, df1, df2)
    return {"var1": f_var(x), "var2": f_var(y), "stat": f_stat,
            "df1": df1, "df2": df2, "critical": critical, "p_value": min(p_value, 1)}
```

## Slide 22  [6:45 sampai 7:00]
Variansi Sugary snacks 160,2382 dan Salty snacks 208,2974, sehingga f 0,7693, di bawah batas 0,8139, nilai-P 0,0123. H nol ditolak. Rasio variansi 0,77 dengan selang 0,62 sampai 0,95. Lemak camilan manis lebih konsisten.

**Tunjukkan di notebook, Sel #62: jalankan, lalu tunjukkan outputnya**

```python
sugary = data[data["food_group"] == "Sugary snacks"]["fat"].tolist()
salty = data[data["food_group"] == "Salty snacks"]["fat"].tolist()
result = f_variance_test(sugary, salty, "two-sided")
lower, upper = result["critical"]

print(f"var1 = {result['var1']:.4f}, var2 = {result['var2']:.4f}")
print(f"f = {result['stat']:.4f}, df = ({result['df1']}, {result['df2']})")
print(f"critical region: f < {lower:.4f} or f > {upper:.4f}")
print(f"p-value = {result['p_value']:.4f}")
print("Decision:", decision(result["p_value"]))
```

**Tunjukkan di notebook, Catatan**

```python
# scipy.stats tidak menyediakan fungsi untuk uji ini, jadi tidak ada pembanding library.
```

## Slide 23  [7:00 sampai 7:26]
Kesimpulannya, rata-rata garam 0,70 gram dan proporsi sawit 7,48 persen, keduanya di bawah batas. Aditif jauh lebih sering pada makanan siap saji. Lemak camilan manis lebih konsisten, tetapi simpangan baku masih di atas 12 gram. Keterbatasannya, uji khi-kuadrat dan F bergantung pada asumsi normal, dan nilai-P kecil pada n besar belum berarti efek besar. Terima kasih.
> Tautan notebook dan video dicantumkan di notebook, sesuai spesifikasi.

---
Total: 966 kata, perkiraan 7:26.

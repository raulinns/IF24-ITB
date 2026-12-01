# Jawaban Latihan SVM & Pengukuran Kinerja Model

Metode penyelesaian mengikuti materi 12 (SVM) dan materi 13 (Pengukuran Kinerja Model). Pada materi 12 (slide 29–31), nilai $\alpha$ dan $b$ dicari dengan membentuk persamaan $y_i f(\vec{x}_i) = 1$ untuk setiap support vector, ditambah syarat $\sum_i \alpha_i y_i = 0$, dengan

$$f(\vec{x}) = \sum_{i=1}^{n_{sv}} \alpha_i y_i \, \vec{x}_i \cdot \vec{x} + b$$

---

## A. SVM

### Soal 1

Support vector: C $(2,2)$ dengan $y=-1$, E $(4,8)$ dengan $y=+1$, dan G $(7,3)$ dengan $y=+1$. Misalkan $\alpha_1, \alpha_2, \alpha_3$ berturut-turut adalah $\alpha_C, \alpha_E, \alpha_G$.

**Hasil kali dalam antar support vector**

| · | C | E | G |
|---|---|---|---|
| C | 8 | 24 | 20 |
| E | 24 | 80 | 52 |
| G | 20 | 52 | 58 |

#### a. Nilai $\alpha$

Setiap support vector berada tepat pada margin, sehingga $f(\vec{x}_i) = y_i$:

$$
\begin{aligned}
f(C) = -1 &: \; -8\alpha_1 + 24\alpha_2 + 20\alpha_3 + b = -1 &&(1)\\
f(E) = +1 &: \; -24\alpha_1 + 80\alpha_2 + 52\alpha_3 + b = 1 &&(2)\\
f(G) = +1 &: \; -20\alpha_1 + 52\alpha_2 + 58\alpha_3 + b = 1 &&(3)\\
\sum \alpha_i y_i = 0 &: \; -\alpha_1 + \alpha_2 + \alpha_3 = 0 &&(4)
\end{aligned}
$$

Dari (4): $\alpha_1 = \alpha_2 + \alpha_3$ ... (5). Substitusi (5) ke (1), (2), dan (3):

$$
\begin{aligned}
16\alpha_2 + 12\alpha_3 + b &= -1 &&(6)\\
56\alpha_2 + 28\alpha_3 + b &= 1 &&(7)\\
32\alpha_2 + 38\alpha_3 + b &= 1 &&(8)
\end{aligned}
$$

- (7) − (8): $24\alpha_2 - 10\alpha_3 = 0 \Rightarrow \alpha_3 = 2{,}4\,\alpha_2$
- (7) − (6): $40\alpha_2 + 16\alpha_3 = 2 \Rightarrow 40\alpha_2 + 38{,}4\alpha_2 = 2 \Rightarrow \alpha_2 = \dfrac{2}{78{,}4} = \dfrac{5}{196}$
- $\alpha_3 = 2{,}4 \cdot \dfrac{5}{196} = \dfrac{12}{196} = \dfrac{3}{49}$
- $\alpha_1 = \alpha_2 + \alpha_3 = \dfrac{17}{196}$

$$\boxed{\alpha_C = \tfrac{17}{196} \approx 0{,}0867,\quad \alpha_E = \tfrac{5}{196} \approx 0{,}0255,\quad \alpha_G = \tfrac{12}{196} = \tfrac{3}{49} \approx 0{,}0612}$$

Titik lain (A, B, D, F, H) bukan support vector sehingga $\alpha = 0$.

#### b. Nilai bias

Substitusi ke (6): $b = -1 - 16\cdot\frac{5}{196} - 12\cdot\frac{12}{196} = -1 - \frac{224}{196}$

$$\boxed{b = -\tfrac{15}{7} \approx -2{,}1429}$$

Verifikasi dengan (8): $32\cdot\frac{5}{196} + 38\cdot\frac{12}{196} - \frac{420}{196} = \frac{616 - 420}{196} = 1$ ✓

Sebagai tambahan, vektor bobot adalah

$$\vec{w} = \sum \alpha_i y_i \vec{x}_i = \tfrac{1}{196}\left[-17(2,2) + 5(4,8) + 12(7,3)\right] = \left(\tfrac{5}{14}, \tfrac{3}{14}\right)$$

dengan pemeriksaan $\vec{w}\cdot C + b = \frac{16}{14} - \frac{15}{7} = -1$ ✓. Persamaan bidang pemisah: $\frac{5}{14}x_1 + \frac{3}{14}x_2 - \frac{15}{7} = 0$, atau $5x_1 + 3x_2 = 30$.

#### c. Prediksi titik $(4,4)$

$$
f(4,4) = \alpha_1(-1)(C\cdot x) + \alpha_2(+1)(E\cdot x) + \alpha_3(+1)(G\cdot x) + b
$$

Dengan $C\cdot x = 16$, $E\cdot x = 48$, dan $G\cdot x = 40$:

$$f(4,4) = \tfrac{-17\cdot 16 + 5\cdot 48 + 12\cdot 40}{196} - \tfrac{15}{7} = \tfrac{448}{196} - \tfrac{420}{196} = \tfrac{28}{196} = \tfrac{1}{7} > 0$$

$$\boxed{\text{sign}(f(4,4)) = +1 \;\Rightarrow\; \text{kelas } +1}$$

---

### Soal 2

#### a. Multi-Class SVM (3 kelas: A, B, C)

Materi 12 (slide 50–52) menyatakan bahwa SVM biner digabungkan untuk persoalan multikelas.

**One-against-All (OvA)**

- **Jumlah model:** $k = 3$ model, yaitu $f_{A}$ (A vs {B,C}), $f_{B}$ (B vs {A,C}), dan $f_{C}$ (C vs {A,B}).
- **Pelatihan:** setiap model memakai **seluruh 7 data**. Data kelas yang sedang dipelajari diberi label $+1$, data kelas lainnya diberi label $-1$.
  - $f_A$: D1, D2 = $+1$; D3–D7 = $-1$
  - $f_B$: D3, D4 = $+1$; D1, D2, D5, D6, D7 = $-1$
  - $f_C$: D5, D6, D7 = $+1$; D1–D4 = $-1$
- **Prediksi data baru $\vec{x}$:** hitung ketiga $f_A(\vec{x}), f_B(\vec{x}), f_C(\vec{x})$. Pilih kelas dengan **nilai $f$ maksimum** (atau kelas dari satu-satunya model yang menghasilkan $+1$).

**One-against-One (OvO)**

- **Jumlah model:** $\frac{k(k-1)}{2} = \frac{3\cdot 2}{2} = 3$ model, yaitu $f_{AB}$, $f_{AC}$, dan $f_{BC}$.
- **Pelatihan:** setiap model hanya memakai **data dari dua kelas** terkait.
  - $f_{AB}$: D1, D2 (A) vs D3, D4 (B)
  - $f_{AC}$: D1, D2 (A) vs D5, D6, D7 (C)
  - $f_{BC}$: D3, D4 (B) vs D5, D6, D7 (C)
- **Prediksi data baru $\vec{x}$:** jalankan ketiga model, tiap model memberi satu suara bagi kelasnya, lalu pilih kelas dengan **suara terbanyak** (*max voting*).

Pada kasus 3 kelas, kedua metode sama-sama memerlukan 3 model. Perbedaannya, OvA melatih tiap model dengan seluruh data, sedangkan OvO melatih tiap model dengan sebagian data sehingga setiap pelatihan lebih ringan.

#### b. Macro F1-score dan Weighted F1-score

Target: A, A, B, B, C, C, C. Prediksi: B, A, B, B, A, B, C.

**Confusion matrix** (baris = target, kolom = prediksi)

| Target \ Prediksi | A | B | C |
|---|---|---|---|
| A | 1 (D2) | 1 (D1) | 0 |
| B | 0 | 2 (D3, D4) | 0 |
| C | 1 (D5) | 1 (D6) | 1 (D7) |

**Metrik per kelas** (one-vs-rest)

| Kelas | TP | FP | FN | Precision | Recall | F1 | Support |
|---|---|---|---|---|---|---|---|
| A | 1 | 1 | 1 | 1/2 | 1/2 | 0,5 | 2 |
| B | 2 | 2 | 0 | 2/4 = 1/2 | 1 | 2/3 ≈ 0,6667 | 2 |
| C | 1 | 0 | 2 | 1 | 1/3 | 1/2 = 0,5 | 3 |

Contoh: $F1_B = \dfrac{2\cdot 0{,}5 \cdot 1}{0{,}5 + 1} = \dfrac{2}{3}$ dan $F1_C = \dfrac{2\cdot 1\cdot \frac13}{1 + \frac13} = \dfrac{1}{2}$.

**Macro F1** (rata-rata sederhana):

$$\text{Macro F1} = \frac{0{,}5 + 0{,}6667 + 0{,}5}{3} = \frac{5}{9} \approx \boxed{0{,}5556}$$

**Weighted F1** (rata-rata berbobot support):

$$\text{Weighted F1} = \frac{2(0{,}5) + 2(0{,}6667) + 3(0{,}5)}{7} = \frac{3{,}8333}{7} = \frac{23}{42} \approx \boxed{0{,}5476}$$

---

## B. Pengukuran Kinerja Model

Untuk klasifikasi biner dengan probabilitas, ambang keputusan standar adalah **0,5**: prediksi $\geq 0{,}5$ menjadi kelas 1, selain itu kelas 0.

| Data | Target | Skor | Prediksi kelas (ambang 0,5) | Hasil |
|---|---|---|---|---|
| D1 | 1 | 0,8 | 1 | TP |
| D2 | 0 | 0,6 | 1 | FP |
| D3 | 1 | 0,4 | 0 | FN |
| D4 | 0 | 0,2 | 0 | TN |

### 1. Confusion matrix → **c**

| | Prediksi 1 | Prediksi 0 |
|---|---|---|
| Label 1 | 1 (TP) | 1 (FN) |
| Label 0 | 1 (FP) | 1 (TN) |

### 2. Akurasi → **b. 50%**

$$\text{Akurasi} = \frac{TP + TN}{\text{total}} = \frac{1 + 1}{4} = 50\%$$

### 3. F1 kelas positif → **b. 0,5**

$$\text{Precision} = \frac{TP}{TP + FP} = \frac{1}{2} = 0{,}5, \qquad \text{Recall} = \frac{TP}{TP + FN} = \frac{1}{2} = 0{,}5$$

$$F1 = \frac{2 \cdot 0{,}5 \cdot 0{,}5}{0{,}5 + 0{,}5} = 0{,}5$$

### 4. [Essay] ROC AUC

Jumlah positif $P = 2$ (D1, D3) dan jumlah negatif $N = 2$ (D2, D4). Pada setiap ambang $t$, data berskor $\geq t$ diprediksi positif. $TPR = TP/P$ dan $FPR = FP/N$.

| Ambang | Diprediksi positif | TP | FP | TPR | FPR |
|---|---|---|---|---|---|
| 0 | D1, D2, D3, D4 | 2 | 2 | 1 | 1 |
| 0,2 | D1, D2, D3, D4 | 2 | 2 | 1 | 1 |
| 0,4 | D1, D2, D3 | 2 | 1 | 1 | 0,5 |
| 0,6 | D1, D2 | 1 | 1 | 0,5 | 0,5 |
| 0,8 | D1 | 1 | 0 | 0,5 | 0 |
| 1,0 | (tidak ada) | 0 | 0 | 0 | 0 |

Titik kurva ROC (FPR, TPR) dari kiri ke kanan: $(0,0) \to (0;0{,}5) \to (0{,}5;0{,}5) \to (0{,}5;1) \to (1,1)$.

Luas di bawah kurva (metode trapesium, kurva berbentuk tangga):

| Segmen FPR | Lebar | Tinggi rata-rata TPR | Luas |
|---|---|---|---|
| 0 → 0 | 0 | – | 0 |
| 0 → 0,5 | 0,5 | 0,5 | 0,25 |
| 0,5 → 0,5 | 0 | – | 0 |
| 0,5 → 1 | 0,5 | 1 | 0,5 |

$$\boxed{AUC = 0{,}25 + 0{,}5 = 0{,}75}$$

Pemeriksaan silang: AUC sama dengan peluang skor positif lebih tinggi daripada skor negatif. Dari 4 pasangan (D1,D2), (D1,D4), (D3,D2), (D3,D4), pasangan yang benar urutannya adalah (D1,D2), (D1,D4), dan (D3,D4), yaitu $3/4 = 0{,}75$ ✓. Nilai ini lebih baik daripada tebakan acak (0,5).

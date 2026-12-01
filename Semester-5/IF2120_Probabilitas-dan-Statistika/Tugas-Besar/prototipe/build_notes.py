"""Membuat notes.js (untuk HTML) dan catatan-presenter.md.

Kode yang ditampilkan diambil persis dari notebook AAA_13524044.ipynb.
Durasi dihitung dari jumlah kata naskah pada 130 kata per menit.
"""
import json

NB = json.load(open("../AAA_13524044.ipynb"))
CELLS = ["".join(c["source"]) for c in NB["cells"]]
WPM = 130


def cell(idx, max_lines=None):
    src = CELLS[idx].rstrip("\n")
    lines = src.split("\n")
    if max_lines and len(lines) > max_lines:
        lines = lines[:max_lines] + ["# ... (lanjutan ada di notebook)"]
    return "\n".join(lines)


def func(name):
    src = CELLS[26]
    start = src.index("def " + name + "(")
    end = src.find("\n\ndef ", start)
    return src[start:end if end != -1 else len(src)].rstrip("\n")


def show(label, code):
    return {"label": label, "code": code}


def sel(idx):
    return "Sel #" + str(idx + 1)


N = {}

N[1] = dict(
    speech="Selamat datang. Saya Narendra Dharma Wistara M., NIM 13524044, Kelompok AAA. Pada video ini saya menjelaskan analisis statistik deskriptif dan pengujian hipotesis pada dataset food.csv.",
    shows=[],
    tip="Buka notebook AAA_13524044.ipynb di tab lain dan jalankan semua sel terlebih dahulu. Sel kode Nomor 5 dan 6 tidak menyimpan output di berkas, jadi output baru muncul setelah dijalankan.",
)
N[2] = dict(
    speech="Saya mulai dari ringkasannya. Dari delapan uji pada alfa 0,05, enam menolak H nol dan dua tidak. Rata-rata gula dan skor gizi daging dibandingkan susu tidak berbeda. Rata-rata garam di bawah 1 gram, proporsi produk bersawit di bawah 10 persen, dan lemak camilan manis tidak seragam. Datanya 4.758 produk tanpa nilai kosong. Outlier saya pertahankan karena variasi alami, dan uji khi-kuadrat serta F memakai asumsi normal dari soal.",
    shows=[show(sel(6) + ": memuat data dan data.info()", "data = pd.read_csv(output)\ndata.info()")],
)
N[3] = dict(
    speech="Soal 1 meminta statistik deskriptif. Saya menghitung empat belas statistik dengan fungsi buatan sendiri, lalu mencocokkannya dengan pandas dan scipy, dan hasilnya sama. Pada sepuluh kolom numerik, rata-rata selalu di atas median. Garam paling miring, skewness 18,16 dan excess kurtosis 652,40, karena sedikit produk sangat asin menarik ekor kanan.",
    shows=[show(sel(10) + ": fungsi buatan sendiri (tunjukkan f_mean sampai f_kurt)", cell(10, 36)),
           show(sel(11) + ": tabel statistik deskriptif", cell(11)),
           show(sel(13) + ": pembanding library", cell(13, 14))],
)
N[4] = dict(
    speech="Soal 2 meminta identifikasi outlier. Saya memakai aturan Tukey, yaitu pagar IQR. Outlier hanya ada di sisi atas, paling banyak pada lemak jenuh, 559 produk atau 11,75 persen, lalu gula 475 produk. Pemeriksaan kewajaran tidak menemukan nilai mustahil, jadi data tidak diubah, karena menghapusnya membuang produk sah dan menggeser rata-rata.",
    shows=[show(sel(16) + ": tabel outlier dan box plot", cell(16, 26))],
)
N[5] = dict(
    speech="Soal 3 meminta histogram dan bar chart. Jumlah interval memakai aturan Sturges, yaitu empat belas. Interval pertama paling padat: lemak memuat 58,4 persen produk dan garam 98,5 persen. Pada nutrition score, interval tertinggi memuat 858 produk. Kategori terbanyak adalah Sugary snacks 816 produk, nutri-score A 1.161 produk, dan palm oil No 4.402 produk.",
    shows=[show(sel(19) + ": histogram dan bar chart", cell(19, 24))],
)
N[6] = dict(
    speech="Soal 4 meminta bentuk distribusi. Sembilan dari sepuluh kolom miring ke kanan dengan satu puncak di interval pertama, dan tidak satu pun mendekati normal. Nutrition score simetris secara angka, skewness 0,29, tetapi memiliki dua puncak, jadi tetap tidak normal.",
    shows=[show(sel(22) + ": analisis bentuk distribusi", cell(22, 24))],
)

TESTS = [
    # (nomor, fungsi, sel panggil, sel library atau None)
    ("5.1", "one_sample_t_test", 29, 31),
    ("5.2", "one_sample_t_test", 34, 36),
    ("5.3", "one_sample_proportion_test", 39, 41),
    ("5.4", "chi_square_variance_test", 44, None),
    ("6.1", "welch_t_test", 48, 50),
    ("6.2", "welch_t_test", 53, 55),
    ("6.3", "two_proportion_test", 58, None),
    ("6.4", "f_variance_test", 61, None),
]

A_SPEECH = [
    "Soal 5.1 menguji apakah rata-rata gula tidak sama dengan 12,5 gram. Variansi populasi tidak diketahui dan n besar, jadi saya memakai uji t dua arah. Statistik uji t sama dengan x-bar dikurangi mu nol, dibagi s per akar n.",
    "Soal 5.2 menguji apakah rata-rata garam kurang dari 1 gram. Ini uji t satu arah ekor kiri, sehingga nilai-P adalah peluang ekor kiri distribusi t.",
    "Soal 5.3 menguji apakah proporsi produk bersawit kurang dari 10 persen. Karena n kali p nol dan n kali q nol besar, saya memakai uji z proporsi ekor kiri, dan membandingkannya dengan uji binomial eksak.",
    "Soal 5.4 menguji apakah simpangan baku lemak Sugary snacks lebih dari 12 gram. Saya ubah ke variansi, yaitu 144, lalu memakai uji khi-kuadrat ekor kanan dengan asumsi normal dari soal.",
    "Soal 6.1 menguji apakah selisih rata-rata skor gizi produk bersawit dan tanpa sawit lebih dari 8 poin. Variansi tidak diasumsikan sama, jadi saya memakai uji t Welch dengan selisih nol sama dengan 8.",
    "Soal 6.2 membandingkan skor gizi Fish meat eggs dengan Milk and dairy products. Saya memakai uji t Welch dua arah dengan selisih nol.",
    "Soal 6.3 menguji apakah proporsi produk beraditif pada Composite foods lebih besar daripada Cereals and potatoes. Saya memakai uji z dua proporsi ekor kanan dengan proporsi gabungan.",
    "Soal 6.4 menguji apakah variansi lemak Sugary snacks sama dengan Salty snacks. Saya memakai uji F dua arah dengan asumsi normal dari soal.",
]
B_SPEECH = [
    "Langkahnya: H nol mu sama dengan 12,5, H satu mu tidak sama dengan 12,5, alfa 0,05. Dengan derajat kebebasan 4757, tolak H nol jika nilai mutlak t di atas 1,9605. Rata-rata 12,4412 dan simpangan baku 17,3934 memberi t minus 0,2331 dengan nilai-P 0,8157. H nol tidak ditolak. Efek ukuran d minus 0,003, nyaris nol, dan selang 95 persen 11,95 sampai 12,94 memuat 12,5. Angka di buku saku masih dapat dipercaya.",
    "H nol mu sama dengan 1, H satu mu kurang dari 1, alfa 0,05. Daerah kritis t di bawah minus 1,6452. Rata-rata 0,7013 dan simpangan baku 1,3555 memberi t minus 15,1979, dengan nilai-P sekitar 2,83 kali 10 pangkat minus 51. H nol ditolak. Efek ukuran d minus 0,22 tergolong kecil, selang 0,66 sampai 0,74. Target pemerintah Prancis terpenuhi.",
    "H nol p sama dengan 0,10, H satu p kurang dari 0,10. Dari 4758 produk, 356 mengandung sawit, jadi p-topi 0,0748 dan z minus 5,7893, nilai-P 3,53 kali 10 pangkat minus 9. H nol ditolak. Cohen h minus 0,09 sangat kecil, selang 6,73 sampai 8,23 persen. Dugaan Bomori benar.",
    "H nol sigma kuadrat 144, H satu lebih dari 144. Dengan n 816 dan s kuadrat 160,2382, khi-kuadrat 906,9036 melampaui batas 882,5255, nilai-P 0,0135. H nol ditolak, simpangan baku 12,66 gram. Catatan: lemak miring ke kanan, jadi kesimpulan ini bergantung pada asumsi normal dari soal.",
    "H nol selisih 8, H satu selisih lebih dari 8. Rata-rata 15,1320 untuk produk bersawit dan 5,7631 untuk lainnya, selisih 9,3690. Statistik t aksen 3,4822 dengan derajat kebebasan 444,54 melampaui 1,6483, nilai-P 2,73 kali 10 pangkat minus 4. H nol ditolak. Efek d 1,20 besar, selang selisih 8,60 sampai 10,14.",
    "Rata-rata 7,2145 untuk ikan, daging, telur dan 7,0823 untuk susu. Statistik t aksen 0,2526, nilai-P 0,8007. H nol tidak ditolak. Efek d 0,02 nyaris nol dan selang selisih minus 0,90 sampai 1,16 memuat nol. Kedua lorong setara dari sisi skor gizi.",
    "Proporsi Composite foods 419 dari 609, atau 68,80 persen, dan Cereals 303 dari 775, atau 39,10 persen, gabungan 0,5217. Statistik z 10,9813 dengan nilai-P 2,35 kali 10 pangkat minus 28. H nol ditolak. Cohen h 0,61 tergolong sedang, selang selisih 24,67 sampai 34,74 poin persen.",
    "Variansi Sugary snacks 160,2382 dan Salty snacks 208,2974, sehingga f 0,7693, di bawah batas 0,8139, nilai-P 0,0123. H nol ditolak. Rasio variansi 0,77 dengan selang 0,62 sampai 0,95. Lemak camilan manis lebih konsisten.",
]

for i, (no, fn, call, lib) in enumerate(TESTS):
    shows_a = [show(sel(call) + ": panggilan uji " + no, cell(call)), show(sel(26) + ": fungsi " + fn, func(fn))]
    N[7 + 2 * i] = dict(speech=A_SPEECH[i], shows=shows_a)
    shows_b = [show(sel(call) + ": jalankan, lalu tunjukkan outputnya", cell(call))]
    if lib is not None:
        shows_b.append(show(sel(lib) + ": pembanding library", cell(lib)))
    else:
        shows_b.append(show("Catatan", "# scipy.stats tidak menyediakan fungsi untuk uji ini, jadi tidak ada pembanding library."))
    N[8 + 2 * i] = dict(speech=B_SPEECH[i], shows=shows_b)

N[23] = dict(
    speech="Kesimpulannya, rata-rata garam 0,70 gram dan proporsi sawit 7,48 persen, keduanya di bawah batas. Aditif jauh lebih sering pada makanan siap saji. Lemak camilan manis lebih konsisten, tetapi simpangan baku masih di atas 12 gram. Keterbatasannya, uji khi-kuadrat dan F bergantung pada asumsi normal, dan nilai-P kecil pada n besar belum berarti efek besar. Terima kasih.",
    shows=[],
    tip="Tautan notebook dan video dicantumkan di notebook, sesuai spesifikasi.",
)

# durasi
t = 0.0
out = []
md = ["# Catatan presenter, Tugas Besar IF2120 (Kelompok AAA)\n",
      "Pembicara: Narendra Dharma Wistara M. (13524044). Naskah dihitung pada %d kata per menit.\n" % WPM,
      "Sel notebook dihitung dari atas, semua jenis sel, mulai dari 1.\n"]
for n in range(1, 24):
    d = N[n]
    words = len(d["speech"].split())
    secs = words / WPM * 60
    t0, t1 = t, t + secs
    t = t1
    out.append({"n": n, "t0": round(t0), "t1": round(t1), "words": words, "speech": d["speech"], "shows": d["shows"], "tip": d.get("tip", "")})

def mmss(x):
    return "%d:%02d" % (x // 60, x % 60)

for o in out:
    md.append("\n## Slide %d  [%s sampai %s]\n" % (o["n"], mmss(o["t0"]), mmss(o["t1"])))
    md.append(o["speech"] + "\n")
    if o["tip"]:
        md.append("> " + o["tip"] + "\n")
    for sh in o["shows"]:
        md.append("\n**Tunjukkan di notebook, %s**\n\n```python\n%s\n```\n" % (sh["label"], sh["code"]))

total = out[-1]["t1"]
md.append("\n---\nTotal: %d kata, perkiraan %s.\n" % (sum(o["words"] for o in out), mmss(total)))
open("catatan-presenter.md", "w").write("".join(md))
open("notes.js", "w").write("window.NOTES = " + json.dumps(out, ensure_ascii=False) + ";\n")
print("kata", sum(o["words"] for o in out), "durasi", mmss(total))
for o in out:
    print(o["n"], o["words"], mmss(o["t0"]), mmss(o["t1"]))

window.DATA = {
 "general": [
  "Hitung statistik deskriptif untuk setiap kolom numerik, meliputi rata-rata (mean), median, modus, standar deviasi sampel, variansi sampel, rentang (range), minimum, maksimum, kuartil (Q1, Q2, Q3), IQR, skewness, dan excess kurtosis. Untuk setiap kolom kategorikal, tampilkan kategori beserta frekuensi dan persentasenya.",
  "Identifikasi outlier pada setiap kolom numerik dan buat visualisasinya menggunakan box plot. Jelaskan metode identifikasi, keputusan penanganan, dan alasannya. Gunakan data hasil penanganan untuk Soal 3–6. Jika data tidak diubah, gunakan data semula.",
  "Buat visualisasi histogram untuk setiap kolom numerik dan bar chart untuk setiap kolom kategorikal. Jelaskan rentang nilai dan interval dengan frekuensi tertinggi pada setiap histogram, serta kategori dengan frekuensi tertinggi pada setiap bar chart.",
  "Analisis bentuk distribusi setiap kolom numerik berdasarkan histogram pada Soal 3. Jelaskan apakah distribusinya simetris atau miring ke kiri/kanan, jumlah puncak yang tampak, dan apakah mendekati distribusi normal. Jelaskan alasan penilaian tersebut berdasarkan grafik dan hasil perhitungan yang relevan."
 ],
 "five": [
  "Di bagian rak majalah, Bomori menemukan buku saku Panduan Bertahan Hidup di Bumi yang menyebutkan bahwa produk kemasan di Bumi rata-rata mengandung 12,5 g gula per 100 g. Karena gula berlebih membuat antenanya berkedip tanpa henti, Bomori ingin memastikan kebenaran angka tersebut. Periksalah apakah rata-rata kandungan gula seluruh produk tidak sama dengan 12,5 g!",
  "Dokter dari Planet Lomura mengirim pesan bahwa kulit Bomori akan mulai mengeras jika rata-rata kandungan garam dalam makanannya mencapai 1 g per 100 g. Untungnya, pemerintah Prancis juga menargetkan rata-rata garam produk kemasan di bawah angka tersebut. Periksalah apakah rata-rata kandungan garam seluruh produk kurang dari 1 g!",
  "Di forum antargalaksi, beredar kabar bahwa 1 dari 10 produk di supermarket Bumi mengandung minyak sawit. Bomori menduga angka sebenarnya lebih kecil. Periksalah apakah proporsi produk yang mengandung minyak sawit kurang dari 10%!",
  "Bomori menemukan bahwa mesin cadangan pesawatnya bisa berjalan dengan lemak dari camilan manis, asalkan kadar lemaknya seragam. Label di rak camilan menyebutkan bahwa simpangan baku kadar lemak camilan manis hanya sekitar 12 g per 100 g. Dengan asumsi kadar lemak camilan manis berdistribusi normal, periksalah apakah simpangan baku kadar lemak pada produk Sugary snacks lebih dari 12 g!"
 ],
 "six": [
  "Forum antargalaksi juga menyebutkan bahwa produk dengan minyak sawit cenderung kurang sehat. Bomori menduga skor gizi produk dengan minyak sawit rata-rata lebih dari 8 poin lebih tinggi (lebih tidak sehat) daripada produk tanpa minyak sawit. Periksalah apakah selisih rata-rata skor gizi (nutrition_score) antara produk dengan minyak sawit dan tanpa minyak sawit lebih dari 8 poin!",
  "Untuk memulihkan kulit tangannya yang mengeras, Bomori membutuhkan protein hewani, tetapi ia bingung memilih antara lorong daging atau lorong susu. Periksalah apakah rata-rata skor gizi (nutrition_score) produk Fish meat eggs berbeda dengan produk Milk and dairy products!",
  "Setelah badannya menggelembung gara-gara sepotong pizza beku, Bomori curiga makanan siap saji lebih banyak mengandung bahan tambahan pangan. Periksalah apakah proporsi produk yang mengandung minimal satu bahan tambahan pangan (additives_count > 0) pada kelompok Composite foods lebih besar daripada kelompok Cereals and potatoes!",
  "Karena mesin cadangannya sangat rewel, Bomori ingin tahu jenis camilan mana yang kadar lemaknya lebih konsisten. Dengan asumsi kadar lemak kedua kelompok berdistribusi normal, periksalah apakah variansi kadar lemak produk Sugary snacks sama dengan variansi kadar lemak produk Salty snacks!"
 ],
 "desc": [
  {
   "col": "energy",
   "mean": 1049.888846153846,
   "median": 907.5,
   "std": 816.7276271820552,
   "iqr": 1331.75,
   "skew": 0.6862598240182551,
   "kurt": -0.13965372488952177
  },
  {
   "col": "fat",
   "mean": 11.78976647751156,
   "median": 4.3,
   "std": 17.513359413929773,
   "iqr": 16.2,
   "skew": 2.600934815995735,
   "kurt": 8.107342476069833
  },
  {
   "col": "saturated_fat",
   "mean": 4.32783368852459,
   "median": 1.1,
   "std": 8.078303229854319,
   "iqr": 4.9,
   "skew": 4.688688382909186,
   "kurt": 34.06022952835714
  },
  {
   "col": "carbohydrates",
   "mean": 28.34498026481715,
   "median": 14.5,
   "std": 27.07188799460481,
   "iqr": 49.475,
   "skew": 0.6491359467021843,
   "kurt": -1.0921021376468427
  },
  {
   "col": "sugars",
   "mean": 12.441214606977722,
   "median": 4.525,
   "std": 17.39342555766872,
   "iqr": 14.45,
   "skew": 2.066778466126022,
   "kurt": 4.235188831273865
  },
  {
   "col": "fiber",
   "mean": 2.5341221311475413,
   "median": 1.5,
   "std": 3.6416139149067632,
   "iqr": 3.1999999999999997,
   "skew": 5.22356652422316,
   "kurt": 58.881933323571246
  },
  {
   "col": "proteins",
   "mean": 6.62042288776797,
   "median": 5.4,
   "std": 6.793164238486872,
   "iqr": 8.1,
   "skew": 1.925890344443218,
   "kurt": 7.593239832478483
  },
  {
   "col": "salt",
   "mean": 0.7013477633627575,
   "median": 0.4,
   "std": 1.3554827629067117,
   "iqr": 0.97,
   "skew": 18.161747210433358,
   "kurt": 652.401789137375
  },
  {
   "col": "additives_count",
   "mean": 1.780580075662043,
   "median": 1.0,
   "std": 2.4045768495326465,
   "iqr": 3.0,
   "skew": 2.061093145215873,
   "kurt": 5.84727536072822
  },
  {
   "col": "nutrition_score",
   "mean": 6.4640605296343,
   "median": 5.0,
   "std": 8.775950788674217,
   "iqr": 13.0,
   "skew": 0.2905351659284332,
   "kurt": -0.8358077902731154
  }
 ]
};

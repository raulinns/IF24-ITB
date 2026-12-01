# Laporan Fase 3: pembuktian deck Tugas Besar IF2120

Deck: `prototipe/v4.html` (23 slide). Catatan presenter: `prototipe/catatan.html`. Semua angka di bawah dihitung dari berkas, bukan diperkirakan. Bagian "Tidak dapat diverifikasi" ada di akhir.

## 1. Cakupan rubrik

| Butir spesifikasi | Poin | Slide |
|---|---|---|
| Soal umum 1, statistik deskriptif | 30 (empat soal umum) | 3 |
| Soal umum 2, outlier dan box plot | | 4 |
| Soal umum 3, histogram dan bar chart | | 5 |
| Soal umum 4, bentuk distribusi | | 6 |
| Soal 5.1, rata-rata gula, satu sampel | 40 (delapan soal dataset) | 7 (soal), 8 (jawaban) |
| Soal 5.2, rata-rata garam | | 9, 10 |
| Soal 5.3, proporsi sawit | | 11, 12 |
| Soal 5.4, simpangan baku lemak | | 13, 14 |
| Soal 6.1, selisih skor gizi sawit | | 15, 16 |
| Soal 6.2, skor gizi ikan, daging, telur dan susu | | 17, 18 |
| Soal 6.3, proporsi aditif dua kelompok | | 19, 20 |
| Soal 6.4, variansi lemak dua kelompok | | 21, 22 |
| Enam langkah pada setiap uji (ketentuan 9) | | 8, 10, 12, 14, 16, 18, 20, 22 (8 dari 8) |
| Kualitas data, outlier, asumsi uji | | 2 |
| Ringkasan jawaban lebih dulu | | 2 |
| Pembanding library pada bagian terpisah | | notebook; disebut di slide 3 dan di catatan presenter |
| Video minimal 7 menit | 30 | perkiraan 7:26 (bagian 3) |
| Video menjelaskan soal umum dan khusus | | slide 3 sampai 22 |
| Video menampilkan wajah anggota kelompok | | tergantung rekaman; sampul memuat foto |
| Tautan video dicantumkan di notebook | | di notebook, bukan di slide |

Sampul (slide 1) berasal dari draf Anda di Google Slides.

## 2. Pemeriksaan angka

Metode: setiap angka pada slide 2 sampai 23 (sumber LaTeX dan teks) dibandingkan dengan sel notebook yang relevan untuk slide itu. Nilai dianggap cocok bila sama sampai pembulatan pada jumlah desimal yang tertulis. Efek ukuran dan selang kepercayaan dibandingkan dengan keluaran `efek_ukuran.py`.

Hasil: **361 angka unik per slide, 329 cocok (91,1%), 32 tidak cocok. Nol angka data yang tidak cocok.** Rincian 32 itu:

| Jenis | Jumlah | Keterangan |
|---|---|---|
| Nomor soal (5.1 sampai 6.4) | 8 | label baris tabel slide 2, bukan data |
| "95" | 8 | tingkat kepercayaan 95%, dari α = 0,05 |
| Tanda sumbu grafik selang | 15 | misalnya 0,6; 0,8; 12,5; 13; 10; 20; 30; 40 |
| Konstanta rumus | 1 | "−3" pada rumus excess kurtosis |

Sel notebook yang menjadi sumber:

| Slide | Sel (hitungan dari 1) |
|---|---|
| 3 | 12, 14, 24 |
| 4 | 17, 18 |
| 5 | 12, 20, 21 |
| 6 | 23, 24 |
| 7, 8 (5.1) | 29 sampai 33, 26, 27 |
| 9, 10 (5.2) | 34 sampai 38, 26, 27 |
| 11, 12 (5.3) | 39 sampai 43, 26, 27 |
| 13, 14 (5.4) | 44 sampai 46, 26, 27 |
| 15, 16 (6.1) | 48 sampai 52, 26, 27 |
| 17, 18 (6.2) | 53 sampai 57, 26, 27 |
| 19, 20 (6.3) | 58 sampai 60, 26, 27 |
| 21, 22 (6.4) | 61 sampai 63, 26, 27 |

Catatan:
- Sel kode Nomor 5 dan 6 pada berkas notebook tidak menyimpan output. Angka uji di slide cocok dengan sel markdown "Penyelesaian", bukan dengan output sel kode. Jalankan ulang notebook agar output tersimpan.
- Efek ukuran (d, h, rasio) dan selang 95% (24 nilai) tidak ada di notebook. Nilai itu dari `efek_ukuran.py`.
- Pencocokan memakai nilai dan pembulatan, jadi tidak membuktikan bahwa angka dipakai pada konteks yang benar. Konteksnya saya periksa terpisah dengan melihat slide 3, 7, 8, 12, 13, dan 26 saat pembuatan.

## 3. Estimasi waktu (130 kata per menit, dari catatan presenter)

| Bagian | Slide | Kata | Durasi |
|---|---|---|---|
| Pembuka dan ringkasan | 1 sampai 2 | 93 | 0:42 |
| Soal umum 1 sampai 4 | 3 sampai 6 | 191 | 1:28 |
| Soal 5.1 sampai 5.4 | 7 sampai 14 | 351 | 2:42 |
| Soal 6.1 sampai 6.4 | 15 sampai 22 | 275 | 2:06 |
| Penutup | 23 | 56 | 0:25 |
| **Total** | 23 | **966** | **7:26** |

Margin terhadap batas tujuh menit hanya 0:26. Waktu menjalankan dan menunjuk notebook tidak termasuk.

## 4. Daftar periksa terhadap referensi

Dari gambar referensi Ayamayaman dan deck referensi IMMt FTUI:

| Ciri | Hasil |
|---|---|
| Header: label kecil dan pernyataan tebal | 22 dari 22 slide isi |
| Footer tab dengan bagian aktif disorot | 22 dari 22 |
| Kotak berjudul bilah gradasi | 1 sampai 5 per slide (22 dari 22 punya minimal satu) |
| Panah langkah bernomor | 9 slide (8 jawaban uji dan penutup) |
| Pita kuning untuk jawaban | 20 dari 22 (tidak ada di slide 2 dan 23) |

Dari pola riset Fase 1:

| Ciri | Hasil |
|---|---|
| Judul aksi | 14 dari 22. Delapan slide soal uji memakai judul topik, misalnya "Uji rata-rata satu sampel" |
| Ringkasan jawaban lebih dulu | ada (slide 2) |
| Slide kualitas data, outlier, asumsi | ada (slide 2) |
| Enam langkah untuk tiap uji | 8 dari 8 |
| Tanpa pie chart | ya |
| Kata per slide badan | **median 91, minimum 65, maksimum 164. Melebihi target 40 kata dari brief Fase 1.** Masih dalam rentang deck referensi (IC-HTW sekitar 120 sampai 150, IMMt median 133) |
| Satu pesan per slide | tidak diukur; slide 3 sampai 6 menggabungkan soal, pendekatan, dan hasil |

## 5. Kontras dan ukuran font

Rasio kontras WCAG dihitung dari kode warna di `v4.html`. Ambang 4,5 untuk teks biasa, 3 untuk teks besar atau tebal.

| Pasangan warna | Rasio |
|---|---|
| Navy di putih | 14,64 |
| Navy di biru pucat | 13,58 |
| Abu-biru di putih | 6,48 |
| Abu-biru di biru pucat | 6,01 |
| Biru di putih (label header) | 6,74 |
| Putih di bilah judul (ujung navy, ujung biru) | 14,64; 6,74 |
| Kuning di navy | 8,18 |
| **Kuning di ujung biru panah langkah** | **3,77** |
| Navy di pita kuning (ujung gelap, terang) | 8,18; 10,45 |
| Footer: putih 92% di navy | 12,59 |
| **Footer: putih 92% di ujung biru terang** | **3,84** |
| Tab aktif: navy di putih | 14,64 |
| Label H₀ pada plot di putih | 5,73 |
| Kode: teks biasa, kuning, hijau, merah muda | 14,01; 9,02; 11,24; 9,46 |
| Kode: komentar | 5,13 |
| Sel tabel sorot: navy di kuning pucat | 10,66 |

Dua pasangan di bawah 4,5: angka kuning pada ujung biru panah (3,77) dan teks footer pada ujung biru terang (3,84). Keduanya teks tebal 24 sampai 34 px, jadi memenuhi ambang teks besar 3, tetapi tidak memenuhi 4,5. Perbaikan satu baris CSS: gelapkan ujung gradasi `#2F5D94` pada panah dan `#4A7FB5` pada footer. Belum saya terapkan.

Ukuran font terkecil (di kanvas 1920×1080, tanpa subskrip dan superskrip KaTeX): **19,9 px**, pada kode di slide 5. Teks terkecil berikutnya: 21 px (teks soal slide 3, 4, 6), 22 px (angka sumbu). Pada video 720p, 19,9 px setara sekitar 13 px.

## 6. Skrip uji lima detik (satu orang)

1. Pilih satu orang yang belum melihat deck. Siapkan slide 2, 3, 8, dan 13.
2. Katakan: "Saya tunjukkan satu slide lima detik. Lihat saja, lalu saya tanya."
3. Tampilkan slide selama lima detik penuh, lalu tutup layar.
4. Tanyakan, satu per satu, tanpa memberi petunjuk:
   - "Slide ini tentang apa?"
   - "Apa kesimpulan utamanya?"
   - "Apa satu hal yang paling kamu ingat?"
5. Catat jawaban apa adanya. Setelah itu tanyakan: "Bagian mana yang membingungkan?"
6. Tolok ukur: pada slide 8 dan 13, orang itu seharusnya menyebut keputusan uji (H₀ ditolak atau tidak) dan satu angka. Jika tidak, pita jawaban perlu lebih besar.
7. Ulangi pada slide kedua, catat jawabannya, dan ubah slide yang paling sering salah dipahami.

## 7. Tidak dapat diverifikasi, dan risiko yang perlu Anda tentukan

- **Ketentuan 10 (larangan LLM):** menurut Anda larangan itu sudah dicabut, jadi bukan lagi risiko. Saya tidak dapat memverifikasinya dari berkas spesifikasi yang saya miliki, yang masih memuat larangan itu.
- **Ketentuan 1: kelompok dua orang.** Anda mengerjakan sendiri, dan ketentuan 6 meminta wajah anggota kelompok tampil di video. Saya tidak dapat memverifikasi bagaimana asisten memperlakukan kelompok satu orang.
- **Tautan video** harus dicantumkan di notebook (ketentuan 7). Itu belum dapat saya periksa.
- **Referensi 1** (deck Google Slides yang Anda berikan) tidak dapat saya buka, jadi daftar periksa referensi hanya mencakup gambar Ayamayaman dan deck IMMt.
- **Uji lima detik** tidak dapat saya jalankan, karena butuh orang sungguhan.
- **Kata per slide** melebihi target 40 kata dari brief Fase 1. Itu saya pilih demi memuat soal persis, rumus, dan kode, dan belum saya persingkat.
- **Berkas lain di folder** (28 PNG lama di Drive dengan tautan publik, 28 slide gambar lama di Google Slides) belum dibersihkan.

## 8. Pemeriksaan catatan presenter terhadap notebook

- Angka: 130 angka unik pada naskah, 129 cocok dengan notebook atau `efek_ukuran.py`. Satu sisanya adalah "95 persen" (tingkat kepercayaan).
- Kode: 39 potongan kode di catatan. Sebanyak 35 diambil otomatis dari sel notebook dan semuanya ditemukan di notebook. Empat potongan berupa teks buatan saya: `data = pd.read_csv(output)` dan tiga catatan bahwa scipy tidak punya pembanding (uji 5.4, 6.3, 6.4).
- Jawaban: setiap soal terjawab di naskah. Delapan slide jawaban uji (8, 10, 12, 14, 16, 18, 20, 22) memuat keputusan uji (8 dari 8). Slide 3 sampai 6 memuat jawaban Soal 1 sampai 4.

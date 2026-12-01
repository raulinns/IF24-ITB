# Ujian Praktikum - UAS 2024/2025

Sumber: `Ujian Praktikum - UAS.pdf`

## Nomor 1 - Aplikasi Sketsa

Rian, seorang desainer digital, sedang merancang aplikasi sketsa versinya sendiri. Tujuannya adalah membuat aplikasi yang tidak hanya bisa menggambar, tetapi dapat disesuaikan dengan berbagai kebutuhannya jika diperlukan.

Setiap aksi yang dilakukan Rian, seperti menggambar bentuk atau menambahkan catatan, dicatat oleh aplikasi sebagai sebuah `Command`.

Dua perintah utama adalah:

1. `DrawShapeCommand`: Saat Rian menggambar sebuah objek.
2. `LogMessageCommand`: Saat Rian menambahkan catatan teks pada kanvasnya.

Selain itu, terdapat beberapa file lainnya yaitu:

1. `Command` sebagai antarmuka/interface untuk implementasi dari command.
2. `InvalidCommandException` untuk mengurus kesalahan program dengan kondisi tertentu.
3. `CommandProcessor` kelas utama untuk pemrosesan command.

Kumpulkan `CommandProcessor.java`, `DrawShapeCommand.java`, `InvalidCommandException.java`, dan `LogMessageCommand.java` dalam file `Command.zip`.

## Nomor 2 - Factory Pattern Shape

Di sebuah negeri perbentukan, terdapat sebuah pabrik. Dalam dunia ini, mereka hanya mengenal `CIRCLE`, `TRIANGLE`, dan `RECTANGLE`.

Menggunakan Factory Pattern, implementasikan `ShapeFactory.java`.

File-file yang ada di dalam zip adalah:

1. `Circle.java`
2. `Triangle.java`
3. `Rectangle.java`
4. `ShapeFactory.java`

Kumpulkan dalam `Answer.zip`.

## Nomor 3 - Average/Min/Max Paralel dengan Java Thread

### Deskripsi Singkat

Dengan memanfaatkan `Thread`, tugas perhitungan rata-rata (`mean`), pencarian nilai minimum, dan nilai maksimum dari elemen array dapat dibagi ke beberapa unit kerja agar dapat dieksekusi secara paralel. Hasil akhir kemudian akan diagregasikan dari setiap partial result yang dikerjakan oleh masing-masing thread.

### Spesifikasi Soal

Diberikan file `Main.java` berisi kerangka program dengan bagian `// TODO` yang belum diisi.

### Tugas Anda

Lengkapi dua bagian yang masih ber-TODO di `Main.java`:

1. Pada `main`
   - Implementasikan logika untuk membagi array `data` menjadi `T` segmen sesuai aturan pembagian yang diberikan dalam komentar.
   - Untuk setiap segmen, buat dan kelola eksekusi sebuah `SumMinMaxThread` agar dapat berjalan secara paralel.
   - Pastikan program menunggu hingga semua thread selesai sebelum melanjutkan ke proses agregasi hasil akhir.

2. Pada `SumMinMaxThread.run()`
   - Dalam metode `run()`, hitung `sum`, `min`, `max` dari segmen array yang ditugaskan kepada thread.
   - Simpan hasil perhitungan lokal ini ke dalam array `partialSum`, `partialMin`, dan `partialMax` pada indeks yang sesuai.

### Contoh Input

```text
8
1 2 3 4 5 6 7 8
3
```

### Contoh Output

```text
Minimum = 1
Maximum = 8
Mean    = 4.50
```

Kumpulkan file `Main.java` yang sudah menyelesaikan kedua TODO di atas.

## Nomor 4 - Reflection Calculator

### Deskripsi Singkat

Anda akan mengimplementasikan sebuah program yang memanfaatkan Java Reflection untuk memanggil metode dan memanipulasi field dari sebuah kelas `Calculator`. Tujuannya adalah untuk melakukan operasi aritmatika (penjumlahan, pengurangan, perkalian, pembagian) dan mengubah presisi pembagian secara dinamis menggunakan reflection.

### Spesifikasi Soal

Anda diberikan dua file Java:

1. `Calculator.java`: Kelas yang berisi logika operasi aritmatika.
2. `ReflectionCalculator.java`: Kerangka program yang akan Anda lengkapi untuk memanggil metode `Calculator` menggunakan reflection.

### Tugas Anda

Lengkapi `ReflectionCalculator.java`:

- Untuk `tc = 1` (penjumlahan): Gunakan reflection untuk memanggil metode `add` dari objek `Calculator`.
- Untuk `tc = 2` (pengurangan): Gunakan reflection untuk memanggil metode `subtract` dari objek `Calculator`.
- Untuk `tc = 3` (perkalian): Gunakan reflection untuk memanggil metode `multiply` dari objek `Calculator`.
- Untuk `tc = 4` (pembagian dengan presisi default): Gunakan reflection untuk memanggil metode `divide` dari objek `Calculator`.
- Untuk `tc = 5` (mengatur presisi menjadi 3): Gunakan reflection untuk mengubah nilai field `precision` di objek `Calculator` menjadi `3`, kemudian panggil kembali metode `divide` dengan reflection untuk menampilkan hasil dengan presisi yang baru.

### Contoh Input

```text
1
10 5
```

### Contoh Output

```text
add      (10, 5) = 15
```

Kumpulkan file `ReflectionCalculator.java` yang sudah menyelesaikan TODO di atas.

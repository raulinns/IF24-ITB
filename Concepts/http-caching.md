---
id: web.http-caching
type: concept
title: HTTP Caching
description: Penggunaan metadata response untuk menentukan penyimpanan dan validasi ulang resource.
topics:
  - HTTP
  - caching
  - performa web
contexts:
  - type: course
    id: IF3110
    title: Pengembangan Aplikasi Web
sources:
  - type: class_source
    path: Semester-5/IF3110_Pengembangan-Aplikasi-Web/Materi/02-HTTP-Protocol.pdf
    location: slide 28--31
  - type: derived_note
    path: Semester-5/IF3110_Pengembangan-Aplikasi-Web/Catatan/UTS/section/http-protocol.tex
    location: Caching
---

# HTTP Caching

Browser menggunakan header response untuk menentukan apakah resource dapat dipakai ulang. Cache-Control mengatur kebijakan seperti public, private, no-cache, no-store, dan max-age. ETag mengidentifikasi versi resource, Expires menentukan waktu kedaluwarsa, dan Last-Modified menyatakan waktu perubahan terakhir.

no-cache masih mengizinkan penyimpanan tetapi membutuhkan validasi sebelum reuse; no-store melarang cache menyimpan response. Caching meningkatkan performa, tetapi kebijakan harus mempertimbangkan sensitivitas data dan kesegaran resource.

Traceability: konsep ini diringkas dari sumber kelas dan section UTS yang tercantum pada frontmatter.

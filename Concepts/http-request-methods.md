---
id: web.http-request-methods
type: concept
title: HTTP Request Methods
description: Method HTTP yang menyatakan maksud operasi client terhadap resource.
topics:
  - HTTP
  - REST
  - web API
contexts:
  - type: course
    id: IF3110
    title: Pengembangan Aplikasi Web
sources:
  - type: class_source
    path: Semester-5/IF3110_Pengembangan-Aplikasi-Web/Materi/02-HTTP-Protocol.pdf
    location: slide 7, 13--20
  - type: derived_note
    path: Semester-5/IF3110_Pengembangan-Aplikasi-Web/Catatan/UTS/section/http-protocol.tex
    location: Methods dan Semantik
---

# HTTP Request Methods

GET mengambil resource dan biasanya membawa parameter di query string. POST mengirim data dalam body untuk diproses resource tertentu. HEAD meminta metadata tanpa body response. PUT menyimpan atau memperbarui resource pada URI, DELETE menghapus resource, dan PATCH mengubah sebagian resource.

OPTIONS meminta daftar method yang didukung, TRACE mengembalikan request yang diterima server, CONNECT membuat tunnel TCP, dan QUERY menyerupai GET tetapi membawa body. Safe berarti tidak dimaksudkan mengubah resource; idempotent berarti pengulangan memiliki efek akhir yang sama; cacheable berarti response dapat digunakan ulang sesuai aturan cache.

Traceability: konsep ini diringkas dari sumber kelas dan section UTS yang tercantum pada frontmatter.

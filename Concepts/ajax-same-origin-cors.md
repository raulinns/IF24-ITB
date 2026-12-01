---
id: web.ajax-same-origin-cors
type: concept
title: Same-Origin Policy dan CORS
description: Batasan browser terhadap request lintas origin dan mekanisme server untuk mengizinkan akses tertentu.
topics:
  - AJAX
  - keamanan web
  - CORS
contexts:
  - type: course
    id: IF3110
    title: Pengembangan Aplikasi Web
sources:
  - type: class_source
    path: Semester-5/IF3110_Pengembangan-Aplikasi-Web/Materi/05-AJAX.pdf
    location: slide 8
  - type: derived_note
    path: Semester-5/IF3110_Pengembangan-Aplikasi-Web/Catatan/UTS/section/ajax.tex
    location: Same-Origin Policy dan CORS
---

# Same-Origin Policy dan CORS

Browser membatasi request lintas origin melalui same-origin policy. Origin ditentukan oleh scheme, domain, dan port. Resource dari origin berbeda memerlukan izin server melalui CORS, misalnya response `Access-Control-Allow-Origin`.

CORS adalah konfigurasi server, bukan cara client melewati keamanan. Origin, method, dan header yang diizinkan harus dibatasi sesuai kebutuhan. Menggunakan wildcard atau menonaktifkan pemeriksaan browser bukan solusi keamanan production.

Traceability: sumber kelas dan section catatan tercantum pada frontmatter.

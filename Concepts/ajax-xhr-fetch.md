---
id: web.ajax-xhr-fetch
type: concept
title: AJAX, XMLHttpRequest, dan Fetch
description: Teknik request asynchronous dari browser untuk memperbarui DOM tanpa reload halaman penuh.
topics:
  - AJAX
  - XMLHttpRequest
  - Fetch API
  - asynchronous programming
contexts:
  - type: course
    id: IF3110
    title: Pengembangan Aplikasi Web
sources:
  - type: class_source
    path: Semester-5/IF3110_Pengembangan-Aplikasi-Web/Materi/05-AJAX.pdf
    location: slide 2--20
  - type: derived_note
    path: Semester-5/IF3110_Pengembangan-Aplikasi-Web/Catatan/UTS/section/ajax.tex
    location: Konsep AJAX; XMLHttpRequest; Fetch API
---

# AJAX, XMLHttpRequest, dan Fetch

AJAX menggabungkan JavaScript, HTML DOM, dan API network untuk meminta atau mengirim data tanpa reload penuh. XMLHttpRequest menyediakan `open`, `send`, `abort`, header access, `readyState`, `status`, `responseText`, dan `responseXML`.

Fetch API adalah alternatif modern berbasis Promise. Keduanya tetap harus memeriksa status response, menangani error, dan memperbarui target DOM secara aman. Request asynchronous tidak memblokir UI, sedangkan synchronous XHR tidak direkomendasikan.

Traceability: sumber kelas dan section catatan tercantum pada frontmatter.

---
id: web.php-data-and-state
type: concept
title: PHP Data dan State Web
description: Tipe data, input/output, cookie, session, dan data access dalam PHP server-side.
topics:
  - PHP
  - server-side scripting
  - session
contexts:
  - type: course
    id: IF3110
    title: Pengembangan Aplikasi Web
sources:
  - type: class_source
    path: Semester-5/IF3110_Pengembangan-Aplikasi-Web/Materi/06-Server-Side-Scripting.pdf
    location: slide 29--69
  - type: derived_note
    path: Semester-5/IF3110_Pengembangan-Aplikasi-Web/Catatan/UTS/section/server-side-scripting.tex
    location: PHP sebagai Server-Side Language; Object, Resource, NULL, dan Input/Output
---

# PHP Data dan State Web

PHP memiliki scalar, compound, special, dan pseudo-types; array-nya adalah ordered map yang dapat menjadi list atau associative map. PHP memakai type juggling sehingga tipe variabel ditentukan konteks penggunaan.

Input server dapat berasal dari `$_GET`, `$_POST`, `$_FILES`, cookie, session, file, dan database. Output dapat berupa HTML, image, file, cookie/session update, database result, JSON, atau XML. Cookie dan session menyimpan state yang harus dikelola bersama authentication, authorization, validasi, dan keamanan.

Traceability: sumber kelas dan section catatan tercantum pada frontmatter.

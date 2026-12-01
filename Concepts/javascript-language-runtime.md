---
id: web.javascript-language-runtime
type: concept
title: JavaScript Language dan Runtime
description: Bahasa JavaScript yang dynamic serta lingkungan engine dan runtime browser.
topics:
  - JavaScript
  - ECMAScript
  - runtime
contexts:
  - type: course
    id: IF3110
    title: Pengembangan Aplikasi Web
sources:
  - type: class_source
    path: Semester-5/IF3110_Pengembangan-Aplikasi-Web/Materi/04-JavaScript.pdf
    location: slide 2--27
  - type: derived_note
    path: Semester-5/IF3110_Pengembangan-Aplikasi-Web/Catatan/UTS/section/javascript.tex
    location: Karakteristik dan Lingkungan Eksekusi; Variabel, Scope, Tipe, dan Coercion
---

# JavaScript Language dan Runtime

JavaScript adalah implementasi ECMAScript dengan dynamic typing, object sebagai container, function sebagai first-class value, closure, dan prototype-based object model. JavaScript dapat berjalan di browser melalui engine seperti V8 dan di server melalui Node.js.

`var`, `let`, dan `const` memengaruhi scope serta reassignment. Dynamic typing memungkinkan coercion otomatis; perbandingan strict `===` dan `!==` menghindari coercion implisit. `null` dan `undefined` berbeda, sedangkan nilai falsy mencakup `0`, `false`, `null`, `undefined`, string kosong, dan `NaN`.

Traceability: sumber kelas dan section catatan tercantum pada frontmatter.

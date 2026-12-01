---
id: web.css-cascade-specificity
type: concept
title: CSS Cascade dan Specificity
description: Mekanisme browser untuk menyelesaikan konflik ketika beberapa aturan CSS memilih elemen yang sama.
topics:
  - CSS
  - cascade
  - specificity
contexts:
  - type: course
    id: IF3110
    title: Pengembangan Aplikasi Web
sources:
  - type: class_source
    path: Semester-5/IF3110_Pengembangan-Aplikasi-Web/Materi/03-HTML-CSS.pdf
    location: slide 16--31
  - type: derived_note
    path: Semester-5/IF3110_Pengembangan-Aplikasi-Web/Catatan/UTS/section/html-css.tex
    location: CSS dan DOM; Selector, Specificity, dan Combinator
---

# CSS Cascade dan Specificity

CSS menghubungkan aturan presentasi dengan node DOM. Jika beberapa ruleset berlaku pada elemen yang sama, cascade menyelesaikan konflik melalui urutan kemunculan, specificity, origin, dan importance.

Specificity dapat dipahami sebagai skor: ID bernilai 100, class/pseudo-class/attribute selector bernilai 10, dan element selector/pseudo-element bernilai 1. Inline style bernilai 1000. `!important` mengalahkan aturan biasa, sehingga sebaiknya dipakai secara terbatas karena membuat cascade lebih sulit dipelihara.

Traceability: sumber kelas dan section catatan tercantum pada frontmatter.

---
id: web.javascript-dom-events
type: concept
title: JavaScript DOM dan Event
description: Akses JavaScript terhadap DOM serta mekanisme listener dan propagasi event.
topics:
  - JavaScript
  - DOM
  - event
contexts:
  - type: course
    id: IF3110
    title: Pengembangan Aplikasi Web
sources:
  - type: class_source
    path: Semester-5/IF3110_Pengembangan-Aplikasi-Web/Materi/04-JavaScript.pdf
    location: slide 28--40
  - type: derived_note
    path: Semester-5/IF3110_Pengembangan-Aplikasi-Web/Catatan/UTS/section/javascript.tex
    location: DOM dan Event
---

# JavaScript DOM dan Event

DOM merepresentasikan struktur HTML sebagai tree object di memori browser. JavaScript dapat mencari node dengan `getElementById` atau `getElementsByTagName`, mengubah content/style, dan membuat elemen baru.

Event handler merespons event seperti click, change, dan load. `addEventListener` mendukung banyak listener serta pengaturan propagation. Event DOM melewati capturing dari ancestor ke target, target phase, lalu bubbling dari target ke ancestor.

Traceability: sumber kelas dan section catatan tercantum pada frontmatter.

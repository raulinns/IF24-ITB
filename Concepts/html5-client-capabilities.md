---
id: web.html5-client-capabilities
type: concept
title: HTML5 Client Capabilities
description: Fitur HTML5 untuk struktur semantik, form, penyimpanan lokal, komunikasi, dan pekerjaan background.
topics:
  - HTML5
  - web storage
  - WebSocket
  - Service Worker
contexts:
  - type: course
    id: IF3110
    title: Pengembangan Aplikasi Web
sources:
  - type: class_source
    path: Semester-5/IF3110_Pengembangan-Aplikasi-Web/Materi/03-HTML-CSS.pdf
    location: slide 54--68
  - type: derived_note
    path: Semester-5/IF3110_Pengembangan-Aplikasi-Web/Catatan/UTS/section/html-css.tex
    location: HTML5 dan Semantic Elements; Forms dan Web Storage; WebSocket, Web Worker, dan Service Worker
---

# HTML5 Client Capabilities

HTML5 menambahkan semantic elements seperti `section`, `article`, `aside`, `header`, `footer`, `nav`, `dialog`, dan `figure`, serta memperkaya form dengan tipe input seperti date, number, range, email, dan URL.

Web Storage menyediakan `sessionStorage` untuk data selama session/window dan `localStorage` untuk data yang dapat bertahan lintas window/session. WebSocket menyediakan komunikasi dua arah melalui satu socket dengan event open, message, error, dan close. Web Worker menjalankan JavaScript di background, sedangkan Service Worker bertindak sebagai proxy event-driven antara browser dan network untuk caching, offline support, push notification, dan background sync.

Traceability: sumber kelas dan section catatan tercantum pada frontmatter.

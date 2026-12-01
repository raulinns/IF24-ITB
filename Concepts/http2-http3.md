---
id: web.http2-http3
type: concept
title: Evolusi HTTP/2 dan HTTP/3
description: Perubahan framing, multiplexing, kompresi header, dan transport untuk mengurangi latency web.
topics:
  - HTTP
  - HTTP/2
  - HTTP/3
  - QUIC
contexts:
  - type: course
    id: IF3110
    title: Pengembangan Aplikasi Web
sources:
  - type: class_source
    path: Semester-5/IF3110_Pengembangan-Aplikasi-Web/Materi/02-HTTP-Protocol.pdf
    location: slide 32--51
  - type: derived_note
    path: Semester-5/IF3110_Pengembangan-Aplikasi-Web/Catatan/UTS/section/http-protocol.tex
    location: HTTP/1.0, HTTP/1.1, HTTP/2, dan HTTPS
---

# Evolusi HTTP/2 dan HTTP/3

HTTP/1.1 memperkenalkan persistent connection tetapi masih dapat mengalami head-of-line blocking. HTTP/2 memakai framing binary, multiplexing stream, flow control, stream prioritization, dan HPACK untuk membawa banyak request pada satu koneksi TCP dengan header lebih efisien.

HTTP/3 mempertahankan semantik HTTP tetapi menggunakan QUIC di atas UDP dengan TLS 1.3 terintegrasi. QUIC menyediakan multiplexing per stream, QPACK, dan connection ID untuk mendukung perpindahan jaringan. Jika UDP/QUIC tidak tersedia, client perlu fallback ke HTTP/2 atau HTTP/1.1.

Traceability: konsep ini diringkas dari sumber kelas dan section UTS yang tercantum pada frontmatter.

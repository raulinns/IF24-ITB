---
id: web.http-request-response
type: concept
title: Model HTTP Request–Response
description: Struktur pertukaran pesan HTTP antara client dan server yang bersifat stateless.
topics:
  - HTTP
  - protokol aplikasi
contexts:
  - type: course
    id: IF3110
    title: Pengembangan Aplikasi Web
sources:
  - type: class_source
    path: Semester-5/IF3110_Pengembangan-Aplikasi-Web/Materi/02-HTTP-Protocol.pdf
    location: slide 3--10
  - type: derived_note
    path: Semester-5/IF3110_Pengembangan-Aplikasi-Web/Catatan/UTS/section/http-protocol.tex
    location: Model Request–Response
---

# Model HTTP Request–Response

HTTP menggunakan paradigma request–response. Client mengirim request dan server mengembalikan response; transaksi HTTP bersifat stateless sehingga status transaksi sebelumnya tidak otomatis dibawa ke transaksi berikutnya.

Pesan HTTP umumnya berisi header, baris kosong sebagai delimiter, dan body opsional. Request memiliki method dan target URI; response memiliki status code. Header seperti Host, Content-Type, Content-Length, dan Connection memberi konteks tambahan untuk routing dan pemrosesan pesan.

Traceability: konsep ini diringkas dari sumber kelas dan section UTS yang tercantum pada frontmatter.

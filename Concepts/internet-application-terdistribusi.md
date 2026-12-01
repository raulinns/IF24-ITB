---
id: web.internet-application-terdistribusi
type: concept
title: Internet Application Terdistribusi
description: Aplikasi Internet sebagai sistem terdistribusi yang berkomunikasi melalui jaringan.
topics:
  - internet application
  - sistem terdistribusi
contexts:
  - type: course
    id: IF3110
    title: Pengembangan Aplikasi Web
sources:
  - type: class_source
    path: Semester-5/IF3110_Pengembangan-Aplikasi-Web/Materi/01b-Web-based-Application.pdf
    location: slide 2--8
  - type: derived_note
    path: Semester-5/IF3110_Pengembangan-Aplikasi-Web/Catatan/UTS/section/internet-application-concept.tex
    location: Distributed System dan Model Interaksi
---

# Internet Application Terdistribusi

Internet application adalah aplikasi yang komponennya tersebar dan berkomunikasi melalui Internet. Model client–server memisahkan peminta layanan dari penyedia layanan, sedangkan peer-to-peer memungkinkan setiap komponen berperan sebagai client sekaligus server.

Interaksi client–server dapat stateless, ketika setiap transaksi berdiri sendiri, atau stateful, ketika konteks interaksi disimpan. RPC menyamarkan pemanggilan prosedur jarak jauh, sementara N-tier memecah sistem menjadi lapisan seperti presentation, business, dan database.

Traceability: konsep ini diringkas dari sumber kelas dan section UTS yang tercantum pada frontmatter.

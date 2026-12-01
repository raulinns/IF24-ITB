---
id: web.go-backend-tradeoffs
type: concept
title: Pemilihan Go untuk Backend
description: Kelebihan, trade-off, dan kondisi yang membuat Go sesuai untuk backend web.
topics:
  - Go
  - backend
  - microservice
contexts:
  - type: course
    id: IF3110
    title: Pengembangan Aplikasi Web
sources:
  - type: class_source
    path: Semester-5/IF3110_Pengembangan-Aplikasi-Web/Materi/07-Go-for-Web-Development.pdf
    location: slide 2--10
  - type: derived_note
    path: Semester-5/IF3110_Pengembangan-Aplikasi-Web/Catatan/UTS/section/go-backend.tex
    location: Mengapa Go untuk Web; Filosofi dan Trade-off; Deployment dan Pemilihan Go
---

# Pemilihan Go untuk Backend

Go cocok untuk high-concurrency service, microservice, performance-critical API, dan tim yang menghargai simplicity serta type safety. Compiled single binary memberi deployment sederhana dan startup cepat; goroutine membantu concurrency; `net/http` mengurangi kebutuhan framework untuk server dasar.

Trade-off-nya adalah ecosystem lebih kecil dibanding Node/Python, lebih sedikit pilihan library/framework matang, dan error handling eksplisit yang bisa terasa verbose. Keputusan memilih Go harus mempertimbangkan domain, ecosystem, skill tim, kebutuhan framework, dan biaya operasional.

Traceability: sumber kelas dan section catatan tercantum pada frontmatter.

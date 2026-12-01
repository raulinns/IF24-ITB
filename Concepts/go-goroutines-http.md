---
id: web.go-goroutines-http
type: concept
title: Go Goroutines dan HTTP Backend
description: Model concurrency Go dan fondasi net/http untuk membangun backend web.
topics:
  - Go
  - backend
  - concurrency
  - net/http
contexts:
  - type: course
    id: IF3110
    title: Pengembangan Aplikasi Web
sources:
  - type: class_source
    path: Semester-5/IF3110_Pengembangan-Aplikasi-Web/Materi/07-Go-for-Web-Development.pdf
    location: slide 2--13
  - type: derived_note
    path: Semester-5/IF3110_Pengembangan-Aplikasi-Web/Catatan/UTS/section/go-backend.tex
    location: Mengapa Go untuk Web; Execution Model; Minimal Go Web Server
---

# Go Goroutines dan HTTP Backend

Go dikompilasi menjadi binary, statically typed, dan memiliki standard library `net/http`. Goroutine yang ringan dimultiplex ke OS thread dalam model M:N, sehingga banyak request dapat ditangani tanpa process/thread mahal per request.

Server minimal mendaftarkan route dengan `http.HandleFunc` dan memulai listener melalui `http.ListenAndServe`. Handler menerima `http.ResponseWriter` dan `*http.Request`, lalu membaca request dan menulis response. Production service tetap membutuhkan timeout, error handling, logging, graceful shutdown, dan resource limits.

Traceability: sumber kelas dan section catatan tercantum pada frontmatter.

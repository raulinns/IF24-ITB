---
id: web.server-side-request-processing
type: concept
title: Server-Side Request Processing
description: Alur pemrosesan request dari routing hingga response dinamis pada web server.
topics:
  - server-side scripting
  - routing
  - templating
contexts:
  - type: course
    id: IF3110
    title: Pengembangan Aplikasi Web
sources:
  - type: class_source
    path: Semester-5/IF3110_Pengembangan-Aplikasi-Web/Materi/06-Server-Side-Scripting.pdf
    location: slide 2--18
  - type: derived_note
    path: Semester-5/IF3110_Pengembangan-Aplikasi-Web/Catatan/UTS/section/server-side-scripting.tex
    location: Peran Server-Side; Routing dan URI; Templating dan Form Processing
---

# Server-Side Request Processing

Server-side scripting memproses request di server dan menghasilkan HTML, JSON, XML, atau response lain. Router memetakan URL dan method ke handler; handler memvalidasi request, menjalankan business logic, mengakses data, lalu menghasilkan response langsung atau melalui template.

Template menggabungkan data statis dengan placeholder dynamic data. Form POST biasanya diproses server-side dan tetap memerlukan validasi server meskipun client juga melakukan validasi.

Traceability: sumber kelas dan section catatan tercantum pada frontmatter.

---
id: web.web-application-architecture
type: concept
title: Arsitektur Web Application
description: Pemisahan tanggung jawab web application dari presentasi hingga penyimpanan persisten.
topics:
  - web application
  - arsitektur perangkat lunak
  - web stack
contexts:
  - type: course
    id: IF3110
    title: Pengembangan Aplikasi Web
sources:
  - type: class_source
    path: Semester-5/IF3110_Pengembangan-Aplikasi-Web/Materi/01b-Web-based-Application.pdf
    location: slide 23--34, terutama slide 25 dan 29--34
  - type: derived_note
    path: Semester-5/IF3110_Pengembangan-Aplikasi-Web/Catatan/UTS/section/internet-application-concept.tex
    location: Pemrograman dan Arsitektur Web
---

# Arsitektur Web Application

Web stack adalah kumpulan lapisan software—operating system, web server, frontend/backend, framework, dan database server—yang mendukung web application. Contohnya LAMP, MEAN, MERN, MEVN, WINS, dan GoTTH. Stack berbeda dari framework karena mencakup seluruh lapisan runtime dan deployment.

Web site tradisional terutama menyajikan file statis langsung dari web server. Web application menambahkan routing, presentation/business logic, template, dan persistent store sehingga response dapat dihasilkan dinamis berdasarkan request, user, session, dan data.

Arsitektur web application memisahkan presentation (HTML/XHTML, template, CSS), page/presentation logic, business/application logic, dan persistent store. Request context dapat mencakup URL, query string, header, body, dan informasi session.

Alur umumnya bergerak dari browser ke web server, diteruskan ke logika aplikasi, lalu mengakses penyimpanan persisten. Pemisahan ini membantu pengembangan dan pemeliharaan, sedangkan authentication, authorization, validation, caching, exception management, dan logging menjadi aspek lintas lapisan.

Traceability: konsep ini diringkas dari sumber kelas dan section UTS yang tercantum pada frontmatter.

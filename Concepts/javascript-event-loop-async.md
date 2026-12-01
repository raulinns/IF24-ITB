---
id: web.javascript-event-loop-async
type: concept
title: JavaScript Event Loop dan Asynchronous Programming
description: Runtime single-threaded JavaScript yang mengatur call stack, queue, event loop, dan operasi asynchronous.
topics:
  - JavaScript
  - event loop
  - asynchronous programming
contexts:
  - type: course
    id: IF3110
    title: Pengembangan Aplikasi Web
sources:
  - type: class_source
    path: Semester-5/IF3110_Pengembangan-Aplikasi-Web/Materi/04-JavaScript.pdf
    location: slide 41--54
  - type: derived_note
    path: Semester-5/IF3110_Pengembangan-Aplikasi-Web/Catatan/UTS/section/javascript.tex
    location: Memory dan Runtime Model; Asynchronous JavaScript
---

# JavaScript Event Loop dan Asynchronous Programming

JavaScript berjalan pada model single-threaded. Call stack menyimpan frame function, heap menyimpan object, dan event loop memindahkan pekerjaan dari task queue atau microtask queue ketika stack kosong. Microtask Promise diproses setelah task aktif selesai sebelum task berikutnya.

Callback adalah function yang dipanggil pada waktu tertentu; Promise memodelkan operasi pending, fulfilled, atau rejected; `async/await` membuat rangkaian Promise lebih mudah dibaca. Operasi synchronous yang panjang dapat membekukan UI, sehingga pekerjaan network dan tugas lama sebaiknya asynchronous.

Traceability: sumber kelas dan section catatan tercantum pada frontmatter.

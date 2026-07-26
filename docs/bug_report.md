# Bug Report: Asinkronisasi Render Gambar pada Mobile Viewport

**Title:** Keterlambatan render (Lazy-load delay) pada thumbnail banner saat transisi ke resolusi Mobile.
**Environment:** Chromium, Viewport 360x640
**Severity:** Minor

**Steps to Reproduce:**
1. Buka `https://www.vidio.com/` pada resolusi desktop standar.
2. Secara cepat ubah resolusi/viewport ke ukuran *mobile* (360x640).
3. Scroll ke bawah pada section grid video.

**Expected Result:**
*Thumbnail* gambar langsung menyesuaikan rasio kontainer yang baru dan dimuat tanpa jeda visual yang signifikan.

**Actual Result:**
Terdapat jeda asinkron dimana kontainer gambar (DOM) memunculkan area kosong berlatar abu-abu sesaat, sebelum gambar *thumbnail* beresolusi lebih rendah selesai diunduh dan dirender ulang oleh browser.

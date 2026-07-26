# Test Cases: Vidio.com (Public Pages)

| TC ID | Description | Pre-condition | Test Steps | Expected Result |
|---|---|---|---|---|
| **TC-01** | Validasi perenderan DOM homepage | Koneksi internet stabil | 1. Buka `https://www.vidio.com/` | Halaman utama dimuat (status 200). Elemen Navbar dan Banner utama terlihat (*visible*). |
| **TC-02** | Fungsionalitas pencarian 'Live TV' | Berada di homepage | 1. Klik input *Search*<br>2. Ketik "Live TV"<br>3. Tekan Enter | URL memuat parameter *search*. Halaman menampilkan hasil pencarian terkait "Live TV". |
| **TC-03** | Validasi UI pada resolusi Mobile | Berada di homepage | 1. Ubah ukuran *viewport* ke 360x640 | Navigasi atas (*Header*) berubah menyesuaikan rasio mobile. |

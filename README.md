# Vidio QA Automation

Automated end-to-end testing suite untuk website [vidio.com](https://www.vidio.com), dibuat menggunakan Python, Pytest, dan Playwright. Project ini disusun sebagai portfolio untuk peran **QA Engineer / Engineering Intern (QA)**.

## Test Coverage

| Test Case | Deskripsi |
|-----------|-----------|
| TC-01 | Homepage berhasil dimuat & judul halaman sesuai |
| TC-02 | Fungsionalitas pencarian keyword "Live TV" |
| TC-03 | Verifikasi redirect otomatis ke versi mobile (m.vidio.com) saat diakses dari viewport mobile (360x640) |
| TC-04 | Navigasi ke halaman kategori "Series" |
| TC-05 | Tombol login/masuk tampil di homepage |
| TC-06 | Footer tampil setelah halaman fully loaded |

## Tech Stack
- Python 3.12
- Pytest
- Playwright (sync API)
- pytest-html (laporan hasil test)
- GitHub Actions (CI/CD)

## Cara Menjalankan

```bash
# Install dependency
pip install -r requirements.txt
playwright install

# Jalankan semua test
pytest -v

# Report otomatis tersimpan di reports/report.html (self-contained, bisa dibuka langsung tanpa internet)
```

## Continuous Integration

Setiap push/PR ke branch `main` otomatis menjalankan seluruh test suite via GitHub Actions (`.github/workflows/qa-tests.yml`). Hasil laporan HTML tersimpan sebagai artifact yang bisa diunduh dari tab **Actions**.

## Struktur Project

```
vidio-qa-automation/
├── pages/
│   ├── base_page.py
│   └── home_page.py
├── tests/
│   └── test_home.py
├── reports/
│   └── report.html
├── .github/workflows/
│   └── qa-tests.yml
├── conftest.py
├── pytest.ini
└── requirements.txt
```

## Catatan
Beberapa selector (nama tombol/link) disusun berdasarkan pola umum UI Vidio dan mungkin perlu disesuaikan jika ada perubahan pada struktur halaman.

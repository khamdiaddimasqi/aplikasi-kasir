# Aplikasi Kasir Sederhana + CI Otomatisasi Pengujian

Tugas Praktikum Pertemuan 12 — GitHub Actions / GitLab CI.

## Struktur
```
aplikasi-kasir/
├── src/            kode program (kasir.py, main.py)
├── tests/          pengujian otomatis (9 skenario, pytest)
├── requirements.txt
├── .github/workflows/test.yml   konfigurasi GitHub Actions
└── .gitlab-ci.yml               konfigurasi GitLab CI (alternatif)
```

## Menjalankan
    python -m src.main          # aplikasi kasir (terminal)
    pip install -r requirements.txt
    python -m pytest -v         # jalankan pengujian

## Mengunggah ke GitHub
    git init && git add . && git commit -m "Aplikasi kasir + CI"
    git branch -M main
    git remote add origin https://github.com/<username>/aplikasi-kasir.git
    git push -u origin main
Lalu buka tab **Actions** di repositori untuk melihat hasil pipeline.

## Simulasi pengujian gagal (untuk laporan)
1. Di `src/kasir.py` ubah `PERSEN_DISKON = 10` menjadi `PERSEN_DISKON = 5`, commit & push -> pipeline **gagal** (screenshot).
2. Kembalikan ke `10`, commit & push -> pipeline **berhasil** (screenshot).

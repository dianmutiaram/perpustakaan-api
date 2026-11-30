# Panduan Commit Bertahap (minimal 5, kerjakan sendiri)

Buat commit satu per satu sambil memahami isi file, jangan sekaligus.

```
git init
git add models.py
git commit -m "feat: tambah class Buku dengan encapsulation"
git add app.py requirements.txt .gitignore
git commit -m "feat: tambah endpoint REST API buku"
git add tests
git commit -m "test: tambah unit test API dan error handling"
git add static
git commit -m "feat: tambah halaman web untuk memanggil API"
git add Dockerfile docker-compose.yml .dockerignore
git commit -m "chore: tambah Dockerfile dan docker-compose"
git add README.md PANDUAN_COMMIT_DAN_VIDEO.md
git commit -m "docs: tambah README"
git branch -M main
git remote add origin https://github.com/USERNAME/perpustakaan-api.git
git push -u origin main
```

# Kerangka Video (10-15 menit)
1. **Pembukaan (1 mnt)**: nama, NIM, kelas, gambaran aplikasi.
2. **Kode & GitHub (4-5 mnt)**: struktur repo; `models.py` (encapsulation, inheritance,
   polymorphism); `app.py` (dictionary, perulangan, if-else, function).
3. **Arsitektur & Error (3-4 mnt)**: alur browser -> fetch -> route Flask -> objek Buku
   -> respons JSON. Klik tombol "Simulasi error" di halaman web: 400, 404, 500, lalu
   tunjukkan server tetap hidup.
4. **Docker (3-4 mnt)**: jelaskan tiap baris Dockerfile, jalankan `docker build` dan
   `docker run`, lalu buka aplikasi di browser.

Rekam minimal 720p dan jelaskan dengan bahasa sendiri (30% nilai).

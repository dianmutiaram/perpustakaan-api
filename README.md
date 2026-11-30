# API Perpustakaan

## Identitas Mahasiswa
- Nama  : [Dian Mutiara Maulina]
- Npm   : [2371020066]
- Kelas : [7E]

## Tautan
- Repositori GitHub : [https://github.com/dianmutiaram/perpustakaan-api.git]
- Video Tutorial    : [https://drive.google.com/drive/folders/1t0zxb3uXrr3VBHXRSiXdWMKv1l08xoyX?usp=drive_link]

## Deskripsi
Aplikasi perpustakaan sederhana: RESTful API (Python + Flask) dengan halaman web
untuk meminjam, mengembalikan, menambah, dan menghapus buku. Data dipertukarkan
dalam format JSON.

## Konsep yang Diterapkan
- **Dasar pemrograman**: variabel, operator, if-else, perulangan, function
- **Struktur data**: dictionary (`buku_db`) dan list (hasil pencarian)
- **OOP**: Encapsulation (atribut privat + property validasi), Inheritance
  (`BukuDigital`, `BukuReferensi` turunan `Buku`), Polymorphism
  (`batas_hari()`, `denda_per_hari()`, `pinjam()` di-override)
- **Error handling**: try-except, validasi input, status 400 / 404 / 500

## Endpoint
| Method | URL | Keterangan |
|---|---|---|
| GET | `/` | Halaman web |
| GET | `/api/books` | Daftar buku (`?q=kata&kategori=digital`) |
| GET | `/api/books/<id>` | Detail buku |
| POST | `/api/books` | Tambah buku |
| POST | `/api/books/<id>/borrow` | Pinjam buku |
| POST | `/api/books/<id>/return` | Kembalikan buku (body opsional `hari_terlambat`) |
| DELETE | `/api/books/<id>` | Hapus buku |
| GET | `/api/simulasi-error` | Demo error 500 |

Contoh body POST `/api/books`:
```json
{"judul": "Algoritma", "penulis": "Budi", "stok": 3, "kategori": "umum"}
```
Kategori: `umum`, `digital`, `referensi`.

## Menjalankan Tanpa Docker (Windows)
```
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe app.py
```
Buka http://localhost:5000

Menjalankan tes: `.venv\Scripts\python.exe -m pytest`

## Menjalankan dengan Docker
```
docker build -t perpustakaan-api .
docker run -p 5000:5000 perpustakaan-api
```
Atau: `docker compose up --build`. Buka http://localhost:5000

## Catatan
Data disimpan di memori, sehingga kembali ke data awal setiap server dijalankan ulang.

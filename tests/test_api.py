import app as modul
from app import app, isi_data_awal


def client():
    isi_data_awal()
    return app.test_client()


def test_daftar_awal():
    assert client().get("/api/books").get_json()["jumlah"] == 3


def test_tambah_buku_201():
    c = client()
    r = c.post("/api/books", json={"judul": "Buku Baru", "penulis": "A", "stok": 2, "kategori": "digital"})
    assert r.status_code == 201
    assert r.get_json()["data"]["batas_hari"] == 3


def test_input_kosong_dan_tipe_salah_400():
    c = client()
    assert c.post("/api/books", json={}).status_code == 400
    assert c.post("/api/books", data="bukan json").status_code == 400
    assert c.post("/api/books", json={"judul": "X", "penulis": "Y", "stok": "banyak"}).status_code == 400
    assert c.post("/api/books", json={"judul": "X", "penulis": "Y", "stok": 1, "kategori": "aneh"}).status_code == 400


def test_404():
    assert client().get("/api/books/999").status_code == 404
    assert client().post("/api/books/999/borrow").status_code == 404


def test_pinjam_dan_stok_habis():
    c = client()
    for _ in range(3):
        assert c.post("/api/books/1/borrow").status_code == 200
    assert c.post("/api/books/1/borrow").status_code == 400


def test_referensi_tidak_boleh_dipinjam():
    assert client().post("/api/books/3/borrow").status_code == 400


def test_kembalikan_dan_denda_polymorphism():
    c = client()
    c.post("/api/books/1/borrow")
    c.post("/api/books/2/borrow")
    assert c.post("/api/books/1/return", json={"hari_terlambat": 2}).get_json()["denda"] == 2000
    assert c.post("/api/books/2/return", json={"hari_terlambat": 2}).get_json()["denda"] == 1000


def test_kembalikan_berlebih_dan_hari_negatif():
    c = client()
    assert c.post("/api/books/1/return").status_code == 400
    c.post("/api/books/1/borrow")
    assert c.post("/api/books/1/return", json={"hari_terlambat": -1}).status_code == 400


def test_500_dan_server_tetap_hidup():
    c = client()
    assert c.get("/api/simulasi-error").status_code == 500
    assert c.get("/api/books").status_code == 200

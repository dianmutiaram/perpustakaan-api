"""RESTful API Perpustakaan (Flask). Pertukaran data memakai JSON."""
from flask import Flask, jsonify, request
from werkzeug.exceptions import HTTPException

from models import KATEGORI_MAP

app = Flask(__name__)

# Struktur data: dictionary {id: objek Buku}
buku_db = {}
next_id = 1


def tambah_ke_db(kelas, judul, penulis, stok):
    """Membuat objek buku dan menyimpannya ke dictionary."""
    global next_id
    b = kelas(next_id, judul, penulis, stok)
    buku_db[next_id] = b
    next_id += 1
    return b


def isi_data_awal():
    buku_db.clear()
    global next_id
    next_id = 1
    tambah_ke_db(KATEGORI_MAP["umum"], "Laskar Pelangi", "Andrea Hirata", 3)
    tambah_ke_db(KATEGORI_MAP["digital"], "Belajar Python", "Tim Informatika", 5)
    tambah_ke_db(KATEGORI_MAP["referensi"], "Kamus Besar Bahasa Indonesia", "Badan Bahasa", 1)


def error(pesan, status):
    return jsonify({"status": "error", "pesan": pesan}), status


def validasi_body(data, wajib):
    """Body harus JSON object dan field wajib tidak boleh kosong."""
    if not isinstance(data, dict):
        raise ValueError("Body harus berupa JSON object")
    kosong = [f for f in wajib if f not in data or data[f] in (None, "")]
    if kosong:
        raise ValueError("Field wajib kosong: " + ", ".join(kosong))


@app.route("/")
def index():
    return app.send_static_file("index.html")


@app.route("/api/books", methods=["GET"])
def list_buku():
    kategori = request.args.get("kategori")
    q = request.args.get("q", "").lower()
    hasil = []
    for b in buku_db.values():                       # perulangan
        cocok_kategori = kategori is None or b.kategori().lower() == kategori.lower()
        cocok_cari = q in b.judul.lower() or q in b.penulis.lower()
        if cocok_kategori and cocok_cari:            # percabangan + operator logika
            hasil.append(b.to_dict())
    return jsonify({"status": "ok", "jumlah": len(hasil), "data": hasil})


@app.route("/api/books/<int:bid>", methods=["GET"])
def detail_buku(bid):
    b = buku_db.get(bid)
    if b is None:
        return error(f"Buku dengan id {bid} tidak ditemukan", 404)
    return jsonify({"status": "ok", "data": b.to_dict()})


@app.route("/api/books", methods=["POST"])
def buat_buku():
    data = request.get_json(silent=True)
    try:
        validasi_body(data, ["judul", "penulis", "stok"])
        kelas = KATEGORI_MAP.get(str(data.get("kategori", "umum")).lower())
        if kelas is None:
            raise ValueError("Kategori harus salah satu: " + ", ".join(KATEGORI_MAP))
        b = tambah_ke_db(kelas, data["judul"], data["penulis"], data["stok"])
    except ValueError as e:
        return error(str(e), 400)
    return jsonify({"status": "ok", "data": b.to_dict()}), 201


@app.route("/api/books/<int:bid>/borrow", methods=["POST"])
def pinjam_buku(bid):
    b = buku_db.get(bid)
    if b is None:
        return error(f"Buku dengan id {bid} tidak ditemukan", 404)
    try:
        b.pinjam()
    except ValueError as e:
        return error(str(e), 400)
    return jsonify({
        "status": "ok",
        "pesan": f"Berhasil meminjam, kembalikan maksimal {b.batas_hari()} hari",
        "data": b.to_dict(),
    })


@app.route("/api/books/<int:bid>/return", methods=["POST"])
def kembalikan_buku(bid):
    b = buku_db.get(bid)
    if b is None:
        return error(f"Buku dengan id {bid} tidak ditemukan", 404)
    data = request.get_json(silent=True) or {}
    try:
        validasi_body(data, [])
        denda = b.hitung_denda(data.get("hari_terlambat", 0))
        b.kembalikan()
    except ValueError as e:
        return error(str(e), 400)
    return jsonify({"status": "ok", "denda": denda, "data": b.to_dict()})


@app.route("/api/books/<int:bid>", methods=["DELETE"])
def hapus_buku(bid):
    if bid not in buku_db:
        return error(f"Buku dengan id {bid} tidak ditemukan", 404)
    del buku_db[bid]
    return jsonify({"status": "ok", "pesan": f"Buku {bid} dihapus"})


@app.route("/api/simulasi-error")
def simulasi_error():
    """Untuk demo video: sengaja memicu error 500."""
    return 1 / 0


# --- Global error handler: aplikasi tidak crash ---
@app.errorhandler(HTTPException)
def http_error(e):
    return error(e.description, e.code)


@app.errorhandler(Exception)
def server_error(e):
    return error("Terjadi kesalahan internal pada server", 500)


isi_data_awal()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

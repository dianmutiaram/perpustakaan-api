"""Modul logika bisnis perpustakaan (OOP)."""


class Buku:
    """Kelas dasar buku.

    ENCAPSULATION: judul dan stok disimpan sebagai atribut privat,
    hanya bisa diubah lewat property/method yang memvalidasi nilainya.
    """

    def __init__(self, id, judul, penulis, stok):
        self.id = id
        self.judul = judul          # lewat setter (validasi)
        self.penulis = penulis
        self._stok = 0
        self._total = 0
        self.tambah_stok(stok)

    @property
    def judul(self):
        return self.__judul

    @judul.setter
    def judul(self, nilai):
        if not isinstance(nilai, str) or not nilai.strip():
            raise ValueError("Judul harus berupa teks dan tidak boleh kosong")
        self.__judul = nilai.strip()

    @property
    def stok(self):
        return self._stok

    def tambah_stok(self, jumlah):
        if not isinstance(jumlah, int) or isinstance(jumlah, bool) or jumlah < 0:
            raise ValueError("Stok harus berupa bilangan bulat >= 0")
        self._stok += jumlah
        self._total += jumlah

    def pinjam(self):
        if self._stok <= 0:
            raise ValueError("Stok buku habis, tidak bisa dipinjam")
        self._stok -= 1

    def kembalikan(self):
        if self._stok >= self._total:
            raise ValueError("Semua eksemplar sudah ada di perpustakaan")
        self._stok += 1

    # --- POLYMORPHISM: method di bawah di-override oleh subclass ---
    def kategori(self):
        return "Umum"

    def batas_hari(self):
        return 7

    def denda_per_hari(self):
        return 1000

    def hitung_denda(self, hari_terlambat):
        if not isinstance(hari_terlambat, int) or isinstance(hari_terlambat, bool) or hari_terlambat < 0:
            raise ValueError("hari_terlambat harus bilangan bulat >= 0")
        return hari_terlambat * self.denda_per_hari()

    def to_dict(self):
        return {
            "id": self.id,
            "judul": self.judul,
            "penulis": self.penulis,
            "kategori": self.kategori(),
            "stok": self.stok,
            "total": self._total,
            "batas_hari": self.batas_hari(),
            "denda_per_hari": self.denda_per_hari(),
        }


class BukuDigital(Buku):
    """INHERITANCE: e-book, masa pinjam singkat, denda lebih murah."""

    def kategori(self):
        return "Digital"

    def batas_hari(self):
        return 3

    def denda_per_hari(self):
        return 500


class BukuReferensi(Buku):
    """INHERITANCE: buku referensi hanya boleh dibaca di tempat."""

    def kategori(self):
        return "Referensi"

    def pinjam(self):
        raise ValueError("Buku referensi tidak boleh dipinjam")


KATEGORI_MAP = {
    "umum": Buku,
    "digital": BukuDigital,
    "referensi": BukuReferensi,
}

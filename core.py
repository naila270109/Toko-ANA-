"""
core.py - Data dan logika Toko ANA (tanpa print dan input).

Dikerjakan oleh: ANGGOTA 1 (Naila Fakihatul Jannah, 2603106)
"""

# Data produk disimpan di list (hilang saat program ditutup)
database_produk = [
    {"kode": "P001", "nama": "Buku Tulis", "harga": 3500, "stok": 50},
    {"kode": "P002", "nama": "Pulpen", "harga": 2500, "stok": 40},
    {"kode": "P003", "nama": "Pensil 2B", "harga": 2000, "stok": 40},
    {"kode": "P004", "nama": "Penghapus", "harga": 1500, "stok": 30},
    {"kode": "P005", "nama": "Kertas HVS A4 (1 rim)", "harga": 52000, "stok": 10},
]


def get_semua_produk() -> list:
    return database_produk


def cari_produk(kode: str):
    """Mengembalikan produk dengan kode tersebut, atau None jika tidak ada."""
    for produk in database_produk:
        if produk["kode"].upper() == kode.strip().upper():
            return produk
    return None


def tambah_produk(nama: str, harga: int, stok: int) -> tuple[bool, str]:
    if nama.strip() == "":
        return False, "Nama produk tidak boleh kosong!"
    if harga <= 0:
        return False, "Harga harus lebih dari 0!"
    if stok < 0:
        return False, "Stok tidak boleh negatif!"

    kode = "P" + str(len(database_produk) + 1).zfill(3)
    database_produk.append({"kode": kode, "nama": nama.strip(), "harga": harga, "stok": stok})
    return True, f"Produk '{nama.strip()}' berhasil ditambahkan dengan kode {kode}."


def kurangi_stok(kode: str, jumlah: int) -> tuple[bool, str]:
    produk = cari_produk(kode)
    if produk is None:
        return False, "Kode produk tidak ditemukan!"
    if jumlah <= 0:
        return False, "Jumlah harus lebih dari 0!"
    if jumlah > produk["stok"]:
        return False, f"Stok tidak cukup! Sisa stok: {produk['stok']}."

    produk["stok"] -= jumlah
    return True, "Stok berhasil dikurangi."


def hitung_transaksi(harga: int, jumlah: int) -> tuple[int, int, int]:
    total_awal = harga * jumlah
    diskon = 0

    # Aturan Bisnis: Belanja > 100rb dapat diskon 10%
    if total_awal > 100000:
        diskon = int(total_awal * 0.10)

    total_bayar = total_awal - diskon
    return total_awal, diskon, total_bayar


def hitung_kembalian(total_bayar: int, uang_bayar: int) -> int:
    return uang_bayar - total_bayar
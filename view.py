"""
view.py - Tampilan dan alur menu Toko ANA (memanggil core untuk logika).

Dikerjakan oleh: ANGGOTA 2 (Siti Nabila Widagdo, 2603114)
"""

import core

def tampilkan_produk() -> None:
    data = core.get_semua_produk()
    if len(data) == 0:
        print("Belum ada produk.")
    else:
        for p in data:
            print(f"{p['kode']} | {p['nama']} | Rp{p['harga']} | stok {p['stok']}")


def jalankan_toko() -> None:
    while True:
        print("\n=== TOKO ANA ===")
        print("Alat Tulis Sekolah & ATK Harga Terjangkau")
        print("1. Lihat Produk")
        print("2. Tambah Produk")
        print("3. Transaksi")
        print("4. Keluar")

        pilih = input("Pilih menu (1-4): ")

        if pilih == "1":
            print("\n-- Daftar Produk --")
            tampilkan_produk()

        elif pilih == "2":
            print("\n-- Tambah Produk --")
            nama = input("Masukkan nama produk: ")
            str_harga = input("Masukkan harga: Rp")
            str_stok = input("Masukkan stok: ")

            try:
                harga = int(str_harga)
                stok = int(str_stok)
            except ValueError:
                print("[GAGAL] Harga dan stok harus berupa angka!")
                continue

            # Serahkan data ke core, lalu cek respon (sukses/pesan)
            sukses, pesan = core.tambah_produk(nama, harga, stok)

            if sukses:
                print(f"[BERHASIL] {pesan}")
            else:
                print(f"[GAGAL] {pesan}")

        elif pilih == "3":
            print("\n-- Transaksi --")
            tampilkan_produk()
            kode = input("Masukkan kode produk: ")
            produk = core.cari_produk(kode)
            if produk is None:
                print("[GAGAL] Kode produk tidak ditemukan!")
                continue

            str_jumlah = input("Masukkan jumlah beli: ")
            try:
                jumlah = int(str_jumlah)
            except ValueError:
                print("[GAGAL] Jumlah harus berupa angka!")
                continue

            # Kurangi stok dulu, jika gagal (stok kurang) transaksi dibatalkan
            sukses, pesan = core.kurangi_stok(kode, jumlah)
            if not sukses:
                print(f"[GAGAL] {pesan}")
                continue

            # Lempar data mentah ke "core" untuk dihitung
            # Tangkap 3 nilai kembaliannya (Unpacking Tuple)
            t_awal, t_diskon, t_bayar = core.hitung_transaksi(produk["harga"], jumlah)

            # Tampilkan hasilnya
            print("\n--- STRUK BELANJA ---")
            print(f"Barang     : {produk['nama']} x{jumlah}")
            print(f"Total Awal : Rp{t_awal}")
            print(f"Diskon     : Rp{t_diskon}")
            print(f"Total Bayar: Rp{t_bayar}")
            print("---------------------")

        elif pilih == "4":
            print("Terima kasih!")
            break

        else:
            print("Pilihan salah!")

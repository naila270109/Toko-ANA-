"""
app.py - Versi AWAL Toko ANA (belum dimodularisasi).
Data, logika, dan tampilan masih jadi satu file.
Jalankan dengan: python app.py

<<<<<<< HEAD
Dikerjakan oleh: ANGGOTA 1 (Aura Dwi Puspita, 2603092)
=======
Dikerjakan oleh: ANGGOTA 3 (Aura Dwi Puspita. 2603092)
>>>>>>> 42799106af09f90ad02d217395ea1690b5e0a886
"""

# Data produk disimpan di list (hilang saat program ditutup)
database_produk = [
    {"kode": "P001", "nama": "Buku Tulis", "harga": 3500, "stok": 50},
    {"kode": "P002", "nama": "Pulpen", "harga": 2500, "stok": 40},
    {"kode": "P003", "nama": "Pensil 2B", "harga": 2000, "stok": 40},
    {"kode": "P004", "nama": "Penghapus", "harga": 1500, "stok": 30},
    {"kode": "P005", "nama": "Kertas HVS A4 (1 rim)", "harga": 52000, "stok": 10},
]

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
        if len(database_produk) == 0:
            print("Belum ada produk.")
        else:
            for p in database_produk:
                print(f"{p['kode']} | {p['nama']} | Rp{p['harga']} | stok {p['stok']}")

    elif pilih == "2":
        print("\n-- Tambah Produk --")
        nama = input("Masukkan nama produk: ")
        str_harga = input("Masukkan harga: Rp")
        str_stok = input("Masukkan stok: ")

        try:
            harga = int(str_harga)
            stok = int(str_stok)
        except ValueError:
            print("Gagal: Harga dan stok harus berupa angka!")
            continue

        # Validasi data (nanti dipindah ke core)
        if nama.strip() == "":
            print("Gagal: Nama produk tidak boleh kosong!")
        elif harga <= 0:
            print("Gagal: Harga harus lebih dari 0!")
        elif stok < 0:
            print("Gagal: Stok tidak boleh negatif!")
        else:
            kode = "P" + str(len(database_produk) + 1).zfill(3)
            database_produk.append({"kode": kode, "nama": nama.strip(), "harga": harga, "stok": stok})
            print(f"Sukses: Produk '{nama.strip()}' ditambahkan dengan kode {kode}.")

    elif pilih == "3":
        print("\n-- Transaksi --")
        for p in database_produk:
            print(f"{p['kode']} | {p['nama']} | Rp{p['harga']} | stok {p['stok']}")
        kode = input("Masukkan kode produk: ")

        # Cari produk berdasarkan kode
        produk = None
        for p in database_produk:
            if p["kode"].upper() == kode.strip().upper():
                produk = p

        if produk is None:
            print("Gagal: Kode produk tidak ditemukan!")
            continue

        str_jumlah = input("Masukkan jumlah beli: ")
        try:
            jumlah = int(str_jumlah)
        except ValueError:
            print("Gagal: Jumlah harus berupa angka!")
            continue

        if jumlah <= 0:
            print("Gagal: Jumlah harus lebih dari 0!")
            continue
        if jumlah > produk["stok"]:
            print(f"Gagal: Stok tidak cukup! Sisa stok: {produk['stok']}.")
            continue
        produk["stok"] -= jumlah

        # Tugas 2: Menghitung logika matematika (Core)
        total_awal = produk["harga"] * jumlah
        diskon = 0

        if total_awal > 100000:
            diskon = int(total_awal * 0.10)  # Diskon 10%
        total_bayar = total_awal - diskon

        # Tugas 3: Menampilkan hasil (Tampilan)
        print("\n--- STRUK BELANJA ---")
        print(f"Barang     : {produk['nama']} x{jumlah}")
        print(f"Total Awal : Rp{total_awal}")
        print(f"Diskon     : Rp{diskon}")
        print(f"Total Bayar: Rp{total_bayar}")
        print("---------------------")

    elif pilih == "4":
        print("Terima kasih!")
        break

    else:
        print("Pilihan salah!")

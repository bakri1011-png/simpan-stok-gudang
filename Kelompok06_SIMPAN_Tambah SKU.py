# Kelompok01_SIMPAN_Bagian2.py
# BAGIAN 2 - ANGGOTA 2: Menu 2 (Tambah SKU baru)
#
# File ini versi mandiri agar bagian Anda bisa dijalankan sendiri.
# Kode menu 2 di dalamnya identik dengan file utama Kelompok01_SIMPAN.py.
# Kerangka (data awal, while, menu 7) hanya dipinjam dari Bagian 1 supaya bisa jalan.

sku = ["BRG-001", "BRG-002", "BRG-003", "BRG-004", "BRG-005"]
data = [[120, 50, 85000],
        [18, 25, 42000],
        [340, 100, 15000],
        [7, 30, 125000],
        [95, 40, 67000]]

jalan = True

while jalan:
    print()
    print("=" * 44)
    print("      SIMPAN - PENGELOLAAN STOK GUDANG")
    print("=" * 44)
    print("2. Tambah SKU baru")
    print("7. Keluar")
    print("-" * 44)
    pilihan = input("Pilih menu (2 atau 7): ").strip()

    # ------------------------------------------------------------
    # 2. TAMBAH SKU BARU
    # ------------------------------------------------------------
    if pilihan == "2":
        kode = input("Kode SKU baru: ").strip().upper()

        sudah_ada = False
        for i in range(len(sku)):
            if sku[i] == kode:
                sudah_ada = True

        if kode == "":
            print("Gagal: kode SKU tidak boleh kosong.")
        elif sudah_ada:
            print("Gagal: kode SKU", kode, "sudah terdaftar.")
        else:
            stok = -1
            while stok < 0:
                teks = input("Stok awal (>= 0): ").strip()
                if teks.isdecimal():
                    stok = int(teks)
                else:
                    print("Input tidak valid. Masukkan bilangan bulat tidak negatif.")

            reorder = -1
            while reorder < 0:
                teks = input("Titik pesan ulang (>= 0): ").strip()
                if teks.isdecimal():
                    reorder = int(teks)
                else:
                    print("Input tidak valid. Masukkan bilangan bulat tidak negatif.")

            harga = 0
            while harga <= 0:
                teks = input("Harga satuan (Rp, > 0): ").strip()
                if teks.isdecimal() and int(teks) > 0:
                    harga = int(teks)
                else:
                    print("Input tidak valid. Harga harus bilangan bulat lebih dari 0.")

            # Dua list ditambah sekaligus agar indeks tetap sejajar
            sku.append(kode)
            data.append([stok, reorder, harga])
            print("Berhasil: SKU", kode, "ditambahkan.")

    elif pilihan == "7":
        print("Terima kasih. Program selesai.")
        jalan = False

    else:
        print("Pilihan tidak valid. Pada file ini hanya tersedia menu 2 dan 7.")

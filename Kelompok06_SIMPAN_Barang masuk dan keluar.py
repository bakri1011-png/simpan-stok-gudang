# Kelompok01_SIMPAN_Bagian3.py
# BAGIAN 3 - ANGGOTA 3: Menu 3 (Barang masuk) dan Menu 4 (Barang keluar)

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
    print("3. Catat barang masuk")
    print("4. Catat barang keluar")
    print("7. Keluar")
    print("-" * 44)
    pilihan = input("Pilih menu (3, 4, atau 7): ").strip()

    # ------------------------------------------------------------
    # 3. CATAT BARANG MASUK
    # ------------------------------------------------------------
    if pilihan == "3":
        kode = input("Kode SKU: ").strip().upper()

        idx = -1
        for i in range(len(sku)):
            if sku[i] == kode:
                idx = i

        if idx == -1:
            print("Gagal: SKU", kode, "tidak ditemukan.")
        else:
            print("Stok", sku[idx], "saat ini:", data[idx][0])
            jumlah = 0
            while jumlah <= 0:
                teks = input("Jumlah barang masuk (> 0): ").strip()
                if teks.isdecimal() and int(teks) > 0:
                    jumlah = int(teks)
                else:
                    print("Input tidak valid. Masukkan bilangan bulat lebih dari 0.")

            data[idx][0] = data[idx][0] + jumlah
            print("Berhasil: stok", sku[idx], "sekarang", data[idx][0])

    # ------------------------------------------------------------
    # 4. CATAT BARANG KELUAR
    # ------------------------------------------------------------
    elif pilihan == "4":
        kode = input("Kode SKU: ").strip().upper()

        idx = -1
        for i in range(len(sku)):
            if sku[i] == kode:
                idx = i

        if idx == -1:
            print("Gagal: SKU", kode, "tidak ditemukan.")
        else:
            print("Stok", sku[idx], "saat ini:", data[idx][0])
            jumlah = 0
            while jumlah <= 0:
                teks = input("Jumlah barang keluar (> 0): ").strip()
                if teks.isdecimal() and int(teks) > 0:
                    jumlah = int(teks)
                else:
                    print("Input tidak valid. Masukkan bilangan bulat lebih dari 0.")

            # Penjaga: jumlah keluar tidak boleh melebihi stok tersedia
            if jumlah > data[idx][0]:
                print("Ditolak: jumlah keluar", jumlah, "melebihi stok tersedia", data[idx][0])
            else:
                data[idx][0] = data[idx][0] - jumlah
                print("Berhasil: stok", sku[idx], "sekarang", data[idx][0])
                if data[idx][0] < data[idx][1]:
                    print("PERINGATAN: stok di bawah titik pesan ulang (" + str(data[idx][1]) + "). Segera pesan ulang!")

    elif pilihan == "7":
        print("Terima kasih. Program selesai.")
        jalan = False

    else:
        print("Pilihan tidak valid. Pada file ini hanya tersedia menu 3, 4, dan 7.")

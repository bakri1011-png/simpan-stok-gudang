# Kelompok06
# SIMPAN - Pengelolaan Stok Gudang
# Logika Pemrograman

# ---------------------------------------------------------------
# DATA AWAL
# sku  : list kode barang
# data : nested list [stok, reorder_point, harga] untuk tiap SKU
# Indeks sku[i] selalu sejajar dengan data[i].
# ---------------------------------------------------------------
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
    print("1. Tampilkan seluruh stok")
    print("2. Tambah SKU baru")
    print("3. Catat barang masuk")
    print("4. Catat barang keluar")
    print("5. Cari SKU berdasarkan kode")
    print("6. Laporan stok kritis")
    print("7. Keluar")
    print("-" * 44)
    pilihan = input("Pilih menu (1-7): ").strip()

    # ------------------------------------------------------------
    # 1. TAMPILKAN SELURUH STOK
    # ------------------------------------------------------------
    if pilihan == "1":
        print()
        print("No  SKU        Stok   Reorder   Harga (Rp)   Status")
        print("-" * 56)
        for i in range(len(sku)):
            if data[i][0] < data[i][1]:
                status = "KRITIS"
            else:
                status = "Aman"
            harga_teks = f"{data[i][2]:,}".replace(",", ".")
            print(f"{i + 1:<4}{sku[i]:<11}{data[i][0]:<7}{data[i][1]:<10}{harga_teks:<13}{status}")

    # ------------------------------------------------------------
    # 2. TAMBAH SKU BARU
    # ------------------------------------------------------------
    elif pilihan == "2":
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

    # ------------------------------------------------------------
    # 3. CATAT BARANG MASUK
    # ------------------------------------------------------------
    elif pilihan == "3":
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

    # ------------------------------------------------------------
    # 5. CARI SKU BERDASARKAN KODE
    # ------------------------------------------------------------
    elif pilihan == "5":
        kode = input("Kode SKU yang dicari: ").strip().upper()

        idx = -1
        for i in range(len(sku)):
            if sku[i] == kode:
                idx = i

        if idx == -1:
            print("SKU", kode, "tidak ditemukan.")
        else:
            nilai = data[idx][0] * data[idx][2]
            print("SKU            :", sku[idx])
            print("Stok           :", data[idx][0])
            print("Titik pesan    :", data[idx][1])
            print("Harga satuan   : Rp", f"{data[idx][2]:,}".replace(",", "."))
            print("Nilai persedia : Rp", f"{nilai:,}".replace(",", "."))
            if data[idx][0] < data[idx][1]:
                print("Status         : KRITIS")
            else:
                print("Status         : Aman")

    # ------------------------------------------------------------
    # 6. LAPORAN STOK KRITIS (filtering + akumulasi)
    # ------------------------------------------------------------
    elif pilihan == "6":
        kritis = []          # menampung indeks SKU yang stoknya kritis
        total_nilai = 0      # akumulasi nilai persediaan seluruh barang

        for i in range(len(sku)):
            if data[i][0] < data[i][1]:
                kritis.append(i)
            total_nilai = total_nilai + data[i][0] * data[i][2]

        print()
        print("LAPORAN STOK KRITIS")
        print("-" * 44)
        if len(kritis) == 0:
            print("Tidak ada SKU yang stoknya kritis.")
        else:
            for j in range(len(kritis)):
                k = kritis[j]
                kurang = data[k][1] - data[k][0]
                print(f"{sku[k]}  stok {data[k][0]}, titik pesan ulang {data[k][1]} (kurang {kurang})")
            print("-" * 44)
            print("Jumlah SKU kritis:", len(kritis), "dari", len(sku))
        print("Total nilai persediaan: Rp", f"{total_nilai:,}".replace(",", "."))

    # ------------------------------------------------------------
    # 7. KELUAR
    # ------------------------------------------------------------
    elif pilihan == "7":
        print("Terima kasih. Program selesai.")
        jalan = False

    # ------------------------------------------------------------
    # Nomor menu di luar daftar
    # ------------------------------------------------------------
    else:
        print("Pilihan tidak valid. Masukkan angka 1 sampai 7.")

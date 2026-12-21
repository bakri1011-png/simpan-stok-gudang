# BAGIAN 4 - Cari SKU dan Laporan stok kritis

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
    print("5. Cari SKU berdasarkan kode")
    print("6. Laporan stok kritis")
    print("7. Keluar")
    print("-" * 44)
    pilihan = input("Pilih menu (5, 6, atau 7): ").strip()

    # ------------------------------------------------------------
    # 5. CARI SKU BERDASARKAN KODE
    # ------------------------------------------------------------
    if pilihan == "5":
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

    elif pilihan == "7":
        print("Terima kasih. Program selesai.")
        jalan = False

    else:
        print("Pilihan tidak valid. Pada file ini hanya tersedia menu 5, 6, dan 7.")

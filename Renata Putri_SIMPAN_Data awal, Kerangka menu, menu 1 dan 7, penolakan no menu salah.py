# Kelompok01_SIMPAN_Bagian1.py
# BAGIAN 1 - ANGGOTA 1: Data awal, kerangka menu, Menu 1 (tampilkan stok), Menu 7 (keluar)
#
# File ini versi mandiri agar bagian Anda bisa dijalankan sendiri.
# Kode menu di dalamnya identik dengan file utama Kelompok01_SIMPAN.py.
# Menu lain (2-6) tidak ada di file ini.

# ---------------------------------------------------------------
# DATA AWAL (ditanam di dalam program)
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
    print("7. Keluar")
    print("-" * 44)
    pilihan = input("Pilih menu (1 atau 7): ").strip()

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
    # 7. KELUAR
    # ------------------------------------------------------------
    elif pilihan == "7":
        print("Terima kasih. Program selesai.")
        jalan = False

    # ------------------------------------------------------------
    # Nomor menu di luar daftar
    # ------------------------------------------------------------
    else:
        print("Pilihan tidak valid. Pada file ini hanya tersedia menu 1 dan 7.")

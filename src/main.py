"""Antarmuka terminal untuk Aplikasi Kasir Sederhana.
Jalankan dari folder utama proyek:  python -m src.main
"""
from src.kasir import Kasir, format_rupiah


def main():
    kasir = Kasir()
    print("=== APLIKASI KASIR SEDERHANA ===")
    while True:
        print("\n1. Tambah barang\n2. Hapus barang\n3. Lihat total\n4. Bayar & cetak struk\n0. Keluar")
        pilihan = input("Pilih menu: ").strip()
        try:
            if pilihan == "1":
                nama = input("Nama barang : ").strip()
                harga = int(input("Harga       : "))
                jumlah = int(input("Jumlah      : "))
                kasir.tambah_barang(nama, harga, jumlah)
                print("Barang ditambahkan.")
            elif pilihan == "2":
                kasir.hapus_barang(input("Nama barang : ").strip())
                print("Barang dihapus.")
            elif pilihan == "3":
                print("Total sementara:", format_rupiah(kasir.total_bayar()))
            elif pilihan == "4":
                uang = int(input("Uang diterima: "))
                print(kasir.struk(uang))
                kasir = Kasir()
            elif pilihan == "0":
                break
            else:
                print("Menu tidak valid.")
        except (ValueError, KeyError) as e:
            print("Kesalahan:", e)


if __name__ == "__main__":
    main()

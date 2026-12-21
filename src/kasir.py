"""Logika inti Aplikasi Kasir Sederhana."""

BATAS_DISKON = 100_000   # belanja minimal untuk mendapat diskon
PERSEN_DISKON = 10       # besar diskon dalam persen


def hitung_total(harga, jumlah):
    """Menghitung total harga satu jenis barang (harga x jumlah)."""
    if harga < 0:
        raise ValueError("Harga tidak boleh negatif")
    if jumlah <= 0:
        raise ValueError("Jumlah harus lebih dari 0")
    return harga * jumlah


def format_rupiah(angka):
    """Contoh: 20000 -> 'Rp20.000'."""
    return "Rp" + f"{angka:,.0f}".replace(",", ".")


class Kasir:
    def __init__(self):
        self.keranjang = {}  # nama -> {"harga": int, "jumlah": int}

    def tambah_barang(self, nama, harga, jumlah=1):
        total = hitung_total(harga, jumlah)  # sekaligus validasi
        if nama in self.keranjang:
            self.keranjang[nama]["jumlah"] += jumlah
        else:
            self.keranjang[nama] = {"harga": harga, "jumlah": jumlah}
        return total

    def hapus_barang(self, nama):
        if nama not in self.keranjang:
            raise KeyError(f"Barang '{nama}' tidak ada di keranjang")
        del self.keranjang[nama]

    def subtotal(self):
        return sum(b["harga"] * b["jumlah"] for b in self.keranjang.values())

    def diskon(self):
        sub = self.subtotal()
        if sub >= BATAS_DISKON:
            return sub * PERSEN_DISKON // 100
        return 0

    def total_bayar(self):
        return self.subtotal() - self.diskon()

    def bayar(self, uang):
        """Mengembalikan kembalian. Error jika keranjang kosong / uang kurang."""
        if not self.keranjang:
            raise ValueError("Keranjang masih kosong")
        total = self.total_bayar()
        if uang < total:
            raise ValueError("Uang pembayaran kurang")
        return uang - total

    def struk(self, uang=None):
        baris = ["=== STRUK BELANJA ==="]
        for nama, b in self.keranjang.items():
            baris.append(
                f"{nama} x{b['jumlah']} @ {format_rupiah(b['harga'])} = "
                f"{format_rupiah(b['harga'] * b['jumlah'])}"
            )
        baris.append(f"Subtotal : {format_rupiah(self.subtotal())}")
        baris.append(f"Diskon   : {format_rupiah(self.diskon())}")
        baris.append(f"Total    : {format_rupiah(self.total_bayar())}")
        if uang is not None:
            baris.append(f"Bayar    : {format_rupiah(uang)}")
            baris.append(f"Kembali  : {format_rupiah(self.bayar(uang))}")
        return "\n".join(baris)

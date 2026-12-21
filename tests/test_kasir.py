import pytest

from src.kasir import Kasir, hitung_total, format_rupiah


# Skenario 1: contoh pada materi (Rp10.000 x 2 = Rp20.000)
def test_hitung_total_harga_kali_jumlah():
    assert hitung_total(10_000, 2) == 20_000


# Skenario 2: subtotal beberapa barang di keranjang
def test_subtotal_beberapa_barang():
    k = Kasir()
    k.tambah_barang("Mie Instan", 3_500, 4)   # 14.000
    k.tambah_barang("Teh Botol", 5_000, 2)    # 10.000
    assert k.subtotal() == 24_000


# Skenario 3: belanja di bawah batas tidak mendapat diskon
def test_tanpa_diskon_jika_di_bawah_batas():
    k = Kasir()
    k.tambah_barang("Beras", 50_000, 1)
    assert k.diskon() == 0
    assert k.total_bayar() == 50_000


# Skenario 4: belanja >= Rp100.000 mendapat diskon 10%
def test_diskon_10_persen_jika_mencapai_batas():
    k = Kasir()
    k.tambah_barang("Minyak Goreng", 50_000, 2)
    assert k.diskon() == 10_000
    assert k.total_bayar() == 90_000


# Skenario 5: kembalian dihitung benar
def test_kembalian_pembayaran():
    k = Kasir()
    k.tambah_barang("Roti", 10_000, 2)
    assert k.bayar(50_000) == 30_000


# Skenario 6: uang kurang menghasilkan error
def test_uang_kurang_menimbulkan_error():
    k = Kasir()
    k.tambah_barang("Roti", 10_000, 2)
    with pytest.raises(ValueError):
        k.bayar(5_000)


# Skenario 7: jumlah tidak valid ditolak
def test_jumlah_nol_atau_negatif_ditolak():
    with pytest.raises(ValueError):
        hitung_total(10_000, 0)


# Skenario 8: menghapus barang memperbarui total
def test_hapus_barang():
    k = Kasir()
    k.tambah_barang("Roti", 10_000, 2)
    k.tambah_barang("Susu", 15_000, 1)
    k.hapus_barang("Roti")
    assert k.subtotal() == 15_000


# Skenario 9: format rupiah
def test_format_rupiah():
    assert format_rupiah(20_000) == "Rp20.000"

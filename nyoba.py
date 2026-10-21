from models.produk import Produk
from data.data import load_catalog


katalog_toko = load_catalog()
barang_tes = katalog_toko["BRG001"]

print(f"Nama Barang: {barang_tes.nama}")
print(f"Stok Awal: {barang_tes.stok}")
barang_tes.kurangi_stok(3)
print(f"Stok Akhir: {barang_tes.stok}") 
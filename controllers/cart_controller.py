import uuid
from models.cart import Cart, CartItem
from models.produk import Produk
from utils.exception import ItemTidakDitemukan, StokKurang
from data.data import load_catalog


class CartController:
    def __init__(self):
        self.katalog: dict[str, Produk] = load_catalog()
        self.carts: dict[str, Cart] = {}

    def buatKeranjangBaru(self) -> str:
        session_id = str(uuid.uuid4())[:8]
        keranjangBaru = Cart(session_id=session_id)
        self.carts[session_id] = keranjangBaru
        return session_id

    def tambahBarang(self, session_id: str, kode_barang: str, qty: int):
        keranjang = self.carts.get(session_id)
        if not keranjang:
            raise ValueError("Keranjang tidak valid.")

        if kode_barang not in self.katalog:
            raise ItemTidakDitemukan(
                f"Barang dengan kode {kode_barang} tidak di temukan"
            )
        produk = self.katalog[kode_barang]

        if produk.stok < qty:
            raise StokKurang(
                f"Stok {produk.nama} tidak mencukupi ! Sisa: {produk.stok}"
            )
        produk.kurangi_stok(qty)

        itemDiKeranjang = keranjang.items.get(kode_barang)
        if itemDiKeranjang is None:
            keranjang.items[kode_barang] = CartItem(produk=produk, jumlah=qty)
        else:
            itemDiKeranjang.jumlah += qty

    def kurangiBarang(self, session_id: str, kode_barang: str, qty: int):
        keranjang = self.carts.get(session_id)
        if not keranjang:
            raise ValueError("Keranjang tidak Valid.")

        itemDiKeranjang = keranjang.items.get(kode_barang)
        if itemDiKeranjang is None:
            raise ItemTidakDitemukan("Barang Tidak ada di dalam keranjang.")

        if qty > itemDiKeranjang.jumlah:
            raise StokKurang(
                f"item dikeranjang hanya ada {itemDiKeranjang.jumlah} tidak bisa mengurangi sebanyak {qty}"
            )

        produk = self.katalog[kode_barang]
        produk.tambah_stok(qty)

        itemDiKeranjang.jumlah -= qty

        if itemDiKeranjang.jumlah == 0:
            del keranjang.items[kode_barang]

    def checkOut(self, session_id: str):
        keranjang = self.carts.get(session_id)
        if not keranjang:
            raise ValueError("Kerangjang Tidak Valid.")

        if not keranjang.items:
            raise ValueError("Keranjang Masih kosong, tidak bisa Checkout.")

        del self.carts[session_id]
        return keranjang

    def hapusKeranjang(self, session_id: str):
        keranjang = self.carts.get(session_id)
        if not keranjang:
            raise ValueError("Keranjang tidak ditemukan")

        for item in keranjang.items.values():
            produk = self.katalog[item.produk.id]
            produk.tambah_stok(item.jumlah)
        del self.carts[session_id]

    def pembayaran(self, bayar: int, total: int) -> int:
        if bayar < total:
            raise ValueError(f"Uang kurang Rp{total - bayar}.")
        return bayar - total

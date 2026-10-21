from dataclasses import dataclass

@dataclass
class Produk:
    id:str
    nama:str
    kategori:str
    harga:int
    stok:int

    def kurangi_stok(self,jumlah:int):
        self.stok -= jumlah
    
    def tambah_stok(self,jumlah:int):
        self.stok += jumlah
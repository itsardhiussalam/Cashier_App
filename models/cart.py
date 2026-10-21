from dataclasses import dataclass, field
from models.produk import Produk

@dataclass
class Cart:
    session_id:str
    items:dict[str, CartItem] = field(default_factory=dict)
    
    def get_total(self)->int:
        total = 0
        for item in self.items.values():
            total += item.get_subtotal()    
        return total


@dataclass
class CartItem:
    produk:Produk
    jumlah:int

    def get_subtotal(self)->int:
        return self.produk.harga * self.jumlah


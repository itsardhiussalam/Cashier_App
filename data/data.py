from models.produk import Produk

CATALOG_BARANG = {
    "BRG001": Produk("BRG001", "Keyboard Mechanical RGB", "Keyboard", 450000, 15),
    "BRG002": Produk("BRG002", "Mouse Wireless", "Mouse", 150000, 25),
    "BRG003": Produk("BRG003", "Mousepad XL", "Aksesoris", 85000, 30),
    "BRG004": Produk("BRG004", "Headset Gaming", "Audio", 375000, 12),
    "BRG005": Produk("BRG005", "Webcam Full HD 1080p", "Kamera", 320000, 10),
    "BRG006": Produk("BRG006", "Monitor 24 inch IPS", "Monitor", 1850000, 8),
    "BRG007": Produk("BRG007", "Flashdisk 64GB", "Penyimpanan", 95000, 40),
    "BRG008": Produk("BRG008", "SSD 512GB", "Penyimpanan", 650000, 18),
    "BRG009": Produk("BRG009", "USB Hub 4 Port", "Aksesoris", 75000, 20),
    "BRG010": Produk("BRG010", "Speaker Bluetooth", "Audio", 280000, 14),
}


def load_catalog() -> dict:
    return CATALOG_BARANG.copy()
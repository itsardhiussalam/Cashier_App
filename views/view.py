import os
import subprocess
from controllers.cart_controller import CartController
from utils.exception import StokKurang, ItemTidakDitemukan


class View:
    def __init__(self, controller: CartController):
        self.controller = controller

    def clear_layar(self):
        command = "cls" if os.name == "nt" else "clear"
        subprocess.run(command, shell=True)

    def run(self):
        while True:
            self.clear_layar()
            print("======== Cashier App ========")
            print(" 1.Daftar Barang")
            print(" 2.Transaksi Baru")
            print(" 3.View Cart")
            print(" 4.Exit")
            print("==========================")

            pilihan = input("Pilih Menu: ").strip()

            if pilihan == "1":
                self.tampilkan_daftar_barang()

            elif pilihan == "2":
                session_id = self.controller.buatKeranjangBaru()
                self.menu_keranjang(session_id)

            elif pilihan == "3":
                self.viewCart()

            elif pilihan == "4":
                print("Exit from App ....")
                break
            else:
                input("Pilihan tidak valid.")

    def viewCart(self):
        while True:
            self.clear_layar()
            print(f"{'='*7} Daftar Keranjang {'='*7}")

            if not self.controller.carts:
                input("Tidak ada Keranjang tersimpan, Tekan enter untuk kembali ...")
                return

            for session_id, keranjang in self.controller.carts.items():
                jumlahJenisBarang = len(keranjang.items)
                totalHargaBarang = keranjang.get_total()
                print(
                    f"-> ID: [{session_id}] | Isi: {jumlahJenisBarang} macam barang | Total: Rp{totalHargaBarang}"
                )

            print("\nPilih Menu: ")
            print(" 1.Pilih Keranjang")
            print(" 2.Hapus Keranjang")
            print(" 3.kembali Ke Menu")
            pilihan = input("pilih: ").strip()

            if pilihan == "1":
                print("\nKeranjang yang ingin di pilih")
                sid = input("Masukkan ID Keranjang: ").strip()
                if sid in self.controller.carts:
                    self.menu_keranjang(sid)
                else:
                    input("Keranjan tidak di temukan, Tekan ENTER untuk mengulang...")

            elif pilihan == "2":
                print("\nKeranjang yang ingin di hapus")
                sid = input("Masukkan ID Keranjang: ").strip()
                if sid in self.controller.carts:
                    self.controller.hapusKeranjang(sid)
                else:
                    input("Keranjan tidak di temukan, Tekan ENTER untuk mengulang...")
            elif pilihan == "3":
                return
            else:
                input("Pilihan tidak valid, Tekan ENTER untuk mengulang...")

    def tampilkan_daftar_barang(self):
        self.clear_layar()
        print("============= Katalog Barang ==============")
        print(
            f"{'Kode':<8} | {'Nama Barang':<25} | {'Kategori':<12} | {'Harga':<10} | {'Stok'}"
        )
        print("-" * 75)

        for barang in self.controller.katalog.values():
            print(
                f"{barang.id:<8} | {barang.nama:<25} | {barang.kategori:<12} | Rp{barang.harga:<8} | {barang.stok}"
            )

        input("\n Tekan Enter untuk kembali ke Menu Utama... ")

    def menu_keranjang(self, session_id: str):
        while True:
            self.clear_layar()
            print(f"========== KERANGJANG SAAT INI [{session_id}] ===========")
            keranjang = self.controller.carts.get(session_id)

            if not keranjang or not keranjang.items:
                print("Keranjang Kosong")
            else:
                print(f"{'Kode':<8} | {'Nama Barang':<25} | {'Qty':<4} | {'Subtotal'}")
                print("-" * 55)
                for kode, item in keranjang.items.items():
                    print(
                        f"{kode:<8} | {item.produk.nama:<25} | {item.jumlah:<4} | Rp{item.get_subtotal()}"
                    )
                print("-" * 55)
                print(f"Total Belanja Sementara: Rp{keranjang.get_total()}")

            print("\nMenu Transaksi:")
            print("1. Tambah Barang")
            print("2. Kurangi Barang")
            print("3. Simpan & Tutup Keranjang Sementara")
            print("4. Checkout & Print Struk")
            pilihan = input("Pilih menu: ").strip()

            if pilihan == "1":
                self.tambah_barang_view(session_id)
            elif pilihan == "2":
                self.kurangi_barang_view(session_id)
            elif pilihan == "3":
                break
            elif pilihan == "4":
                if not keranjang or not keranjang.items:
                    input("\nKeranjang kosong! Tidak bisa checkout. Tekan Enter...")
                else:
                    berhasil = self.proses_checkout(session_id)

                    if berhasil:
                        break
            else:
                input("Pilihan tidak valid. Tekan Enter...")

    def tambah_barang_view(self, session_id: str):
        kode = input("Masukkan Kode Barang (misal: BRG001): ").strip().upper()

        if not kode:
            input("\n [ERROR] - kode barang tidak terinput")
            return

        try:
            qty = int(input("Masukkan Jumlah: "))
            if qty <= 0:
                raise ValueError("Jumlah harus lebih dari 0.")
            self.controller.tambahBarang(session_id, kode, qty)
            input("\n[SUKSES] Barang masuk ke keranjang! Tekan Enter...")

        except ValueError:
            input("\n[ERROR] Input jumlah harus berupa angka. Tekan Enter...")
        except (StokKurang, ItemTidakDitemukan) as e:
            input(f"\n[Gagal] {e} Tekan Enter untuk kembali...")

    def kurangi_barang_view(self, session_id: str):
        kode = input("Masukkan Kode Barang yang ingin dikurangi: ").strip().upper()
        keranjang = self.controller.carts.get(session_id)

        if not keranjang:
            input("\n [ERROR] - keranjang tidak valid")
            return

        if kode not in keranjang.items:
            input("\n [ERROR] - kode barang tidak valid")
            return

        try:
            qty = int(input("Masukkan Jumlah yang ditarik: "))
            self.controller.kurangiBarang(session_id, kode, qty)
            input("\n[SUKSES] Barang berhasil dikurangi. Tekan Enter...")
        except ValueError as e:
            input(f"\n[ERROR] {e} Tekan Enter...")

    def proses_checkout(self, session_id: str) -> bool:
        keranjang = self.controller.carts.get(session_id)
        if not keranjang or not keranjang.items:
            input("\n[ERROR] Keranjang kosong. Tidak bisa checkout. Tekan Enter...")
            return False

        total = keranjang.get_total()

        try:
            bayar = int(
                input(f"Total belanja Rp{total}. Masukkan jumlah uang dibayar: ")
            )
        except ValueError:
            input("\n[ERROR] Jumlah bayar harus berupa angka. Tekan Enter...")
            return False

        try:
            kembalian = self.controller.pembayaran(bayar=bayar, total=total)
        except ValueError as e:
            input(f"\n[ERROR] {e} Transaksi dibatalkan. Tekan Enter...")
            return False

        keranjang = self.controller.checkOut(session_id)

        self.clear_layar()
        print("======================================")
        print("           STRUK PEMBELIAN            ")
        print("======================================")
        print(f"ID Transaksi : {keranjang.session_id}")
        print("-" * 38)
        for item in keranjang.items.values():
            print(f"{item.produk.nama}")
            print(f"{item.jumlah} x Rp{item.produk.harga} = Rp{item.get_subtotal()}")
        print("-" * 38)
        print(f"Total        : Rp{total}")
        print(f"Dibayar      : Rp{bayar}")
        print(f"Kembalian    : Rp{kembalian}")
        print("======================================")
        print("   Terima Kasih Atas Kunjungan Anda ")
        print("======================================")
        input("\nTekan Enter untuk kembali ke Menu Utama...")
        return True

class PesananMakanan:
    def __init__(self, nama_menu, harga, jumlah):
        self.nama_menu = nama_menu
        self.harga = harga
        self.jumlah = jumlah

    # Menghitung total harga
    def hitung_total(self):
        return self.harga * self.jumlah

    # Proses pembayaran
    def proses_pembayaran(self):
        print(f"Memproses pembayaran untuk {self.nama_menu}")

    # Simpan ke database
    def simpan_pesanan(self):
        print(f"Menyimpan pesanan {self.nama_menu} ke database")

    # Cetak struk
    def cetak_struk(self):
        print(f"Mencetak struk untuk {self.nama_menu}")


# Main Program
pesanan = PesananMakanan("Burger", 25000, 2)

print("===== SISTEM NON-SOLID =====")
print("Menu:", pesanan.nama_menu)
print("Total:", pesanan.hitung_total())

pesanan.proses_pembayaran()
pesanan.simpan_pesanan()
pesanan.cetak_struk()
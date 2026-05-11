from abc import ABC, abstractmethod


# ======================
# S — Single Responsibility Principle (SRP)
# Class Pesanan hanya bertugas menyimpan data pesanan
# ======================
class Pesanan:
    def __init__(self, nama_menu, harga, jumlah):
        self.nama_menu = nama_menu
        self.harga = harga
        self.jumlah = jumlah


# ======================
# S — SRP
# Class ini hanya menghitung total pesanan
# ======================
class KalkulatorPesanan:
    @staticmethod
    def hitung_total(pesanan):
        return pesanan.harga * pesanan.jumlah


# ======================
# S — SRP
# Class ini hanya menangani pembayaran
# ======================
class PembayaranService:
    def proses_pembayaran(self, pesanan):
        print(f"Memproses pembayaran untuk {pesanan.nama_menu}")


# ======================
# I — Interface Segregation Principle 
# D — Dependency Inversion Principle 
# ======================
class RepositoryPesanan(ABC):
    @abstractmethod
    def simpan(self, pesanan):
        pass


# ======================
# O — Open/Closed Principle 
# L — Liskov Substitution Principle 
# ======================
class SQLiteRepository(RepositoryPesanan):
    def simpan(self, pesanan):
        print(f"Menyimpan pesanan {pesanan.nama_menu} ke SQLite")


class MySQLRepository(RepositoryPesanan):
    def simpan(self, pesanan):
        print(f"Menyimpan pesanan {pesanan.nama_menu} ke MySQL")


# ======================
# S — SRP
# Class ini hanya mencetak struk
# ======================
class StrukService:
    def cetak_struk(self, pesanan):
        print(f"Mencetak struk untuk {pesanan.nama_menu}")


# ======================
# MAIN PROGRAM
# ======================
pesanan = Pesanan("Burger", 25000, 2)

kalkulator = KalkulatorPesanan()
pembayaran = PembayaranService()

# ======================
# D — DIP
# ======================
database = SQLiteRepository()

struk = StrukService()

print("\n===== SISTEM SOLID =====")
print("Menu:", pesanan.nama_menu)
print("Total:", kalkulator.hitung_total(pesanan))

pembayaran.proses_pembayaran(pesanan)
database.simpan(pesanan)
struk.cetak_struk(pesanan)
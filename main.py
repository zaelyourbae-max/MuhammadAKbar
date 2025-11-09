class Karyawan:
    def __init__(self, nama, gaji):
        self.nama = nama
        self.gaji = gaji

    def hitung_bonus(self):
        return 0

class KaryawanTetap(Karyawan):
    def hitung_bonus(self):
        return self.gaji * 0.10

class KaryawanKontrak(Karyawan):
    def hitung_bonus(self):
        return self.gaji * 0.05

# Daftar karyawan
daftar_karyawan = [
    KaryawanTetap("Budi", 8_000_000),
    KaryawanKontrak("Sita", 6_000_000)
]

total_bonus = 0
for karyawan in daftar_karyawan:
    bonus = karyawan.hitung_bonus()
    total_bonus += bonus
    print(f"{karyawan.nama} mendapatkan bonus sebesar Rp{bonus:,.0f}")

print(f"\nTotal bonus semua karyawan: Rp{total_bonus:,.0f}")

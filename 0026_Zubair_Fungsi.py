import math

# a. Fungsi menghitung luas persegi panjang
def luas_persegi_panjang(panjang, lebar):
    return panjang * lebar

# b. Fungsi menghitung volume balok
def volume_balok(panjang, lebar, tinggi):
    return panjang * lebar * tinggi

# c. Fungsi menghitung luas lingkaran
def luas_lingkaran(jari_jari):
    return math.pi * jari_jari ** 2

# d. Fungsi menghitung volume bola
def volume_bola(jari_jari):
    return (4/3) * math.pi * jari_jari ** 3

# Program utama
print("=== PROGRAM PERHITUNGAN ===")

# a. Luas persegi panjang
print("\n--- Luas Persegi Panjang ---")
panjang = float(input("Masukkan panjang: "))
lebar = float(input("Masukkan lebar: "))
hasil_luas_pp = luas_persegi_panjang(panjang, lebar)
print("Luas persegi panjang =", hasil_luas_pp)

# b. Volume balok
print("\n--- Volume Balok ---")
panjang = float(input("Masukkan panjang: "))
lebar = float(input("Masukkan lebar: "))
tinggi = float(input("Masukkan tinggi: "))
hasil_volume_balok = volume_balok(panjang, lebar, tinggi)
print("Volume balok =", hasil_volume_balok)

# c. Luas lingkaran
print("\n--- Luas Lingkaran ---")
jari_jari = float(input("Masukkan jari-jari: "))
hasil_luas_lingkaran = luas_lingkaran(jari_jari)
print("Luas lingkaran =", hasil_luas_lingkaran)

# d. Volume bola
print("\n--- Volume Bola ---")
jari_jari = float(input("Masukkan jari-jari: "))
hasil_volume_bola = volume_bola(jari_jari)
print("Volume bola =", hasil_volume_bola)

## PERCOBAAN FUNGSI# PENUGASAN PRAKTIKUM FUNGSI
import math

# a. Fungsi menghitung luas persegi panjang
def luas_persegi_panjang(panjang, lebar):
    return panjang * lebar

# b. Fungsi menghitung volume balok
def volume_balok(panjang, lebar, tinggi):
    return panjang * lebar * tinggi

# c. Fungsi menghitung luas lingkaran
def luas_lingkaran(jari_jari):
    return math.pi * jari_jari ** 2

# d. Fungsi menghitung volume bola
def volume_bola(jari_jari):
    return (4/3) * math.pi * jari_jari ** 3

# Program utama
print("=== PROGRAM PERHITUNGAN ===")

# a. Luas persegi panjang
print("\n--- Luas Persegi Panjang ---")
panjang = float(input("Masukkan panjang: "))
lebar = float(input("Masukkan lebar: "))
hasil_luas_pp = luas_persegi_panjang(panjang, lebar)
print("Luas persegi panjang =", hasil_luas_pp)

# b. Volume balok
print("\n--- Volume Balok ---")
panjang = float(input("Masukkan panjang: "))
lebar = float(input("Masukkan lebar: "))
tinggi = float(input("Masukkan tinggi: "))
hasil_volume_balok = volume_balok(panjang, lebar, tinggi)
print("Volume balok =", hasil_volume_balok)

# c. Luas lingkaran
print("\n--- Luas Lingkaran ---")
jari_jari = float(input("Masukkan jari-jari: "))
hasil_luas_lingkaran = luas_lingkaran(jari_jari)
print("Luas lingkaran =", hasil_luas_lingkaran)

# d. Volume bola
print("\n--- Volume Bola ---")
jari_jari = float(input("Masukkan jari-jari: "))
hasil_volume_bola = volume_bola(jari_jari)
print("Volume bola =", hasil_volume_bola)

## PERCOBAAN FUNGSI

## --- MEMBUAT FUNGSI ---
def hello_world():
    # menampilkan hello world
    print("hello world")
    print("Kepada Zubair ")
    print("Dan juga kepada Aqwam")

hello_world()

## --- Fungsi dengan argumen ---
## def nama_fungsi(argumen):
#     Badan fungsi
def hello_world(nama):
    # fungsi hello world menerima satu argumen
    print(f"Selamat datang di Dunia, {nama}")

hello_world("zubair")

def tambah(angka_1, angka_2):
    # fungsi tambah menerima dua argumen
    hasil = angka_1 + angka_2
    print(f"{angka_1} + {angka_2} = {hasil}")

tambah(1, 10)

def say_hi(list_peserta):
    # fungsi say_hi menerima satu argumen berupa list
    data_peserta = list_peserta.copy()
    for peserta in data_peserta:
        print(f"Selamat datang {peserta}")

kumpulan_mahasiswa = ["ibud", "nono", "Joko"]
say_hi(kumpulan_mahasiswa)


# fungsi kuadrat
def kuadrat(input_angka):
    output_kuadrat = input_angka ** 2
    return output_kuadrat

y = kuadrat(5)
print(y)
print(kuadrat(6))
z = 10 + kuadrat(7)
print(z)

def fungsi_tambah(angka_1, angka_2):
    # fungsi return dengan multi input
    return angka_1 + angka_2

a = fungsi_tambah(10, 8)
print(a)

def operasi_matematika(angka_1, angka_2):
    tambah = angka_1 + angka_2
    kurang = angka_1 - angka_2
    kali = angka_1 * angka_2
    bagi = angka_1 / angka_2
    return tambah, kurang, kali, bagi

k, l, m, n = operasi_matematika(9, 5)
print(f"Hasil tambah = {k}")
print(f"Hasil kurang = {l}")
print(f"Hasil kali = {m}")
print(f"Hasil bagi = {n}")

# contoh 
def say_hello(nama="Ojul"):
    print(f"Hello {nama}")

say_hello("Ucup")
say_hello()

# contoh 2
def sapa_dia(nama, pesan="Apa kabar?"):
    # satu input biasa, dan satu default argument
    print(f"hai {nama}, {pesan}")

sapa_dia("Nanda", "Selamat pagi")
sapa_dia("Budi")

# contoh 3
def hitung_pangkat(angka, pangkat):
    hasil = angka ** pangkat
    return hasil

print(hitung_pangkat(2, 4))
hasil = hitung_pangkat(pangkat=3, angka=5)
print(hasil)

# contoh 4
def faktorial(input_1=1, input_2=2, input_3=3, input_4=4):
    hasil = input_1 * input_2 * input_3 * input_4
    return hasil

print(faktorial())
print(faktorial(input_3=10))



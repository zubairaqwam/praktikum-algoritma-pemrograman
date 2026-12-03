# import datetime

# mahasiswa1 = {
#     "nama": "Ucup Surucup",
#     "nim": "19022001",
#     "sks_lulus": 130,
#     "beasiswa": False,
#     "lahir": datetime.datetime(2001, 4, 10)  # tahun, bulan, tanggal
# }

# mahasiswa2 = {
#     "nama": "Azan Magrib",
#     "nim": "19022002",
#     "sks_lulus": 140,
#     "beasiswa": True,
#     "lahir": datetime.datetime(2002, 10, 10)
# }

# mahasiswa3 = {
#     "nama": "Slamet Dunia Akhirat",
#     "nim": "19022003",
#     "sks_lulus": 100,
#     "beasiswa": True,
#     "lahir": datetime.datetime(1977, 5, 10)
# }

# data_mahasiswa = {
#     "MAH001": mahasiswa1,
#     "MAH002": mahasiswa2,
#     "MAH003": mahasiswa3,
# }

# print(f"{'KEY':<6} {'Nama':<6} {'SKS':<3} {'Beasiswa':<9} {'Lahir':<10}")
# print("-" * 50)

# for mahasiswa in data_mahasiswa:
#     KEY = mahasiswa
#     NAMA = data_mahasiswa[KEY]["nama"]
#     NIM = data_mahasiswa[KEY]["nim"]
#     SKS = data_mahasiswa[KEY]["sks_lulus"]
#     BEASISWA = data_mahasiswa[KEY]["beasiswa"]
#     LAHIR = data_mahasiswa[KEY]["lahir"].strftime("%x")
#     print(f"{KEY:<6} {NAMA:<17} {SKS:<3} {BEASISWA:<9} {LAHIR:<10}")

# import datetime

# mahasiswa_template = {
#     "nama": "nama",
#     "nim": "00000000",
#     "sks_lulus": 0,
#     "lahir": datetime.datetime(1111, 1, 11)
# }

# data_mahasiswa = {}

# print(f"{'SELAMAT DATANG':^20}")
# print(f"{'DATA MAHASISWA':^20}")
# print("-" * 20)

# mahasiswa = dict.fromkeys(mahasiswa_template.keys())
# print(mahasiswa)

# mahasiswa["nama"] = input("Nama Mahasiswa: ")
# mahasiswa["nim"] = input("NIM Mahasiswa: ")
# mahasiswa["sks_lulus"] = int(input("SKS Lulus: "))
# TAHUN_LAHIR = int(input("Tahun lahir (YYYY): "))
# BULAN_LAHIR = int(input("Bulan lahir (1-12): "))
# TANGGAL_LAHIR = int(input("Tanggal lahir (1-31): "))
# mahasiswa["lahir"] = datetime.datetime(TAHUN_LAHIR, BULAN_LAHIR, TANGGAL_LAHIR)

# print(mahasiswa)

import datetime

# template dictionary buku
buku_template = {
    "judul": "",
    "penulis": "",
    "tahun_terbit": 0,
    "tgl_terakhir_pinjam": None,
    "status": "TERSEDIA"
}

# multi-keys: key berupa tuple (kode kategori, nomor urut)
# nesting: value berupa dictionary berisi detail buku
data_buku = {}

while True:
    print(f"\n{'SISTEM PERPUSTAKAAN':^30}")
    print("-" * 30)
    print("1. Tambah buku")
    print("2. Tampilkan buku")
    print("3. Keluar")
    pilihan = input("Pilih menu (1/2/3): ")

    if pilihan == "1":
        buku = dict.fromkeys(buku_template.keys())

        KODE_KATEGORI = input("Kode kategori (contoh: TEK): ").upper()
        NOMOR = len([k for k in data_buku if k[0] == KODE_KATEGORI]) + 1
        KEY = (KODE_KATEGORI, NOMOR)

        buku["judul"] = input("Judul buku: ")
        buku["penulis"] = input("Penulis: ")
        buku["tahun_terbit"] = int(input("Tahun terbit: "))

        PINJAM = input("Tanggal terakhir pinjam (YYYY-MM-DD, kosongkan jika belum pernah): ")
        if PINJAM == "":
            buku["tgl_terakhir_pinjam"] = None
        else:
            buku["tgl_terakhir_pinjam"] = datetime.datetime.strptime(PINJAM, "%Y-%m-%d")

        STATUS = input("Status (1 = Tersedia, 2 = Tidak): ")
        buku["status"] = "TERSEDIA" if STATUS == "1" else "TIDAK"

        data_buku[KEY] = buku
        print(f"Buku berhasil ditambahkan dengan KEYS {KEY}")

    elif pilihan == "2":
        print(f"\n{'KEYS':<10} {'Judul Buku':<22} {'Penulis':<16} {'Tahun':<6} {'Terakhir Pinjam':<16} {'Status':<9}")
        print("-" * 84)
        for KEY in data_buku:
            KODE = f"{KEY[0]}-{KEY[1]:03d}"
            JUDUL = data_buku[KEY]["judul"]
            PENULIS = data_buku[KEY]["penulis"]
            TAHUN = data_buku[KEY]["tahun_terbit"]
            TGL = data_buku[KEY]["tgl_terakhir_pinjam"]
            TGL = "-" if TGL is None else TGL.strftime("%d-%m-%Y")
            STATUS = data_buku[KEY]["status"]
            print(f"{KODE:<10} {JUDUL:<22} {PENULIS:<16} {TAHUN:<6} {TGL:<16} {STATUS:<9}")

    elif pilihan == "3":
        break

    else:
        print("Pilihan tidak valid")

print("\nAkhir dari program, terima kasih")
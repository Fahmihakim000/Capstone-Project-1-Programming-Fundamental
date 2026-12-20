# CAPSTONE PROJECT MODULE 1 : Programming Fundamental Python
# Topic         : Manajemen Data Pasien Rumah Sakit
# Created by    : Alwy Fahmi

# Primary Key = ID Pasien

# DATABASE [ID/Medical Record, Nama, Tangal Lahir, Umur, Tanggal Konsul Terakhir, Diagnosis]
data_pasien = [
    ["MR001", "Putra Budi", "15-05-2001", 0, "30-10-2024", "Patah tulang"],
    ["MR002", "Rudi Guna", "10-11-1991", 0, "04-07-2021", "Diabetes"],
    ["MR003", "Dinda Ayu", "22-08-1997", 0, "01-01-2026", "Asma"],
    ["MR004", "Putra Andi", "15-05-2001", 0, "03-03-2025", "Demam"],
    ["MR005", "Farhan Imam", "22-08-1997", 0, "-", "Belum konsultasi dokter"]
]

from datetime import datetime

def hitung_umur(tanggal_lahir):
    tanggal_lahir = datetime.strptime(tanggal_lahir, "%d-%m-%Y").date()

    hari_ini = datetime.now().date()
    umur = hari_ini.year - tanggal_lahir.year
    if (hari_ini.month, hari_ini.day) < (tanggal_lahir.month, tanggal_lahir.day):
        umur -= 1
    return umur

for pasien in data_pasien:
    pasien[3] = hitung_umur(pasien[2])

def menu_utama():
    while True:
        try:
            menu = int(input("""
MENU UTAMA
1. Menu Data Pasien
2. Menu Pendaftaran
3. Menu Ubah Data Pasien
4. Menu Hapus Data Pasien
5. Keluar dari Program

Masukkan angka menu: """))
        except ValueError:
            print("Masukan harus berupa angka!")
            continue
        if menu == 1:
            menu_read()
        elif menu == 2:
            menu_pendaftaran()
        elif menu == 3:
            menu_update()
        elif menu == 4:
            menu_delete()
        elif menu == 5:
            if konfirmasi("Perubahan data selama sesi ini akan hilang. \nApakah Anda yakin keluar dari program? (ya/tidak): "):
                print("\nTerima kasih telah menggunakan program ini!\n")
                break
        else:
            print("Menu tidak tersedia! Masukkan angka 1-5.")

def konfirmasi(pesan):
    while True:
        jawaban = input(pesan).lower().strip()
        if jawaban == "ya":
            return True
        elif jawaban == "tidak":
            return False
        else:
            print("Masukkan jawaban 'ya' atau 'tidak'!")

def menu_read():
    while True:
        try:
            menu = int(input("""
MENU DATA PASIEN
1. Menampilkan Seluruh Data Pasien
2. Mencari Data Pasien Berdasarkan ID
3. Mencari Data Pasien Berdasarkan Nama
4. Mencari Data Pasien Berdasarkan Tanggal Lahir
5. Melihat Data Statistik
6. Kembali ke Menu Utama

Masukkan angka menu: """))
        
        except ValueError:
            print("Masukan harus berupa angka!")
            continue
        if menu == 1:
            seluruh_pasien()
        elif menu == 2:
            data_id()
        elif menu == 3:
            data_nama()
        elif menu == 4:
            data_tanggal_lahir()
        elif menu == 5:
            statistik()
        elif menu == 6:
            if konfirmasi("Kembali ke Menu Utama? (ya/tidak): "):
                break
        else:
            print("Menu tidak tersedia! Masukkan angka 1-6.")

def seluruh_pasien():
    if len(data_pasien) == 0:
        print("\nBelum ada data pasien.")
        return

    print("\nDATA SELURUH PASIEN") 
    print(f"{'ID':<8}| {'Nama':<15}| {'Tgl Lahir':<12}| {'Umur':<6}| {'Konsul Terakhir'}")

    for pasien in data_pasien:
        pasien[3] = hitung_umur(pasien[2])
        print(f"{pasien[0]:<8}| {pasien[1]:<15}| {pasien[2]:<12}| {pasien[3]:<6}| {pasien[4]}")

def data_id():
    if len(data_pasien) == 0:
        print("\nBelum ada data pasien.")
        return

    cari_pasien = input("\nMasukkan ID pasien: ").upper().strip()
    index = cari_index(cari_pasien)
    if index != -1:
        print("\nDATA PASIEN DITEMUKAN")
        tampilkan_detail(data_pasien[index])
    else:
        print("\nID pasien tidak ditemukan!")

def cari_index(patient_id):
    for index, pasien in enumerate(data_pasien):
        if patient_id.upper().strip() == pasien[0]:
            return index
    return -1

def tampilkan_detail(pasien):
    umur = hitung_umur(pasien[2])
    print("")
    print(f"ID Pasien       : {pasien[0]}")
    print(f"Nama Pasien     : {pasien[1]}")
    print(f"Tanggal Lahir   : {pasien[2]}")
    print(f"Umur            : {umur} tahun")
    print(f"Tanggal Konsul  : {pasien[4]}")
    print(f"Diagnosis       : {pasien[5]}")

def data_nama():
    if len(data_pasien) == 0:
        print("\nBelum ada data pasien.")
        return

    hasil_pencarian = []
    cari_pasien = input("\nMasukkan nama pasien: ").lower().strip()
    if cari_pasien == "":
        print("\nNama pasien tidak boleh kosong!")
        return
    for pasien in data_pasien:
        if cari_pasien in pasien[1].lower():
            hasil_pencarian.append(pasien)
    if len(hasil_pencarian) > 0:
        print("\nDATA PASIEN DITEMUKAN")
        for pasien in hasil_pencarian:
            tampilkan_detail(pasien)
    else:
        print("\nNama pasien tidak ditemukan!")

def data_tanggal_lahir():
    if len(data_pasien) == 0:
        print("\nBelum ada data pasien.")
        return

    cari_tanggal = input_tanggal("\nMasukkan tanggal lahir (DD-MM-YYYY): ")

    hasil_pencarian = []
    for pasien in data_pasien:
        if pasien[2] == cari_tanggal:
            hasil_pencarian.append(pasien)
    if len(hasil_pencarian) > 0:
        print("\nDATA PASIEN DITEMUKAN")
        for pasien in hasil_pencarian:
            tampilkan_detail(pasien)
    else:
        print("\nPasien dengan tanggal lahir tersebut tidak ditemukan!")

def input_tanggal(pesan):
    while True:
        tanggal = input(pesan).strip()
        try:
            tanggal_valid = datetime.strptime(tanggal, "%d-%m-%Y").date()
            if tanggal_valid.strftime("%d-%m-%Y") != tanggal:
                print("Format tanggal harus DD-MM-YYYY!")
                continue
            if tanggal_valid > datetime.now().date():
                print("Tanggal tidak boleh melebihi hari ini!")
                continue
            return tanggal
        except ValueError:
            print("Tanggal tidak valid! Gunakan format DD-MM-YYYY.")

def statistik():
    total_pasien = len(data_pasien)
    konsultasi = []
    for pasien in data_pasien:
        if pasien[4] != "-":
            konsultasi.append("sudah")
        else:
            konsultasi.append("belum")
    print(f"""
STATISTIK PASIEN RUMAH SAKIT
Total Pasien Terdaftar      : {total_pasien} pasien
Pasien Sudah Konsultasi     : {konsultasi.count("sudah")} pasien
Pasien Belum Konsultasi     : {konsultasi.count("belum")} pasien""")

def menu_pendaftaran():
    while True:
        try:
            menu = int(input("""
MENU PENDAFTARAN
1. Pendaftaran Konsultasi Dokter
2. Pendaftaran Pasien Baru
3. Kembali ke Menu Utama

Masukkan angka menu: """))
        except ValueError:
            print("Masukan harus berupa angka!")
            continue
        if menu == 1:
            menu_konsultasi()
        elif menu == 2:
            menu_create()
        elif menu == 3:
            if konfirmasi("Kembali ke Menu Utama? (ya/tidak): "):
                break
        else:
            print("Menu tidak tersedia! Masukkan angka 1-3.")

def menu_konsultasi():
    if len(data_pasien) == 0:
        print("\nBelum ada data pasien.")
        return

    print("\nPENDAFTARAN KONSULTASI DOKTER")
    seluruh_pasien()

    cari_pasien = input("\nMasukkan ID pasien yang akan berkonsultasi: ").upper().strip()
    index = cari_index(cari_pasien)
    if index == -1:
        print("\nID pasien tidak ditemukan!")
        return

    pasien = data_pasien[index]
    proses_antrean(pasien)

nomor_antrian = 100

def proses_antrean(pasien):
    global nomor_antrian
    nomor_antrian += 1

    tanggal_hari_ini = datetime.now().strftime("%d-%m-%Y")
    pasien[4] = tanggal_hari_ini

    print(f"""
KONFIRMASI PENDAFTARAN KONSULTASI
ID Pasien       : {pasien[0]}
Nama Pasien     : {pasien[1]}
Nomor Antrean   : Q{nomor_antrian:03d}
Tanggal Konsul  : {pasien[4]}

Pendaftaran konsultasi berhasil!""")

def menu_create():
    print("\nPENDAFTARAN PASIEN BARU")
    while True:
        nama = input("Masukkan nama pasien: ").strip()
        if nama == "":
            print("Nama pasien tidak boleh kosong!")
        else:
            nama = nama.title()
            break
    
    tanggal_lahir = input_tanggal("Masukkan tanggal lahir (DD-MM-YYYY): ")

    for pasien in data_pasien:
        if (pasien[1].lower() == nama.lower() and pasien[2] == tanggal_lahir):
            print("\nDATA DUPLIKAT DITEMUKAN!")
            print("Pasien dengan nama dan tanggal lahir tersebut sudah terdaftar.")
            print("\nDATA PASIEN TERDAFTAR")
            tampilkan_detail(pasien)
            print("\nPendaftaran pasien dibatalkan.")
            print("Silakan menggunakan Menu Ubah Data Pasien.")
            return

    patient_id = id_baru()
    umur = hitung_umur(tanggal_lahir)
    tanggal_konsul = "-"
    diagnosis = "Belum konsultasi dokter"

    print(f"""\nKONFIRMASI DATA PASIEN
ID Pasien       : {patient_id}
Nama Pasien     : {nama}
Tanggal Lahir   : {tanggal_lahir}
Umur            : {umur} tahun
Konsul Terakhir : {tanggal_konsul}
Diagnosis       : {diagnosis}""")

    while True:
        try:
            pilihan = int(input("""
KONFIRMASI PENDAFTARAN
1. Simpan Data Pasien
2. Simpan Data dan Ambil Antrean
3. Batalkan Pendaftaran

Masukkan angka menu: """))
        except ValueError:
            print("Masukan harus berupa angka!")
            continue
        if pilihan == 1:
            data_pasien.append([patient_id, nama, tanggal_lahir, umur, tanggal_konsul, diagnosis])
            print("\nPasien baru berhasil didaftarkan!")
            seluruh_pasien()
            break
        elif pilihan == 2:
            data_pasien.append([patient_id, nama, tanggal_lahir, umur, tanggal_konsul, diagnosis])
            print("\nPasien baru berhasil didaftarkan!")
            pasien = data_pasien[-1]
            proses_antrean(pasien)
            seluruh_pasien()
            break
        elif pilihan == 3:
            print("\nPendaftaran pasien dibatalkan.")
            break
        else:
            print("Menu tidak tersedia! Masukkan angka 1-3.")

def id_baru():
    nomor_terbesar = 0
    for pasien in data_pasien:
        nomor = int(pasien[0][2:])
        if nomor > nomor_terbesar:
            nomor_terbesar = nomor
    return f"MR{nomor_terbesar + 1:03d}"

def menu_update():
    while True:
        try:
            menu = int(input("""
MENU UBAH DATA PASIEN
1. Mengubah Nama Pasien
2. Mengubah Tanggal Lahir
3. Mengubah Tanggal Konsul Terakhir
4. Mengubah Diagnosis
5. Kembali ke Menu Utama

Masukkan angka menu: """))
        except ValueError:
            print("Masukan harus berupa angka!")
            continue
        if menu == 1:
            update_data(1)
        elif menu == 2:
            update_data(2)
        elif menu == 3:
            update_data(4)
        elif menu == 4:
            update_data(5)
        elif menu == 5:
            if konfirmasi("Kembali ke Menu Utama? (ya/tidak): "):
                break
        else:
            print("Menu tidak tersedia! Masukkan angka 1-5.")

def update_data(kolom):
    if len(data_pasien) == 0:
        print("\nBelum ada data pasien.")
        return

    seluruh_pasien()
    cari_pasien = input("\nMasukkan ID pasien yang akan diubah: ").upper().strip()
    index = cari_index(cari_pasien)
    if index == -1:
        print("\nID pasien tidak ditemukan!")
        return

    pasien = data_pasien[index]
    print("\nDATA PASIEN")
    tampilkan_detail(pasien)

    if not konfirmasi("Apakah Anda ingin mengubah data ini? (ya/tidak): "):
        print("Perubahan data dibatalkan.")
        return

    if kolom == 1:
        while True:
            nilai_baru = input("Masukkan nama baru: ").strip()
            if nilai_baru == "":
                print("Nama pasien tidak boleh kosong!")
            else:
                nilai_baru = nilai_baru.title()
                break
        
        for i, data in enumerate(data_pasien):
            if (i != index and data[1].lower() == nilai_baru.lower() and data[2] == pasien[2]):
                print("\nData pasien duplikat ditemukan!")
                print("Perubahan data dibatalkan.")
                return
    elif kolom == 2:
        nilai_baru = input_tanggal("Masukkan tanggal lahir baru (DD-MM-YYYY): ")

        for i, data in enumerate(data_pasien):
            if (i != index and data[1].lower() == pasien[1].lower() and data[2] == nilai_baru):
                print("\nData pasien duplikat ditemukan!")
                print("Perubahan data dibatalkan.")
                return
    elif kolom == 4:
        nilai_baru = input_tanggal("Masukkan tanggal konsul baru (DD-MM-YYYY): ")
    elif kolom == 5:
        while True:
            nilai_baru = input("Masukkan diagnosis baru: ").strip()
            if nilai_baru == "":
                print("Diagnosis tidak boleh kosong!")
            else:
                nilai_baru = nilai_baru.capitalize()
                break

    print(f"\nData baru: {nilai_baru}")
    if konfirmasi("Simpan perubahan? (ya/tidak): "):
        pasien[kolom] = nilai_baru
        if kolom == 2:
            pasien[3] = hitung_umur(pasien[2])
        print("\nData pasien berhasil diperbarui!")
        tampilkan_detail(pasien)
    else:
        print("\nPerubahan data dibatalkan.")

def menu_delete():
    while True:
        try:
            menu = int(input("""
MENU HAPUS DATA PASIEN
1. Hapus Data Berdasarkan ID
2. Hapus Seluruh Data Pasien
3. Kembali ke Menu Utama

Masukkan angka menu: """))
        except ValueError:
            print("Masukan harus berupa angka!")
            continue
        if menu == "1":
            data_delete("id")
        elif menu == "2":
            data_delete("semua")
        elif menu == "3":
            if konfirmasi("Kembali ke Menu Utama? (ya/tidak): "):
                break
        else:
            print("Menu tidak tersedia! Masukkan angka 1-3.")


def data_delete(metode):
    if len(data_pasien) == 0:
        print("\nBelum ada data pasien.")
        return

    if metode == "id":
        seluruh_pasien()
        patient_id = input("\nMasukkan ID pasien yang akan dihapus: ").upper().strip()
        index = cari_index(patient_id)
        if index == -1:
            print("\nID pasien tidak ditemukan!")
            return
        
        tampilkan_detail(data_pasien[index])
        if konfirmasi("\nApakah Anda yakin ingin menghapus data pasien ini? (ya/tidak): "):
            data_pasien.pop(index)
            print("\nData pasien berhasil dihapus!")
            seluruh_pasien()
        else:
            print("\nPenghapusan data dibatalkan.")

    elif metode == "semua":
        seluruh_pasien()
        print("\nPERINGATAN: Seluruh data pasien akan dihapus!")
        if not konfirmasi("Apakah Anda yakin ingin menghapus seluruh data pasien? (ya/tidak): "):
            print("\nPenghapusan data dibatalkan.")
            return
        
        konfirmasi_kedua = input("\nKetik 'delete' untuk mengonfirmasi penghapusan: ")
        if konfirmasi_kedua == "delete":
            data_pasien.clear()
            print("\nSeluruh data pasien berhasil dihapus!")
            seluruh_pasien()
        else:
            print("\nKonfirmasi tidak sesuai. Penghapusan data dibatalkan!")

print("\nSELAMAT DATANG DI PATIENT MANAGEMENT SYSTEM")
menu_utama()

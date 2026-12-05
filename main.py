import mysql.connector
from mysql.connector import Error

# Kunci simetris untuk proses enkripsi dan dekripsi Stream XOR
KUNCI_XOR = "unsia"

def koneksi_db():
    """Membuat koneksi ke database MySQL lokal"""
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",          # Sesuaikan jika user MySQL berbeda
            password="",          # Isi password jika MySQL menggunakan password
            database="db_kriptografi"
        )
        return conn
    except Error as e:
        print(f"Gagal terhubung ke MySQL: {e}")
        return None

def enkripsi_xor(teks, kunci):
    """Mengenkripsi string menggunakan Stream XOR dan mengembalikannya dalam format Hex"""
    teks_byte = teks.encode('utf-8')
    kunci_byte = kunci.encode('utf-8')
    hasil = bytearray()

    for i in range(len(teks_byte)):
        # Operasi XOR per byte dengan mengulang karakter kunci (keystream)
        byte_xor = teks_byte[i] ^ kunci_byte[i % len(kunci_byte)]
        hasil.append(byte_xor)

    return hasil.hex()

def dekripsi_xor(hex_teks, kunci):
    """Mengembalikan string Hex hasil XOR menjadi teks asli (plaintext)"""
    try:
        data_byte = bytes.fromhex(hex_teks)
        kunci_byte = kunci.encode('utf-8')
        hasil = bytearray()

        for i in range(len(data_byte)):
            byte_asli = data_byte[i] ^ kunci_byte[i % len(kunci_byte)]
            hasil.append(byte_asli)

        return hasil.decode('utf-8')
    except Exception:
        return "[Data rusak / Kunci tidak sesuai]"

# --- FUNGSI CRUD ---

def tambah_data():
    print("\n--- TAMBAH DATA BARU ---")
    nama = input("Masukkan Nama     : ")
    no_hp = input("Masukkan No. HP   : ")
    catatan = input("Masukkan Catatan  : ")

    # Enkripsi data sebelum masuk ke database
    hp_enkripsi = enkripsi_xor(no_hp, KUNCI_XOR)
    catatan_enkripsi = enkripsi_xor(catatan, KUNCI_XOR)

    conn = koneksi_db()
    if conn:
        cursor = conn.cursor()
        query = "INSERT INTO data_pengguna (nama, no_hp, catatan) VALUES (%s, %s, %s)"
        cursor.execute(query, (nama, hp_enkripsi, catatan_enkripsi))
        conn.commit()
        print("Data berhasil dienkripsi dan disimpan ke database!")
        cursor.close()
        conn.close()

def lihat_data():
    print("\n--- DAFTAR DATA PENGGUNA ---")
    conn = koneksi_db()
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, nama, no_hp, catatan FROM data_pengguna")
        rows = cursor.fetchall()

        if not rows:
            print("Belum ada data tersimpan.")
        else:
            for row in rows:
                id_user, nama, hp_cipher, catatan_cipher = row
                # Dekripsi data untuk ditampilkan ke user
                hp_plain = dekripsi_xor(hp_cipher, KUNCI_XOR)
                catatan_plain = dekripsi_xor(catatan_cipher, KUNCI_XOR)

                print("-" * 45)
                print(f"ID             : {id_user}")
                print(f"Nama           : {nama}")
                print(f"No. HP (DB)    : {hp_cipher}  --> Asli: {hp_plain}")
                print(f"Catatan (DB)   : {catatan_cipher}  --> Asli: {catatan_plain}")
            print("-" * 45)

        cursor.close()
        conn.close()

def ubah_data():
    lihat_data()
    print("\n--- UPDATE DATA ---")
    id_target = input("Masukkan ID data yang ingin diubah: ")
    nama_baru = input("Masukkan Nama baru    : ")
    hp_baru = input("Masukkan No. HP baru  : ")
    catatan_baru = input("Masukkan Catatan baru : ")

    hp_enkripsi = enkripsi_xor(hp_baru, KUNCI_XOR)
    catatan_enkripsi = enkripsi_xor(catatan_baru, KUNCI_XOR)

    conn = koneksi_db()
    if conn:
        cursor = conn.cursor()
        query = """
            UPDATE data_pengguna 
            SET nama = %s, no_hp = %s, catatan = %s 
            WHERE id = %s
        """
        cursor.execute(query, (nama_baru, hp_enkripsi, catatan_enkripsi, id_target))
        conn.commit()

        if cursor.rowcount > 0:
            print("Data berhasil diperbarui!")
        else:
            print("ID tidak ditemukan.")

        cursor.close()
        conn.close()

def hapus_data():
    lihat_data()
    print("\n--- HAPUS DATA ---")
    id_target = input("Masukkan ID data yang ingin dihapus: ")

    conn = koneksi_db()
    if conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM data_pengguna WHERE id = %s", (id_target,))
        conn.commit()

        if cursor.rowcount > 0:
            print("Data berhasil dihapus!")
        else:
            print("ID tidak ditemukan.")

        cursor.close()
        conn.close()

# --- MENU UTAMA ---

def main():
    while True:
        print("\n=========================================")
        print(" SIMULASI CRUD MYSQL + STREAM XOR CIPHER ")
        print("=========================================")
        print("1. Tambah Data (Create)")
        print("2. Lihat Data (Read)")
        print("3. Ubah Data (Update)")
        print("4. Hapus Data (Delete)")
        print("5. Keluar")
        print("-----------------------------------------")
        
        pilihan = input("Pilih menu (1-5): ")

        if pilihan == "1":
            tambah_data()
        elif pilihan == "2":
            lihat_data()
        elif pilihan == "3":
            ubah_data()
        elif pilihan == "4":
            hapus_data()
        elif pilihan == "5":
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak valid, silakan coba lagi.")

if __name__ == "__main__":
    main()
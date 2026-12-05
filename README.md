# Tugas Sesi 6: Implementasi Kriptografi (CRUD MySQL + Stream XOR)

Aplikasi berbasis CLI (*Command Line Interface*) menggunakan **Python** dan **MySQL** untuk mensimulasikan proses **CRUD (Create, Read, Update, Delete)** yang menerapkan algoritma kriptografi simetris **Stream XOR Cipher** pada data sensitif sebelum disimpan ke dalam database.

---

## 1. Konsep & Simulasi Algoritma Stream XOR

**Stream XOR** merupakan metode kriptografi simetris yang mengenkripsi data bit demi bit (atau byte demi byte) menggunakan operator logika **XOR (`^`)** dengan kunci rahasia yang diulang mengikuti panjang data (*keystream*). Karena sifat operasi XOR bersifat *reversible* ($A \oplus K \oplus K = A$), kunci yang sama digunakan baik untuk proses enkripsi maupun dekripsi.

### Contoh Simulasi Perhitungan (Kunci = `"unsia"`):
Misalkan input `no_hp` adalah **`08123456789`**:
1. `'0'` (ASCII `0x30`) `^` `'u'` (ASCII `0x75`) = `0x45`
2. `'8'` (ASCII `0x38`) `^` `'n'` (ASCII `0x6E`) = `0x56`
3. `'1'` (ASCII `0x31`) `^` `'s'` (ASCII `0x73`) = `0x42`
4. `'2'` (ASCII `0x32`) `^` `'i'` (ASCII `0x69`) = `0x5B`
5. `'3'` (ASCII `0x33`) `^` `'a'` (ASCII `0x61`) = `0x52`
6. ...karakter berikutnya mengulang kunci dari awal (`'u'`, `'n'`, `'s'`, dst.) hingga menghasilkan *ciphertext* Hexadecimal: **`4556425b52415b455e594c`**.

> **Catatan Teknis (Konversi Hexadecimal):** Hasil operasi XOR mentah sering menghasilkan karakter kontrol atau *non-printable characters* yang berpotensi merusak sintaks query SQL maupun tampilan terminal. Oleh karena itu, hasil byte XOR dikonversi ke format **Hex** (`.hex()`) sebelum disimpan ke MySQL, dan dikembalikan ke byte (`bytes.fromhex()`) saat proses dekripsi.

---

## 2. Penjelasan Kode Program (`main.py`)

* **`koneksi_db()`**: Menginisialisasi koneksi ke database MySQL lokal (`db_kriptografi`) menggunakan driver `mysql-connector-python`.
* **`enkripsi_xor(teks, kunci)`**: Mengonversi teks asli (*plaintext*) menjadi array byte UTF-8, melakukan operasi bitwise `teks_byte[i] ^ kunci_byte[i % len(kunci_byte)]`, lalu mengembalikannya dalam format string Hexadecimal.
* **`dekripsi_xor(hex_teks, kunci)`**: Mengubah string Hex dari database menjadi byte, melakukan operasi XOR ulang dengan kunci yang sama, dan men-decode hasilnya kembali menjadi teks UTF-8 yang terbaca.
* **Fungsi CRUD**:
  * **`tambah_data()` (Create)**: Mengambil input user, mengenkripsi kolom `no_hp` dan `catatan`, lalu menyimpannya ke tabel `data_pengguna`.
  * **`lihat_data()` (Read)**: Mengambil seluruh record dari database, lalu menampilkan nilai terenkripsi (*ciphertext* di database) sekaligus hasil dekripsinya agar terlihat perbedaan sebelum dan sesudah proses kriptografi.
  * **`ubah_data()` (Update)**: Memperbarui data berdasarkan `id` dengan mengenkripsi ulang nilai terbaru sebelum dijalankan query `UPDATE`.
  * **`hapus_data()` (Delete)**: Menghapus baris data dari tabel `data_pengguna` berdasarkan `id` target.

---

## 3. Struktur File Repository

* `main.py` — Kode sumber utama aplikasi CRUD dan algoritma enkripsi/dekripsi Stream XOR.
* `db_kriptografi.sql` — File dump database MySQL berisi struktur tabel `data_pengguna` beserta 2 data sampel yang sudah terenkripsi.
* `README.md` — Dokumentasi penjelasan algoritma, struktur kode, dan panduan instalasi lengkap.

---

## 4. Panduan Menjalankan Aplikasi (Menggunakan VS Code)

Ikuti langkah-langkah berikut secara berurutan, terutama jika menjalankan project di komputer yang belum terpasang Python atau library MySQL.

### Tahap 1: Instalasi Python & Ekstensi di VS Code (Jika Belum Terpasang)
Jika perintah `python` atau `pip` belum dikenali di terminal VS Code (`is not recognized` / `No matching results` pada *Select Interpreter*):
1. **Instal Python di Windows:**
   * **Cara Praktis (Rekomendasi):** Buka **Microsoft Store** di Windows, cari **`Python 3.12`** (penerbit: *Python Software Foundation*), lalu klik **Get / Install**. Cara ini otomatis mendaftarkan Python ke *PATH* Windows.
   * **Cara Alternatif:** Unduh installer dari [python.org](https://www.python.org/downloads/), jalankan installer, dan **wajib centang opsi `"Add python.exe to PATH"`** di bagian bawah sebelum menekan *Install Now*.
2. **Instal Ekstensi Python di VS Code:**
   * Buka folder project di **VS Code**.
   * Tekan `Ctrl + Shift + X` untuk membuka menu **Extensions**, cari **`Python`** (buatan **Microsoft**), lalu klik **Install**.
3. **Restart VS Code:**
   * Tutup VS Code sepenuhnya lalu buka kembali agar terminal memuat konfigurasi Python yang baru terinstal.
   * Buka terminal bawaan VS Code (`Ctrl + ~`) dan pastikan versi Python terbaca dengan mengetik:
     ```bash
     python --version
     ```

### Tahap 2: Persiapan Database MySQL
1. Buka **XAMPP Control Panel** (atau Laragon / MySQL Server), lalu klik **Start** pada service **Apache** dan **MySQL** hingga berstatus aktif (hijau).
2. Import file `db_kriptografi.sql` ke MySQL:
   * **Melalui phpMyAdmin:** Buka `http://localhost/phpmyadmin` di browser $\rightarrow$ pilih tab **Import** $\rightarrow$ klik **Choose File** $\rightarrow$ pilih file `db_kriptografi.sql` $\rightarrow$ klik tombol **Import** di bagian bawah.
   * **Melalui Terminal MySQL:**
     ```bash
     mysql -u root -p < db_kriptografi.sql
     ```
3. Database `db_kriptografi` beserta tabel `data_pengguna` dan 2 data awal akan otomatis dibuat.

### Tahap 3: Instalasi Library Penghubung MySQL
Pastikan perangkat terhubung ke internet, buka terminal di VS Code (`Ctrl + ~`) pada direktori project, lalu jalankan perintah:
```bash
pip install mysql-connector-python
```
*(Catatan: Jika perintah `pip` tidak dikenali, gunakan alternatif `py -m pip install mysql-connector-python`).*

### Tahap 4: Konfigurasi Koneksi Database (Opsional)
Secara default, program terhubung ke MySQL lokal tanpa password (`user="root"`, `password=""`). Jika server MySQL lokal menggunakan username atau password berbeda, sesuaikan konfigurasi pada fungsi `koneksi_db()` di dalam file `main.py`:
```python
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="db_kriptografi"
)
```

### Tahap 5: Menjalankan Program
Jalankan program melalui terminal VS Code dengan perintah:
```bash
python main.py
```
*(Atau klik tombol **Run Python File (`▶`)** di pojok kanan atas editor saat membuka file `main.py`).*

### Contoh Tampilan Output (Menu 2 - Read):
```text
=========================================
 SIMULASI CRUD MYSQL + STREAM XOR CIPHER 
=========================================
1. Tambah Data (Create)
2. Lihat Data (Read)
3. Ubah Data (Update)
4. Hapus Data (Delete)
5. Keluar
-----------------------------------------
Pilih menu (1-5): 2

--- DAFTAR DATA PENGGUNA ---
---------------------------------------------
ID             : 1
Nama           : Budi Santoso
No. HP (DB)    : 4556425b52415b455e594c  --> Asli: 08123456789
Catatan (DB)   : 25071d4955415b46  --> Asli: Pin 4455
---------------------------------------------
```

# Tugas Sesi 6: Implementasi Kriptografi (CRUD MySQL + Stream XOR)
``
Aplikasi berbasis CLI (Command Line Interface) menggunakan Python dan MySQL untuk mensimulasikan proses CRUD (Create, Read, Update, Delete) yang menerapkan algoritma kriptografi simetris **Stream XOR Cipher**.

## Cara Kerja Algoritma
1. **Stream XOR**: Setiap byte dari teks asli (*plaintext*) dioperasikan dengan operator bitwise `XOR` (`^`) terhadap byte dari kunci rahasia (`KUNCI_XOR = "unsia"`) secara berulang (*keystream*) sepanjang teks input.
2. **Konversi Hexadecimal**: Karena hasil operasi XOR sering menghasilkan karakter kontrol atau karakter *non-printable* yang dapat menyebabkan error saat query SQL dijalankan, hasil byte XOR diubah terlebih dahulu ke format **Hex** sebelum disimpan ke kolom database MySQL.
3. **Proses Read (Dekripsi)**: Saat data diambil dari MySQL, aplikasi menampilkan nilai terenkripsi (*ciphertext* dalam bentuk Hex) yang tersimpan di database sekaligus hasil dekripsinya agar terlihat perbedaan sebelum dan sesudah proses kriptografi.

## Struktur File
- `main.py` : Kode utama aplikasi CRUD dan fungsi enkripsi/dekripsi Stream XOR.
- `db_kriptografi.sql` : File dump database MySQL beserta contoh data awal yang sudah terenkripsi.
- `README.md` : Dokumentasi dan panduan menjalankan aplikasi.

## Panduan Menjalankan Aplikasi

### 1. Persiapan Database (MySQL)
1. Pastikan service **MySQL** sudah berjalan (bisa menggunakan XAMPP, Laragon, atau MySQL Server).
2. Buka **phpMyAdmin** atau terminal MySQL, lalu import file `db_kriptografi.sql`.
   - Jika lewat terminal MySQL:
     ```bash
     mysql -u root -p < db_kriptografi.sql
     ```
   - Database `db_kriptografi` dan tabel `data_pengguna` akan otomatis dibuat beserta 2 data sampel.

### 2. Instalasi Library Python
Pastikan Python 3 sudah terinstal, kemudian instal driver MySQL untuk Python melalui terminal/CMD:
```bash
pip install mysql-connector-python
-- MySQL Dump - Tugas Sesi 6 Implementasi Kriptografi
-- Database: `db_kriptografi`

CREATE DATABASE IF NOT EXISTS `db_kriptografi` DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;
USE `db_kriptografi`;

-- --------------------------------------------------------

--
-- Struktur tabel untuk `data_pengguna`
--

DROP TABLE IF EXISTS `data_pengguna`;
CREATE TABLE `data_pengguna` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `nama` varchar(100) NOT NULL,
  `no_hp` varchar(255) NOT NULL,
  `catatan` text NOT NULL,
  PRIMARY KEY (`id`)) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data untuk tabel `data_pengguna`
-- (Data no_hp dan catatan sudah terenkripsi menggunakan Stream XOR dengan kunci 'unsia')
--

INSERT INTO `data_pengguna` (`id`, `nama`, `no_hp`, `catatan`) VALUES
(1, 'Budi Santoso', '4556425b52415b455e594c', '25071d4955415b46'),
(2, 'Siti Aminah', '45564a5156435b475a5344', '3e01170c413405000c12');
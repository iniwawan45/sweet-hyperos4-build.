# Peralihan Target Proyek ke HyperOS 3 Android 16

Tanggal: 2027-01-01

## Keputusan
Atas persetujuan pemilik perangkat, target proyek berubah dari HyperOS 4 menjadi **HyperOS 3 Android 16** untuk Redmi Note 10 Pro codename `sweet`, region Indonesia.

Perangkat yang menjadi acuan:
- Model yang dilaporkan: M2101K6G
- Codename: sweet
- Region: Indonesia
- Firmware saat ini yang dilaporkan: V14.0.2.0.TKFIDXM
- RAM/storage: 8 GB / 128 GB

## Kandidat utama yang ditemukan
**Garnet_ID_Global-OS3.0.1.0.WNRIDXM-16.0-Sweet-Sweet.zip**

- Lokasi: https://sourceforge.net/projects/interstellar-project/files/ROM/Sweet/HyperOS%203.0/Garnet_ID_Global-OS3.0.1.0.WNRIDXM-16.0-Sweet-Sweet.zip/download
- Folder SourceForge: https://sourceforge.net/projects/interstellar-project/files/ROM/Sweet/HyperOS%203.0/
- Ukuran yang ditampilkan: 4.5 GB
- Tanggal modifikasi yang ditampilkan: 2026-03-05
- Maintainer proyek SourceForge: muhammaddoni007
- Atribusi port pada posting komunitas: @mhddonip
- Basis yang dinyatakan: Garnet Indonesia HyperOS 3
- Android: 16
- Kernel yang dinyatakan pada posting komunitas: Strix 4.14.356

Sumber:
- https://sourceforge.net/projects/interstellar-project/files/ROM/Sweet/HyperOS%203.0/
- https://t.me/s/RedmiNote10ProChannel?q=%23HyperOS
- https://4pda.to/forum/index.php?showtopic=1019304&st=25440

## Apa yang sudah dan belum diverifikasi
Sudah diperiksa:
- Entri file ZIP muncul di folder SourceForge.
- Nama file menyebut Garnet Indonesia, OS3.0.1.0.WNRIDXM, Android 16, dan Sweet.
- Halaman unduhan SourceForge mengenali nama file.
- Posting komunitas menyebut target sweet/sweetin dan maintainer port.

Belum diverifikasi:
- Byte arsip ZIP belum diunduh ke lingkungan audit ini.
- SHA-256 belum dihitung atau dicocokkan dengan nilai maintainer.
- Isi ZIP, updater-script, metadata device, partisi, firmware/vendor requirements belum diperiksa.
- Izin redistribusi ROM dan blob proprietary belum dibuktikan.
- Kecocokan khusus varian M2101K6G dan firmware V14.0.2.0.TKFIDXM belum diuji.
- Tidak ada pengujian boot, kamera, jaringan, NFC, sensor, enkripsi, atau Play Integrity pada perangkat nyata.

## Gate keselamatan
**JANGAN FLASH dahulu.** Jangan format data, unlock, atau mengubah firmware sebelum arsip diverifikasi dan backup lengkap tersedia.

Klaim CTS aktif di posting komunitas tidak sama dengan jaminan Play Protect certification atau Play Integrity. Jangan memasukkan modul spoofing/fingerprint palsu sebagai cara memperbaiki sertifikasi.

## Status
**HOLD — kandidat ROM ditemukan, tetapi belum lolos audit arsip dan kompatibilitas.**
Belum ada ROM hasil build oleh proyek ini dan belum ada ZIP yang kami nyatakan aman atau siap instal.

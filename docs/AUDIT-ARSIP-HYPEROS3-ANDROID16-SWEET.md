# Audit Arsip dan Metadata HyperOS 3 Android 16 — Sweet

Tanggal pemeriksaan: 2027-01-01

## Sumber arsip

SourceForge folder:
https://sourceforge.net/projects/interstellar-project/files/ROM/Sweet/HyperOS%203.0/

Nama arsip:
`Garnet_ID_Global-OS3.0.1.0.WNRIDXM-16.0-Sweet-Sweet.zip`

Metadata yang terlihat:
- Ukuran: 4.5 GB.
- Modified: 2026-03-05 10:33:41 UTC.
- Maintainer SourceForge: muhammaddoni007.
- Landing page menyebut pemindaian malware SourceForge selesai.
- Google Drive mirror ID yang dicantumkan pada posting Telegram: `1o_teliQq6llEWEnQmP-DQw32Z9PDGpOG`.

Pemeriksaan lanjutan 2027-01-01:
- Pencarian web dengan nama arsip persis dan istilah checksum/SHA-256 tidak menemukan checksum resmi yang dapat diverifikasi.
- Listing SourceForge tetap menampilkan file 4.5 GB dan tanggal modifikasi 2026-03-05.
- Ini bukan bukti checksum tidak pernah diterbitkan; hanya berarti belum ditemukan dalam sumber yang diperiksa.

Penting: status pemindaian malware SourceForge bukan validasi integritas kriptografis. Arsip belum diunduh dan SHA-256 belum dihitung. Belum ada bukti bahwa file ZIP yang tersimpan di mirror identik dengan yang ada di SourceForge.

## Metadata dari posting maintainer

Posting Redmi Note 10 Pro Updates tanggal 5 Maret 2026 menyebut:
- HyperOS OS3.0.1.0.WNRIDXM — port Android 16.
- Basis HyperOS 3.0 Garnet Indonesia.
- Kernel default Strix 4.14.356.
- Maintainer/port: @mhddonip.
- OrangeFox R11.1_7 unofficial direkomendasikan oleh posting.
- Posting menyebut penggunaan modul pihak ketiga untuk memperoleh sertifikat Google Play; hal ini bukan jaminan sertifikasi Play Protect atau Play Integrity.

Changelog maintainer:
https://telegra.ph/Changelog-03-05-4

Changelog menyatakan:
- Base HyperOS 3.0 Garnet Indonesia.
- Leica Camera 6.1.
- CTS aktif secara default (klaim maintainer; bukan hasil pengujian independen).
- AOD dan Face Unlock diklaim bekerja.
- Patch keamanan Februari 2026.
- Bug tercatat: jeda lock screen 3/5 detik; read mode dapat bertahan sebentar setelah restart; color scheme belum dipastikan.
- Catatan eksplisit: untuk perangkat Sweetin, maintainer tidak tahu apakah akan boot.

Proyek ini hanya menargetkan `sweet`; jangan menganggap Sweetin kompatibel.

## Instalasi — status instruksi

Tautan installation steps yang tertaut pada kanal adalah dokumen bertanggal 24 Mei 2025:
https://telegra.ph/langkah-instalasiinstallation-steps-05-24

Dokumen tersebut mendahului port Android 16 tanggal Maret 2026. Karena itu, instruksi wipe/firmware/recovery di dokumen lama tidak boleh diterapkan otomatis pada rilis ini. Perlu instruksi khusus rilis OS3.0.1.0.WNRIDXM atau konfirmasi maintainer.

## Hal yang masih belum terverifikasi

1. Unduhan ZIP lengkap belum dilakukan dalam audit ini.
2. SHA-256 lokal belum dihitung; belum ada checksum tepercaya dari maintainer yang ditemukan.
3. Isi ZIP belum diekstrak atau diperiksa: updater-script, metadata device, dynamic partitions, firmware/vendor requirements, payload, dan recovery compatibility.
4. Kompatibilitas khusus model M2101K6G dengan firmware V14.0.2.0.TKFIDXM belum dibuktikan.
5. Lisensi/izin distribusi base ROM dan proprietary blobs belum didokumentasikan.
6. CTS/Play Integrity/Play Protect belum diuji pada perangkat nyata.
7. Tidak ada build hasil proyek ini; arsip kandidat bukan hasil build kami.

## Keputusan

**HOLD — arsip tersedia pada listing, tetapi belum lolos verifikasi isi, checksum, instruksi instalasi spesifik rilis, dan kompatibilitas.**

Jangan flash atau format data sekarang. Simpan backup penuh dan tunggu pemeriksaan ZIP serta konfirmasi instruksi khusus rilis ini.


## Pemeriksaan tambahan — arti basis Garnet

Sumber Telegram rilis menyebut basis HyperOS 3 Garnet Indonesia, sedangkan nama paket menyebut Sweet-Sweet sebagai target port. Karena Garnet adalah perangkat donor yang berbeda dari Sweet, firmware/modem/vendor/boot image resmi Garnet tidak boleh diperlakukan sebagai firmware untuk M2101K6G. Kode versi WNRIDXM sendiri tidak membuktikan kompatibilitas firmware dengan Sweet.

Listing firmware resmi Garnet untuk OS3.0.1.0.WNRIDXM mengidentifikasi perangkat sebagai Redmi Note 13 Pro 5G/POCO X6 5G dengan codename `garnet`, bukan `sweet`. Itu hanya menguatkan identitas basis donor; bukan paket yang boleh dipasang pada Redmi Note 10 Pro.

Implikasi audit:
- Jangan flash firmware/fastboot ROM Garnet ke Sweet.
- Port Sweet harus membawa atau meminta firmware/vendor yang memang sesuai Sweet, dengan versi minimum yang dinyatakan maintainer.
- Sebelum instalasi harus diperiksa isi ZIP port, metadata device/assert, updater-script atau payload metadata, partisi, serta prasyarat firmware/recovery khusus Sweet.

# Audit Kecocokan dan Risiko — 1 Januari 2027

## Hasil
**Status: HOLD — jangan mulai kompilasi ROM HyperOS 4 dan jangan flash.**

## Kecocokan yang dapat dipastikan
- Identitas keluarga perangkat `sweet` dan SoC Snapdragon 732G cocok dengan Redmi Note 10 Pro global.
- Firmware yang dilaporkan `V14.0.2.0.TKFIDXM` adalah paket Indonesia untuk `sweet`; LineageOS memisahkannya dari paket India `TKFINXM`.
- Tersedia stack publik VoltageOS Android 17 untuk sweet pada branch device/vendor `17.0` dan kernel `17`. Ini hanya bukti adanya stack AOSP Android 17, bukan HyperOS 4.
- Pemeriksaan file `voltage_sweet.mk` menemukan BuildDesc/BuildFingerprint Global `V14.0.9.0.TKFMIXM`, berbeda dari firmware Indonesia user `V14.0.2.0.TKFIDXM`. Ini adalah ketidakcocokan konfigurasi regional yang harus diperbaiki dengan sumber firmware yang benar sebelum stack AOSP tersebut dipakai untuk perangkat user.

## Yang belum terbukti
- Port HyperOS 4 @maxmax59 benar-benar tersedia sebagai paket unduhan yang sah.
- Port tersebut mendukung tepat varian Indonesia dan firmware TKFIDXM.
- Candidate device tree/kernel/vendor yang ditemukan merupakan set yang digunakan atau kompatibel dengan port tersebut.
- Kernel branch 17 memiliki defconfig sweet yang sesuai dan dipasangkan dengan commit device/vendor yang benar.
- Hak redistribusi proprietary blobs dari vendor source mengizinkan pemaketan ulang.
- Boot, RIL/modem, kamera, fingerprint, encryption, OTA, thermal, SELinux, dan recovery berfungsi.
- Play Store certified atau verdict Play Integrity tertentu dapat dicapai.

## Risiko dan tindakan pencegahan
- Salah firmware regional dapat menyebabkan bootloop atau hilangnya fungsi radio. Pertahankan firmware Indonesia yang sesuai; jangan cross-flash firmware India.
- Mencampur tree Android 17 AOSP dengan vendor HyperOS tanpa porting dan pengujian dapat menyebabkan boot failure atau crash.
- Product fingerprint Global tidak boleh dipakai untuk mengklaim build Indonesia cocok. Identitas build harus mengikuti firmware dan konfigurasi yang benar, tanpa spoofing untuk mengelabui pemeriksaan.
- Paket tidak dikenal dapat mengandung modifikasi berbahaya atau merusak partisi.
- Menggunakan keybox atau identitas attestation pihak lain berisiko keamanan dan bukan perbaikan yang dapat diterima.
- Play Integrity merupakan evaluasi sisi Google/perangkat; tidak dapat dijamin hanya dengan menambahkan patch.

## Keputusan teknis
Tidak membuat workflow kompilasi HyperOS 4 yang mengunduh source acak dan tidak mengarang source files. Workflow preflight yang ada hanya memeriksa kelengkapan direktori; lulus pemeriksaan direktori pun tidak membuktikan kompatibilitas. Build baru boleh disusun setelah maintainer memberikan base/manifest HyperOS 4 yang dapat diverifikasi, seluruh sumber dipin ke commit yang cocok, dan lisensi blob jelas.

## Gerbang sebelum build
1. URL unduhan/base ROM HyperOS 4 asli atau repositori sumber dari maintainer.
2. Manifest/repo manifest dengan commit SHA device, kernel, vendor, common tree, hardware, dan dependencies.
3. Konfirmasi varian global/Indonesia serta versi firmware minimum yang didukung.
4. Verifikasi partisi, boot image format, kernel config/defconfig, VINTF, vendor API, SELinux, dan dynamic partitions.
5. Tinjau lisensi dan asal proprietary blobs.
6. Build di cloud dengan log lengkap; jalankan static checks dan hasilkan checksum.
7. Uji pada perangkat cadangan terlebih dahulu. Jangan instal pada perangkat utama sebelum prosedur pemulihan dan hasil pengujian tersedia.
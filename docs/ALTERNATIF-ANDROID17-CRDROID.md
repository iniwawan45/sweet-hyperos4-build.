# Alternatif ROM Android 17 yang benar-benar tersedia untuk sweet

Tanggal pemeriksaan: 1 Januari 2027.

## Temuan penting
Base HyperOS 4 port untuk Redmi Note 10 Pro belum dapat diverifikasi/diunduh. Namun, ada ROM Android 17 yang tersedia secara resmi untuk codename `sweet`: **crDroid 13.2**. Ini ROM AOSP/crDroid, **bukan HyperOS**. Jangan menganggap tampilannya atau fitur Xiaomi sama dengan HyperOS.

## Paket yang tersedia
- Perangkat: Redmi Note 10 Pro/Max
- Codename: `sweet`
- Proyek: crDroid 13.2
- Android: 17
- Maintainer: Pranav Vashi (`neobuddy89`)
- Build date: 22 Desember 2026
- Ukuran: sekitar 1,7 GB
- Nama file: `crDroidAndroid-17.0-20261222-sweet-v13.2.zip`
- SHA-256: `6cbbed6ed4be0c938bd4e6facd9a29302fab573ce6289fbb6364c68f29862249`

Unduhan resmi SourceForge:
https://sourceforge.net/projects/crdroid/files/sweet/13.x/crDroidAndroid-17.0-20261222-sweet-v13.2.zip/download

Halaman resmi perangkat:
https://crdroid.net/sweet/13

Panduan instalasi resmi:
https://crdroid.net/sweet/13/install

## Catatan kompatibilitas untuk perangkat pengguna
Perangkat pengguna dilaporkan memakai firmware Indonesia `V14.0.2.0.TKFIDXM`. Panduan crDroid meminta firmware terbaru yang tersedia untuk perangkat, tetapi halaman publik yang diperiksa tidak menyatakan secara eksplisit bahwa build tersebut telah diuji pada firmware Indonesia TKFIDXM. Karena itu, jangan langsung flash sebelum:
1. Cocokkan codename/model perangkat secara langsung dari perangkat; target hanya `sweet`, bukan `sweetin`.
2. Cocokkan firmware prasyarat dengan maintainer crDroid untuk build ini.
3. Unduh recovery yang ditautkan halaman resmi dan GApps hanya jika diperlukan; crDroid tidak menyertakan Google Apps dalam paket ROM.
4. Simpan cadangan penuh data dan pastikan jalur pemulihan fastboot tersedia.
5. Verifikasi SHA-256 file unduhan sama persis dengan nilai di atas.

Panduan resmi menyatakan bootloader harus unlocked, clean install akan menghapus data, dan bila ada langkah yang gagal pengguna harus berhenti, bukan meneruskan proses. Jangan relock bootloader setelah memasang custom ROM.

## Status
- ROM Android 17 untuk sweet: **tersedia dari maintainer crDroid**.
- HyperOS 4 Android 17 untuk sweet: **belum ada paket yang berhasil diverifikasi**.
- ROM crDroid belum saya pasang atau uji pada unit pengguna.
- Ini pilihan alternatif jika prioritasnya Android 17, bukan tampilan HyperOS.

## Keputusan keselamatan
Dokumen ini memberi jalur alternatif yang benar-benar memiliki paket dan checksum. Ini bukan izin untuk flash otomatis. Jangan menggabungkan firmware sweetin, jangan memakai donor Xiaomi 17 sebagai firmware perangkat, dan jangan menjalankan skrip port yang menurunkan keamanan ADB/AVB.

# Proyek HyperOS 3 Android 16 untuk Redmi Note 10 Pro (sweet)

**Status: HOLD / persiapan. Belum ada ROM yang dibangun oleh repositori ini.**

## Target perangkat
- Perangkat: Xiaomi Redmi Note 10 Pro
- Codename: `sweet` (bukan `sweetin`)
- Model yang dilaporkan: `M2101K6G`
- Wilayah: Indonesia
- RAM/penyimpanan: 8 GB / 128 GB
- Firmware saat ini yang dilaporkan: `V14.0.2.0.TKFIDXM` (MIUI 14 / Android 13)
- Target: HyperOS 3 berbasis Android 16

## Kandidat port yang sedang diaudit

Sebuah paket komunitas tercantum di SourceForge dengan nama:

`Garnet_ID_Global-OS3.0.1.0.WNRIDXM-16.0-Sweet-Sweet.zip`

- Halaman: https://sourceforge.net/projects/interstellar-project/files/ROM/Sweet/HyperOS%203.0/
- Ukuran listing: sekitar 4,5 GB
- Tanggal modifikasi listing: 2026-03-05
- Atribusi rilis: @mhddonip / Interstellar Project
- Basis donor yang disebut maintainer: HyperOS 3 Garnet Indonesia

**Paket kandidat tersebut bukan hasil build repositori ini.** Nama Garnet mengacu pada basis donor; firmware Garnet tidak boleh dipasang pada perangkat Sweet.

## Status verifikasi

- [x] Target proyek diubah menjadi HyperOS 3 Android 16 untuk `sweet`.
- [x] Listing paket kandidat dan catatan maintainer didokumentasikan.
- [ ] ZIP lengkap diunduh dan SHA-256 dihitung.
- [ ] Isi ZIP, assert perangkat, skrip updater/payload, partisi, firmware dan recovery diperiksa.
- [ ] Kecocokan model `M2101K6G` dan firmware Sweet dikonfirmasi.
- [ ] Sumber device tree, kernel, vendor dan dependensi dipin ke commit yang dapat diaudit.
- [ ] Izin/lisensi redistribusi sumber dan blob diklarifikasi.
- [ ] Build, boot test dan pengujian perangkat nyata dilakukan.

Rincian: [Audit arsip HyperOS 3 Android 16 Sweet](docs/AUDIT-ARSIP-HYPEROS3-ANDROID16-SWEET.md). Evaluasi kandidat port Indonesia dan pembanding China yang lebih baru: [docs/EVALUASI-KANDIDAT-HYPEROS3-ANDROID16.md](docs/EVALUASI-KANDIDAT-HYPEROS3-ANDROID16.md).

## Kebijakan keselamatan

Jangan flash paket, firmware donor Garnet, atau recovery yang belum dikonfirmasi untuk rilis ini. Panduan instalasi lama yang tertaut di kanal bertanggal sebelum rilis Android 16 sehingga tidak dianggap sebagai instruksi rilis yang tervalidasi. Buat cadangan data sebelum tindakan apa pun.

Play Integrity, CTS, dan Play Protect tidak dijamin. Klaim changelog maintainer bukan pengujian independen. Jangan memasukkan keybox, token, kredensial, atau data rahasia ke repositori.

## Pemeriksaan otomatis

Workflow saat ini adalah **source preflight**, bukan workflow kompilasi ROM. Run terakhir yang diperiksa:
- Run: #34
- Status: completed
- Hasil: failure
- ID: `53069138317`

Lihat tab Actions dan log run untuk detail. Kegagalan preflight tidak boleh ditafsirkan sebagai kegagalan build karena kompilasi belum dijalankan.

## Keputusan saat ini

**HOLD — belum aman untuk build/release/flash.** Proyek hanya boleh bergerak ke tahap build setelah arsip, sumber perangkat, izin, dan kompatibilitas diverifikasi.

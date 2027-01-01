# Audit lanjutan vendor, port HyperOS, dan Play Integrity

**Tanggal pemeriksaan:** 2027-01-01  
**Target:** Redmi Note 10 Pro `sweet`, region ID, firmware `V14.0.2.0.TKFIDXM`

## 1. Kandidat vendor Android baru

Ditemukan repository publik `cortenaos-devices/vendor_xiaomi_sweet`:
- URL: https://github.com/cortenaos-devices/vendor_xiaomi_sweet
- Branch: `avalon`
- Commit saat audit: `e6e1f5604291cedea95f03b21afac6042fedb810`
- README menyatakan vendor tree untuk Xiaomi Redmi Note 10 Pro (sweet), fork dari `TheMuppets/proprietary_vendor_xiaomi_sweet`, branch `lineage-24.0`.

Repository device pasangannya:
- `cortenaos-devices/device_xiaomi_sweet`, branch `avalon`, commit `764fc4c9aaac64339955e09a2f0d0aee34d7bfcb`.
- README menyatakan fork dari LineageOS `android_device_xiaomi_sweet`, branch `lineage-24.0`.
- Dependensi yang diperiksa menunjuk ke common device tree, tetapi tidak membuktikan semua dependensi Android 17 selesai.

### Keputusan vendor

**KANDIDAT SAJA — JANGAN DIGUNAKAN UNTUK BUILD/FLASH/REDISTRIBUSI.**

Alasan:
1. README mengidentifikasi asal branch `lineage-24.0`, tetapi kompatibilitas dengan target Android 17 dan device tree crDroid 17 belum dibuktikan melalui build/test.
2. Tree berisi banyak proprietary blobs. Kepemilikan, hak redistribusi, dan asal firmware tiap blob belum diverifikasi.
3. Belum dibuktikan berasal dari firmware Indonesia `V14.0.2.0.TKFIDXM`.
4. Commit dan branch ini belum dicocokkan dengan semua dependensi kernel/common serta vendor-common.
5. Karena itu `sources.vendor` tetap kosong dalam manifest build.

Repository TheMuppets `proprietary_vendor_xiaomi_sweet` branch `lineage-23.2` juga ditemukan, tetapi bukan bukti otomatis kompatibilitas Android 17 atau HyperOS 4. Jangan mengisi manifest dengan branch tersebut tanpa audit penuh.

## 2. Klaim port HyperOS 4 Android 17

Ditemukan video publik yang mengklaim port HyperOS 4.0.0.9 CN untuk sweet, oleh pengembang yang disebut `@maxmax59`:
https://www.youtube.com/watch?v=2P9N_mAvjLI

Deskripsi video sendiri menyebut:
- custom port, bukan rilis resmi Xiaomi;
- Play Integrity/Play Certification tidak disertakan secara default;
- tautan unduhan ROM ditulis sebagai placeholder `[ADD ROM DOWNLOAD LINK HERE]`;
- tautan kanal dukungan juga placeholder.

**Keputusan:** ini hanya petunjuk keberadaan klaim port, bukan sumber ROM yang dapat diverifikasi. Tidak ada URL arsip, checksum, manifest partisi, izin, atau source tree yang dapat dikunci. Jangan unduh/flash dari mirror yang tidak dapat diatribusikan kepada maintainer.

## 3. Play Integrity dan sertifikasi

Ada laporan issue publik untuk crDroid 13 Android 17 pada sweet bahwa Play Store menampilkan perangkat tidak tersertifikasi. Issue tersebut menyatakan belum ada perbaikan terkonfirmasi:
https://github.com/crdroidandroid/issue_tracker/issues/1200

Artinya:
- Android 17 boot pada sweet tidak menjamin Play Protect certification.
- Menambahkan fingerprint palsu atau memaksa pemeriksaan konsistensi build agar selalu true bukan solusi yang dapat diterima.
- Tidak ada jaminan Play Integrity STRONG/DEVICE/BASIC sebelum pengujian resmi pada perangkat dan konfigurasi produksi.
- Jangan memasukkan keybox, token, attestation secrets, atau kredensial ke repositori.

## 4. Kesimpulan dan tindakan

| Komponen | Status |
|---|---|
| Android 17 device tree sweet | Terkunci ke commit upstream; CI cocok |
| Android 17 common tree | Terkunci ke commit upstream; CI cocok |
| Android 17 kernel | Terkunci ke commit upstream; CI cocok |
| Vendor sweet | Kandidat ditemukan, belum lolos audit |
| Vendor common | Belum dikunci |
| HyperOS 4 base archive | Tidak ditemukan sumber arsip yang dapat diverifikasi |
| Donor archive | Belum tersedia/terverifikasi |
| Play Integrity | Belum dapat dijanjikan; perlu pengujian perangkat nyata |

Build HyperOS 4 tetap **HOLD**. Jangan mengubah status menjadi siap build sebelum base/donor, vendor, hak penggunaan, checksum, dan seluruh dependensi terkunci serta lolos pemeriksaan. Tidak ada ZIP HyperOS 4 yang dihasilkan oleh audit ini.


## 5. Pemeriksaan kanal pembaruan perangkat

Kanal publik Redmi Note 10 Pro | Updates diperiksa langsung:
https://t.me/s/RedmiNote10ProChannel?before=2761

Kanal tersebut menampilkan beberapa ROM Android 17 untuk `sweet`, antara lain MistOS v5 Alpha (disebut official), DerpFest AOSP, VoltageOS, PixelOS 17, ProjectInfinityX, AyakaUI, dan ShinkaiProject. Ini memperkuat bahwa pengembangan Android 17 untuk sweet memang ada. Namun, daftar yang diperiksa **tidak menampilkan rilis HyperOS 4 yang dapat diverifikasi**.

Kanal yang sama menampilkan:
- HyperOS Global OS3.0.5.0 port berbasis Android 15.
- Port CraftyOS/HyperOS berbasis Android 16.
- ROM Android 17 berbasis AOSP.

Jadi jangan menyamakan HyperOS 3/Android 15 atau port Android 16 dengan HyperOS 4/Android 17. Nama perangkat juga perlu diperiksa: `sweet` dan `sweetin` disebut bersama di beberapa posting, sedangkan target proyek ini dikunci ke `sweet` (M2101K6G).

## 6. Kesimpulan pembaruan

Pencarian lanjutan menemukan beberapa basis Android 17 AOSP yang lebih nyata untuk sweet, tetapi belum menemukan arsip HyperOS 4 yang sumbernya, checksum, partisi, vendor, dan instruksi maintainer dapat diverifikasi. Proyek HyperOS 4 tetap HOLD; jangan mengganti target diam-diam menjadi AOSP atau HyperOS 3.


## 7. Verifikasi ulang GitHub Actions — 1 Januari 2027

Run preflight #20:
- Run ID: `53068073404`
- URL: https://github.com/iniwawan45/sweet-hyperos4-build./actions/runs/53068073404
- Checkout repository: berhasil.
- Validasi sintaks dan JSON: berhasil.
- Verifikasi tiga pinned upstream Git refs: berhasil.
- Validasi source manifest: gagal dengan status HOLD karena sumber wajib belum lengkap.
- Langkah pelaporan source tree dilewati.
- Artifact workflow: tidak ada.

Kegagalan ini adalah hasil fail-closed yang diharapkan ketika manifest belum memiliki vendor, HyperOS 4 base, dan donor yang dapat diverifikasi. Ini bukan bukti bahwa kompilasi ROM gagal, karena tahap kompilasi belum dijalankan.

## 8. Pemeriksaan kanal terbaru dan keputusan target

Pemeriksaan kanal publik Redmi Note 10 Pro | Updates pada 1 Januari 2027 menemukan daftar rilis Android 17 berbasis AOSP, termasuk DerpFest 17, VoltageOS 6.1, PixelOS 17, dan EvolutionX 17. Daftar port HyperOS yang terlihat tetap menunjukkan OS3.0.5.0 berbasis Android 15 serta port OS3.0.306.0 berbasis Android 16. Ini tidak memenuhi target HyperOS 4 Android 17.

Video yang mengklaim HyperOS 4.0.0.9 CN untuk sweet masih tidak menyediakan tautan arsip unduhan nyata. Karena itu video tersebut tidak dapat dijadikan sumber build atau bahan flash.

**Keputusan tetap:** target utama HyperOS 4 Android 17 tidak diubah. Tidak ada build yang diotorisasi sampai vendor, HyperOS base/donor, checksum, lisensi/izin, dan dependensi terverifikasi. Tidak ada ZIP atau artifact ROM yang dihasilkan oleh run #20.


## 9. Verifikasi GitHub Actions #21 dan audit ulang kandidat vendor — 1 Januari 2027

Run preflight #21:
- Run ID: `53068176713`
- Commit: `b50620742b9c7a0388b97f7986e227b37cfb2b45`
- URL: https://github.com/iniwawan45/sweet-hyperos4-build./actions/runs/53068176713
- Checkout: berhasil.
- Validasi sintaks dan JSON: berhasil.
- Verifikasi tiga pinned upstream Git refs: berhasil.
- Validasi source manifest: gagal/HOLD.
- Langkah pelaporan source tree: dilewati.
- Artifact pada run #21: tidak ada (0).

Audit ulang kandidat `cortenaos-devices/vendor_xiaomi_sweet`:
- README menyebut path `vendor/xiaomi/sweet` dan menyatakan fork dari `TheMuppets/proprietary_vendor_xiaomi_sweet`, branch `lineage-24.0`.
- Ini membuktikan asal yang dinyatakan repositori, bukan kompatibilitas Android 17, bukan asal blob dari firmware Indonesia `V14.0.2.0.TKFIDXM`, dan bukan izin redistribusi.
- `crdroidandroid/android_device_xiaomi_sweet` branch `17.0` mencantumkan vendor sweet dan vendor Dolby pada remote `crdroid-gitlab`. Referensi dependensi tersebut belum sama dengan vendor source yang berhasil diunduh, dipin commit-nya, dan diaudit izinnya.
- Karena itu vendor kandidat tetap **DITOLAK UNTUK BUILD SAAT INI**; jangan isi `sources.vendor` dengan tebakan atau branch yang tidak cocok.

Status keseluruhan tidak berubah: belum ada basis HyperOS 4 Android 17 dan donor yang dapat diverifikasi, belum ada vendor Android 17 yang lolos audit, belum ada build yang dijalankan, dan belum ada ZIP ROM. Preflight yang gagal adalah pengaman manifest, bukan hasil kompilasi.


## 10. Verifikasi identitas perangkat dan firmware Indonesia

Dokumentasi perangkat LineageOS yang diperiksa mencantumkan:
- Codename: `sweet`.
- Model: `M2101K6G` dan `M2101K6R`.
- Varian Indonesia: firmware `V14.0.2.0.TKFIDXM`.
- Paket firmware/ROM resmi yang dicantumkan dokumentasi: `miui_SWEETIDGlobal_V14.0.2.0.TKFIDXM_df828d33c5_13.0.zip`.

Sumber dokumentasi:
https://github.com/LineageOS/lineage_wiki/blob/main/_data/devices/sweet_variant1.yml

Catatan: ini mengonfirmasi bahwa string firmware yang dilaporkan cocok dengan entri Indonesia untuk perangkat sweet. Ini **bukan** instruksi untuk mem-flash paket tersebut, bukan verifikasi kondisi firmware yang saat ini terpasang, dan bukan bukti kompatibilitas vendor Android 17.

## 11. Pencarian ulang sumber HyperOS 4 dan vendor

Pencarian ulang pada 1 Januari 2027 masih menemukan video yang mengklaim HyperOS 4.0.0.9 CN untuk sweet, tetapi deskripsinya masih memakai placeholder unduhan `[ADD ROM DOWNLOAD LINK HERE]`. Tidak ada arsip yang dapat diunduh, checksum, manifest partisi, atau repositori sumber yang bisa dikunci. Maka klaim itu tetap bukan input build yang sah.

Pencarian repositori GitHub dengan istilah vendor sweet Android 17 juga belum menghasilkan vendor repository yang dapat diverifikasi sebagai cocok untuk target ini. Kandidat vendor yang sebelumnya ditemukan tetap belum memenuhi bukti kompatibilitas dan izin redistribusi.

Sumber pembanding Android 17:
- crDroid menyediakan halaman perangkat sweet untuk versi 13 / Android 17: https://www.crdroid.net/sweet/13
- Ini adalah alternatif AOSP/Lineage-derived, **bukan** HyperOS 4 dan tidak mengubah target proyek.

**Keputusan:** tetap HOLD untuk build HyperOS 4. Jangan mengisi vendor/base/donor dengan sumber tebakan. Langkah yang masih sah adalah meminta/menemukan arsip dan source dari maintainer port yang benar-benar dapat diatribusikan, lalu mengaudit hash, partisi, firmware, dependensi, dan izin sebelum build.

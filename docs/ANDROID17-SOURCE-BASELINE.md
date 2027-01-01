# Baseline sumber Android 17 untuk Redmi Note 10 Pro (sweet)

Pemeriksaan: 1 Januari 2027. Tujuan dokumen ini adalah mencatat sumber perangkat Android 17 yang nyata sebagai landasan teknis. **Ini bukan sumber HyperOS 4 dan bukan ROM hasil build.**

## Sumber perangkat Android 17 yang terkonfirmasi di GitHub

| Bagian | Repositori resmi crDroid | Branch | Commit HEAD yang diperiksa |
|---|---|---|---|
| Device tree sweet | https://github.com/crdroidandroid/android_device_xiaomi_sweet | `17.0` | `dadfcf1ff3c3619b5a42cd51504dac0c5ae887f1` |
| Common device tree SM6150 | https://github.com/crdroidandroid/android_device_xiaomi_sm6150-common | `17.0` | `1e648e4646f830679459b3b4da783affedf014d8` |
| Kernel SM6150 | https://github.com/crdroidandroid/android_kernel_xiaomi_sm6150 | `17.0` | `c7d92ebbea592adaf501dbaefa060f7d37aff9f7` |

Commit di atas adalah HEAD yang terlihat saat pemeriksaan; pin ulang sebelum build karena branch dapat bergerak.

## Pemeriksaan konfigurasi

Device tree sweet Android 17:
- Menggunakan common tree `device/xiaomi/sm6150-common`.
- Menggunakan konfigurasi kernel `vendor/sweet.config`.
- Memakai partisi dinamis dengan ukuran super sekitar 9,13 GB.
- Menyertakan konfigurasi perangkat untuk audio, display, NFC, IR, sensor, init, dan overlay.
- `crdroid.dependencies` menarik common tree, Dolby, serta vendor sweet dari remote crDroid GitLab.

Common tree Android 17:
- Menetapkan platform Qualcomm `sm6150`, arsitektur arm64, dan kernel source `kernel/xiaomi/sm6150`.
- Konfigurasi kernel common menggunakan `vendor/sdmsteppe-perf_defconfig`.
- `crdroid.dependencies` menunjuk repositori kernel Android 17 serta vendor common dan MIUICamera dari remote GitLab.

Kernel:
- Repositori resmi crDroid memiliki branch `17.0` dan commit aktif di atas.
- Ini lebih kuat sebagai kandidat daripada fork pihak ketiga yang hanya memakai nama branch `17.0`.
- Tetap perlu audit build config, toolchain, kernel modules, DTB/DTBO, serta kesesuaian firmware sebelum dipakai.

## Batasan penting untuk target HyperOS 4

1. Device tree, common tree, dan kernel crDroid Android 17 adalah **basis AOSP/crDroid**, bukan HyperOS.
2. Vendor proprietary sweet/common dan MIUICamera ditarik dari remote GitLab crDroid; sumber ini belum saya unduh atau audit byte-per-byte melalui koneksi GitHub.
3. Belum ada base HyperOS 4 Android 17 untuk sweet dengan URL unduhan valid, SHA-256 tepercaya, izin penggunaan, dan bukti dari maintainer.
4. Device tree Android 17 AOSP tidak otomatis kompatibel dengan framework, vendor interface, sepolicy, partisi, atau boot image HyperOS donor.
5. Firmware Indonesia `V14.0.2.0.TKFIDXM` tercatat di daftar LineageOS untuk Redmi Note 10 Pro Indonesia. Namun prasyarat firmware untuk port HyperOS tetap harus ditentukan oleh maintainer port.

## Keputusan teknis

- Gunakan sumber Android 17 crDroid di atas sebagai **referensi bring-up perangkat** dan tempat mengaudit konfigurasi hardware.
- Jangan mengisi manifest HyperOS dengan repositori crDroid seolah-olah itu HyperOS.
- Jangan menjalankan build ROM HyperOS sampai base HyperOS, vendor blobs yang sah, serta integrasi dan izin sumber tervalidasi.
- Jangan flash image percobaan ke perangkat pengguna tanpa paket yang cocok, checksum, recovery plan, dan hasil build yang dapat diaudit.

**Status: ada baseline device-source Android 17 yang nyata untuk sweet; proyek HyperOS 4 tetap HOLD karena base HyperOS 4 dan integrasi vendor belum tersedia/terverifikasi.**

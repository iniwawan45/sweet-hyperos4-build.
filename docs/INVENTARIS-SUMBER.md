# Inventaris Sumber — sweet

## Identitas perangkat dan firmware
- Target: Redmi Note 10 Pro global/Indonesia, codename `sweet`.
- Model global yang tercantum di dokumentasi LineageOS: M2101K6G / M2101K6R.
- Varian India: M2101K6P (codename keluarga sama, tetapi bukan paket firmware yang boleh dipertukarkan sembarangan).
- Firmware yang dilaporkan terpasang: `V14.0.2.0.TKFIDXM`, MIUI 14 / Android 13, Indonesia.
- SoC: Qualcomm Snapdragon 732G / SM7150-AC.
- RAM/penyimpanan: 8 GB / 128 GB.

Rujukan LineageOS mencantumkan paket Indonesia `V14.0.2.0.TKFIDXM` untuk sweet dan membedakannya dari firmware India `TKFINXM`. Jangan mengganti firmware Indonesia dengan firmware India atau varian lain.

## Audit kandidat sumber publik (diperiksa 1 Januari 2027)

### Stack VoltageOS Android 17
- Device tree: https://github.com/VoltageOS-Devices/device_xiaomi_sweet — branch `17.0`.
- Vendor: https://github.com/VoltageOS-Devices/vendor_xiaomi_sweet — branch `17.0`.
- Kernel: https://github.com/VoltageOS-Devices/kernel_xiaomi_sm6150 — branch `17` (branch ditemukan; konfigurasi defconfig sweet belum berhasil diverifikasi).
- Device tree meng-include `vendor/xiaomi/sweet/BoardConfigVendor.mk` dan menetapkan sumber kernel `kernel/xiaomi/sweet`.
- Product file `voltage_sweet.mk` menetapkan produk `voltage_sweet` / `sweet`, tetapi BuildDesc dan BuildFingerprint yang tertulis mengacu ke firmware Global `V14.0.9.0.TKFMIXM`, bukan firmware Indonesia user `V14.0.2.0.TKFIDXM`.
- Vendor branch menyediakan `sweet-vendor.mk` yang mereferensikan banyak blob proprietary. Hak redistribusi blob dan kecocokan versi sumber harus diperiksa sebelum menyalin atau memaketkannya.
- Stack ini adalah konfigurasi AOSP/VoltageOS Android 17, bukan port HyperOS 4. Tidak boleh dipakai sebagai basis HyperOS 4 secara langsung.
- Branch kernel `17` dan vendor `17.0` yang ditemukan belum membuktikan pasangan commit yang sudah diuji bersama; manifest/revision pin dan hasil build belum diperoleh.

### Kandidat lain
- Device tree / kernel / vendor yang diajukan maintainer Axion: https://github.com/CandyTrees/device_xiaomi_sweet ; https://github.com/tbyool/android_kernel_xiaomi_sm6150 ; https://github.com/CandyTrees/vendor_xiaomi_sweet. Disebut dalam aplikasi maintainer Axion untuk sweet/sweetin. Aplikasi maintainer bukan pengujian port HyperOS 4; branch/commit dan lisensi perlu diperiksa.
- Kernel upstream Xiaomi: https://github.com/MiCode/Xiaomi_Kernel_OpenSource (branch `sweet-r-oss`) adalah sumber kernel Android R; tidak otomatis cukup untuk Android 17.
- Base HyperOS 4 port: video publik menyebut @maxmax59 dan versi 4.0.0.9 CN. Deskripsi video tidak menyediakan URL unduhan yang dapat diverifikasi, checksum, changelog teknis, atau manifest.

## Bukti yang diperiksa
- LineageOS device metadata: https://github.com/LineageOS/lineage_wiki/blob/main/_data/devices/sweet_variant1.yml
- Maintainer application: https://github.com/AxionAOSP/official_devices/issues/583
- Device tree Android 17: https://github.com/VoltageOS-Devices/device_xiaomi_sweet/tree/17.0
- Vendor Android 17: https://github.com/VoltageOS-Devices/vendor_xiaomi_sweet/tree/17.0
- Kernel Android 17: https://github.com/VoltageOS-Devices/kernel_xiaomi_sm6150/tree/17
- Port HyperOS 4 yang disebut video: https://www.youtube.com/watch?v=2P9N_mAvjLI

## Status verifikasi
**BELUM LULUS untuk kompilasi HyperOS 4.**

Alasan:
1. Tidak ada paket base HyperOS 4 yang dapat diunduh dan diperiksa.
2. Belum ada manifest yang memetakan repositori dan commit yang dipakai port.
3. Device tree Android 17 VoltageOS adalah AOSP, bukan device tree port HyperOS proprietary.
4. Product fingerprint kandidat VoltageOS mengacu pada firmware Global `TKFMIXM`, berbeda dari firmware Indonesia user `TKFIDXM`; konfigurasi identitas firmware tidak boleh disalin begitu saja.
5. Defconfig sweet pada kernel branch `17` belum diverifikasi dan commit pairing belum dipastikan.
6. Belum ada bukti bahwa kernel, vendor blobs, firmware, HAL, SELinux policy, dan partisi cocok satu sama lain.
7. Tidak ada checksum atau prosedur pemulihan resmi dari maintainer port.

## Ketentuan sumber
- Jangan memakai sumber untuk `sweetin` India atau perangkat lain sebagai pengganti firmware Indonesia.
- Catat URL, branch, commit SHA, lisensi, dan tanggal pemeriksaan.
- Jangan memasukkan kredensial, token, keybox, atau file proprietary yang tidak boleh didistribusikan.
- Jangan membuat direktori source berisi placeholder lalu menganggapnya sebagai source valid.
- Jangan jalankan build yang mengunduh atau mem-flash sumber yang belum diverifikasi.
# Inventaris Sumber — sweet

## Identitas perangkat dan firmware
- Target: Redmi Note 10 Pro global/Indonesia, codename `sweet`.
- Model global yang tercantum di dokumentasi LineageOS: M2101K6G / M2101K6R.
- Varian India: M2101K6P (codename keluarga sama, tetapi bukan paket firmware yang boleh dipertukarkan sembarangan).
- Firmware yang dilaporkan terpasang: `V14.0.2.0.TKFIDXM`, MIUI 14 / Android 13, Indonesia.
- SoC: Qualcomm Snapdragon 732G / SM7150-AC.
- RAM/penyimpanan: 8 GB / 128 GB.

Rujukan LineageOS mencantumkan paket Indonesia `V14.0.2.0.TKFIDXM` untuk sweet dan membedakannya dari firmware India `TKFINXM`. Jangan mengganti firmware Indonesia dengan firmware India atau varian lain.

## Kandidat sumber publik (belum disahkan untuk HyperOS 4)
| Komponen | Kandidat | Status dan batasan |
|---|---|---|
| Device tree | https://github.com/VoltageOS-Devices/device_xiaomi_sweet | Repositori publik bertanda branch Android 17; kandidat pemeriksaan, bukan bukti kompatibilitas HyperOS 4. |
| Device tree / kernel / vendor yang diajukan maintainer | https://github.com/CandyTrees/device_xiaomi_sweet ; https://github.com/tbyool/android_kernel_xiaomi_sm6150 ; https://github.com/CandyTrees/vendor_xiaomi_sweet | Disebut dalam aplikasi maintainer Axion untuk sweet/sweetin. Aplikasi maintainer bukan pengujian port HyperOS 4; branch/commit dan lisensi perlu diperiksa. |
| Kernel upstream Xiaomi | https://github.com/MiCode/Xiaomi_Kernel_OpenSource (branch `sweet-r-oss`) | Sumber kernel resmi yang terdaftar untuk Android R; tidak otomatis cukup untuk Android 17. |
| Base HyperOS 4 port | Video publik menyebut @maxmax59 dan versi 4.0.0.9 CN | Tidak ada URL unduhan valid pada deskripsi; belum ada paket, checksum, changelog teknis, atau manifest yang dapat diverifikasi. |

## Bukti web yang diperiksa
- LineageOS device metadata: https://github.com/LineageOS/lineage_wiki/blob/main/_data/devices/sweet_variant1.yml
- Maintainer application: https://github.com/AxionAOSP/official_devices/issues/583
- Kandidat device tree Android 17: https://github.com/VoltageOS-Devices/device_xiaomi_sweet
- Kernel source index: https://github.com/MiCode/Xiaomi_Kernel_OpenSource
- Port HyperOS 4 yang disebut video: https://www.youtube.com/watch?v=2P9N_mAvjLI

## Status verifikasi
**BELUM LULUS untuk kompilasi HyperOS 4.**

Alasan:
1. Tidak ada paket base HyperOS 4 yang dapat diunduh dan diperiksa.
2. Belum ada manifest yang memetakan repositori dan commit yang dipakai port.
3. Device tree Android 17 AOSP/VoltageOS tidak sama dengan device tree port HyperOS proprietary.
4. Belum ada bukti bahwa kernel, vendor blobs, firmware, HAL, SELinux policy, dan partisi cocok satu sama lain.
5. Tidak ada checksum atau prosedur pemulihan resmi dari maintainer port.

## Ketentuan sumber
- Jangan memakai sumber untuk `sweetin` India atau perangkat lain sebagai pengganti firmware Indonesia.
- Catat URL, branch, commit SHA, lisensi, dan tanggal pemeriksaan.
- Jangan memasukkan kredensial, token, keybox, atau file proprietary yang tidak boleh didistribusikan.
- Jangan membuat direktori source berisi placeholder lalu menganggapnya sebagai source valid.
- Jangan jalankan build yang mengunduh atau mem-flash sumber yang belum diverifikasi.
# Status porting HyperOS 4 / Android 17 untuk sweet

Pemeriksaan: 1 Januari 2027

## Target yang dikunci
- Redmi Note 10 Pro Global/Indonesia
- Codename: `sweet` (bukan `sweetin`)
- Model yang tercatat di LineageOS: M2101K6G / M2101K6R
- Firmware pengguna: `V14.0.2.0.TKFIDXM`
- Target: HyperOS 4, Android 17

## Sumber publik yang ditemukan

| Komponen | Repositori | Ref yang terlihat | Status |
|---|---|---|---|
| Device tree | https://github.com/CandyTrees/device_xiaomi_sweet | branch `16.2`, commit `c58df42485980d39fc23456c1827245acd943000` | Ada, tetapi branch yang terlihat Android 16.2; belum cocok untuk target 17 |
| Vendor | https://github.com/CandyTrees/vendor_xiaomi_sweet | branch `lineage-23.2`, commit `83d605c51d722a1b190a0c6328da378d4765bd59` | Ada, tetapi basis lineage-23.2; belum terbukti cocok Android 17 / HyperOS |
| Kernel | https://github.com/tbyool/android_kernel_xiaomi_sm6150 | branch `17.0`, commit `7b636f1f3f1bf3cac5ef41789274d55cddd0609c` | Kandidat kernel Android 17; perlu audit konfigurasi, toolchain, defconfig, dan kompatibilitas vendor |
| Device tree alternatif | https://github.com/tequilaOSsweet/device_xiaomi_sweet | repositori publik | Kandidat tambahan; branch/commit target harus diverifikasi sebelum dipakai |

Repositori sumber di atas bukan bukti bahwa port HyperOS 4 sudah tersedia. Keberadaan branch bernama 17.0 pada kernel tidak membuktikan bahwa seluruh stack perangkat sudah siap.

## Penghalang utama
1. Belum ada base HyperOS 4 Android 17 yang dapat diunduh dan diverifikasi checksum serta izin redistribusinya.
2. Device tree Android 17 yang cocok belum dipastikan.
3. Vendor blobs yang cocok dengan target Android 17 dan firmware Indonesia belum dipastikan.
4. Belum ada manifest lengkap berisi URL, commit penuh, checksum arsip, lisensi/izin, dan verifikasi maintainer.
5. Belum ada build host Android dengan ruang disk, RAM, dan waktu kompilasi memadai yang terhubung ke proyek ini.
6. Belum ada hasil boot/test dari unit fisik pengguna.

## Urutan pengerjaan
- Audit isi device tree dan kernel branch kandidat; jangan hanya mengandalkan nama branch.
- Cocokkan versi kernel, vendor interface, VINTF, sepolicy, partisi dinamis, fstab, init, dan firmware.
- Dapatkan base HyperOS 4 yang sah dan terverifikasi dari maintainer yang berwenang.
- Isi `sources.lock.json` hanya setelah setiap sumber lolos pemeriksaan.
- Baru setelah itu buat workflow build yang benar-benar mengompilasi target, mengarsipkan log, checksum, dan artefak.
- Uji boot dan fungsi perangkat sebelum menyebut ZIP layak dipasang.

## Batas keselamatan
- Jangan memakai donor Xiaomi 17 `pudding` sebagai firmware flash untuk `sweet`.
- Jangan menggabungkan `sweet` dan `sweetin` tanpa bukti kompatibilitas per model.
- Jangan mematikan AVB/verity, mengubah kebijakan ADB menjadi tidak aman, memalsukan status konsistensi build, atau membuang metadata fs-verity.
- Jangan menyertakan keybox, token, kredensial, atau blob proprietary tanpa izin.
- Jangan membuat workflow yang mengunduh dan mengeksekusi skrip port tidak diaudit.

## Status saat pemeriksaan
**HOLD — belum siap kompilasi HyperOS 4.** Sumber publik untuk beberapa komponen sweet ditemukan, termasuk kandidat kernel Android 17, tetapi base HyperOS 4 dan pasangan device tree/vendor yang kompatibel belum terverifikasi. Tidak ada ZIP ROM yang dihasilkan oleh pemeriksaan ini.

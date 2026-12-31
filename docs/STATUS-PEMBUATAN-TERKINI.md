# Status Pemeriksaan dan Pembuatan — 1 Januari 2027

## Keputusan
**HOLD — build HyperOS 4 Android 17 belum dapat dijalankan secara valid. Tidak ada ROM ZIP yang dihasilkan.**

## Identitas target
- Perangkat: Redmi Note 10 Pro global/Indonesia, codename `sweet`.
- Firmware acuan: `V14.0.2.0.TKFIDXM` (MIUI 14 / Android 13).
- Konfigurasi perangkat yang dilaporkan: RAM 8 GB, penyimpanan 128 GB.
- Varian `sweetin` India tidak termasuk target.

## Pemeriksaan repositori
- Root repositori hanya berisi `.github/`, `README.md`, dan `docs/`.
- Workflow yang tersedia: `.github/workflows/preflight.yml`.
- Direktori dan sumber build `device/`, `kernel/`, `vendor/`, dan `firmware/` belum tersedia sebagai source yang dapat diverifikasi di repositori.
- Dua run workflow sebelumnya berakhir gagal pada langkah pemeriksaan direktori sumber:
  - Run 53038246561: gagal.
  - Run 53040027487: gagal.
- Run 53040027487 berhasil checkout repository, lalu gagal pada langkah `Check required source directories`.
- Belum ada GitHub Release atau artefak ROM yang dapat dibuktikan pada repositori saat pemeriksaan ini.

## Input wajib yang belum tersedia
1. Base ROM HyperOS 4 Sweet `HOS4.0.0.9_CN_Sweet_A17-vFINAL.zip` dari sumber maintainer yang dapat diverifikasi, beserta SHA-256 tepercaya.
2. Donor Xiaomi 17 China `OS4.0.4.0.XPCCNXM`, asal-usul dan checksum yang dapat diverifikasi.
3. Manifest yang mem-pin commit device tree, kernel, vendor, common tree, dan dependencies.
4. Patch/binary tambahan yang diminta builder, dengan asal, ABI, lisensi, dan checksum yang jelas.
5. Lingkungan build Linux yang memadai dan ruang disk besar untuk image Android.

## Risiko yang tetap diblokir
- Jangan gunakan downloader yang menganggap ukuran file sebagai verifikasi integritas.
- Jangan gunakan patch yang menonaktifkan ADB secure, memaksa `Build.isBuildConsistent()` selalu true, atau menghapus metadata fs-verity.
- Jangan menonaktifkan AVB/verity atau menjalankan skrip flash yang tidak memeriksa codename, model, partisi, firmware, dan checksum.
- Jangan menggabungkan `sweetin`/firmware India dengan target `sweet` Indonesia.
- Jangan mengklaim Play Integrity atau Play Protect certification berhasil tanpa pengujian nyata; jangan memakai keybox/identitas attestation pihak lain.

## Tindakan yang sudah dilakukan
- Memeriksa daftar file root dan workflow pada branch `main`.
- Membaca inventaris sumber dan audit kecocokan yang tersimpan.
- Memeriksa hasil run GitHub Actions dan langkah yang gagal.
- Memeriksa ulang referensi publik HyperOS 4 yang disebut untuk Sweet. Deskripsi video yang ditemukan masih menampilkan placeholder pada tautan unduhan ROM dan kanal dukungan; belum merupakan sumber paket.
- Tidak menjalankan builder atau flasher yang berisiko dan tidak membuat artefak ROM palsu.

## Syarat untuk melanjutkan
Build hanya dapat dimulai setelah input wajib di atas tersedia dan diverifikasi. Setelah itu lakukan validasi checksum, ekstraksi di lingkungan terisolasi, pemeriksaan partisi/VINTF/SELinux/AVB, kompilasi dengan log, pemeriksaan output, dan pembuatan SHA-256 rilis. Uji pada perangkat cadangan sebelum instalasi pada perangkat utama.

**Status akhir: persiapan dan audit terdokumentasi; kompilasi belum dimulai; ZIP instalasi belum tersedia.**

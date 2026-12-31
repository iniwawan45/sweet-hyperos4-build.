# Persiapan Build Kandidat HyperOS 4 — Redmi Note 10 Pro (sweet)

Tanggal pemeriksaan: 1 Januari 2027

## Status saat ini

**BELUM SIAP BUILD.** Dokumen ini memisahkan sumber yang ditemukan dari masukan yang benar-benar tersedia. Adanya skrip build tidak berarti file ROM, patch, atau hasil build sudah tersedia.

Target perangkat yang harus dipertahankan:
- Redmi Note 10 Pro Global/Indonesia, codename `sweet` (bukan `sweetin`).
- Firmware yang dilaporkan: `V14.0.2.0.TKFIDXM` (Indonesia).
- RAM 8 GB / penyimpanan 128 GB.
- Target proyek: HyperOS 4 / Android 17, port komunitas, bukan rilis resmi Xiaomi.

## Kandidat yang ditemukan

Repositori kandidat: https://github.com/RXSH06/RN10PRO/tree/3db6656ba1d3e498891b7e16285ebadf47d61ce1/HyperOS

Dokumentasi kandidat menyebut:
- Base/hardware stack: `HOS4.0.0.9_CN_Sweet_A17-vFINAL.zip` oleh @maxmaxim59, beserta `reference_partitions/`.
- Donor software: Xiaomi 17 China `OS4.0.4.0.XPCCNXM`, diekstrak ke `2_PORT_ROM/extracted_port/`.
- Workspace: `3_BUILD_WORKSPACE/selinux_contexts/`, `working/`, dan `patches/`.
- Tool host: EROFS utilities, `lpmake`, `simg2img`, AVB tools, Android platform-tools, Python 3, e2fsprogs.
- Skrip yang didokumentasikan: `scripts/build_actual_port.py` dan `scripts/make_recovery_zip.py`.

Tautan file:
- Panduan: https://github.com/RXSH06/RN10PRO/blob/3db6656ba1d3e498891b7e16285ebadf47d61ce1/HyperOS/README.md
- Builder: https://github.com/RXSH06/RN10PRO/blob/3db6656ba1d3e498891b7e16285ebadf47d61ce1/HyperOS/scripts/build_actual_port.py
- Downloader donor: https://github.com/RXSH06/RN10PRO/blob/3db6656ba1d3e498891b7e16285ebadf47d61ce1/HyperOS/scripts/download_donor_parallel.py

## Daftar masukan yang wajib tersedia

| Masukan | Lokasi yang disebut kandidat | Status verifikasi |
| --- | --- | --- |
| ZIP base HyperOS 4 untuk sweet dari maintainer | `1_INPUT_ROM/HOS4.0.0.9_CN_Sweet_A17-vFINAL.zip` | Belum tersedia/terverifikasi |
| Partisi referensi base sweet | `1_INPUT_ROM/reference_partitions/` | Belum tersedia/terverifikasi |
| Arsip Fastboot donor Xiaomi 17 China | `2_PORT_ROM/pudding_images_OS4.0.4.0.XPCCNXM.tgz` (nama keluaran downloader) | URL dan ukuran tertulis di skrip; belum diunduh dan checksum belum diverifikasi |
| Image donor hasil ekstrak | `2_PORT_ROM/extracted_port/` | Belum tersedia |
| SELinux contexts | `3_BUILD_WORKSPACE/selinux_contexts/` | Belum tersedia |
| Patch inputs dan framework hasil patch | `3_BUILD_WORKSPACE/patches/` | Belum lengkap; README meminta sejumlah masukan hasil kompilasi/patch manual |
| Tool host dan versi terpin | `tools/` | Belum disiapkan atau diuji bersama |
| Manifest sumber, lisensi, dan checksum | Manifest/berkas checksum | Belum tersedia |

**Catatan penting:** README kandidat menyebut patch tambahan seperti `patches/lights/lights.sm6150.so`, patched framework archives, apps, overlays, wallpaper resources, dan signing material lokal. File-file ini tidak dapat dibuat dengan sekadar membuat folder kosong. Sumber, asal-usul, kompatibilitas, dan lisensinya harus diverifikasi.

## Pemeriksaan teknis sebelum build

1. Dapatkan tautan resmi/terverifikasi dari maintainer untuk ZIP base sweet; catat ukuran, SHA-256, tanggal, dan izin penggunaan.
2. Cocokkan base dengan codename `sweet`, bukan hanya nama Redmi Note 10 Pro; minta konfirmasi tertulis bahwa varian Global/Indonesia didukung.
3. Verifikasi arsip donor Xiaomi 17 dan checksum dari sumber yang tepercaya. Jangan menganggap ukuran file yang ditulis di skrip sebagai checksum.
4. Audit skrip downloader: pastikan HTTP Range benar-benar dipenuhi server, setiap segmen tepat ukurannya, dan arsip gabungan lolos pemeriksaan arsip serta checksum. Skrip kandidat memakai ukuran tetap dan belum menyediakan SHA-256 tepercaya.
5. Audit seluruh path masukan builder dan patch; pastikan tidak ada file wajib yang hilang atau placeholder.
6. Catat commit SHA seluruh skrip, base, donor, patch, dan tool. Jangan membangun dari branch yang berubah-ubah.
7. Periksa lisensi serta hak distribusi proprietary blobs dan materi vendor.
8. Jalankan build hanya pada runner Linux dengan ruang disk memadai untuk arsip donor sekitar 11.8 GB, hasil ekstraksi, workspace, image partisi, dan ZIP keluaran.
9. Simpan log penuh, checksum SHA-256 semua output, dan daftar image/partisi yang dibuat.
10. Uji di perangkat cadangan: boot, modem/SIM, panggilan, data seluler, Wi-Fi, Bluetooth, kamera, audio, fingerprint, sensor, enkripsi, SELinux, thermal, dan recovery.

## Gerbang keselamatan

- Jangan cross-flash firmware India `TKFINXM` ke perangkat Global/Indonesia `TKFIDXM`.
- Jangan gunakan fingerprint Global sebagai klaim kompatibilitas Indonesia tanpa dasar firmware yang benar.
- Jangan flash ZIP hasil port sebelum checksum, isi partisi, skrip installer, dan prosedur pemulihan diaudit.
- Skrip kandidat menyebut penulisan beberapa partisi dan penonaktifan pemeriksaan Verified Boot. Ini memerlukan review manual sebelum digunakan.
- Jangan menyertakan token, password, keybox, private signing key, atau data pribadi ke repository.
- Play Integrity/Play certification tidak dijamin oleh proses build.

## Status akhir persiapan

- [x] Identitas perangkat dan firmware target dicatat.
- [x] Repositori kandidat dan panduan build ditemukan.
- [x] Kebutuhan base, donor, workspace, patch, dan tool diinventarisasi.
- [ ] Base HyperOS 4 sweet tersedia dan checksum diverifikasi.
- [ ] Donor Xiaomi 17 tersedia dan checksum diverifikasi.
- [ ] Semua patch dan tool tersedia, versinya dipin, dan lisensinya jelas.
- [ ] Manifest sumber dan konfigurasi build tervalidasi.
- [ ] Build dijalankan dan log berhasil.
- [ ] Recovery ZIP dihasilkan dan checksum diverifikasi.
- [ ] Uji perangkat nyata lulus.

**Keputusan: HOLD.** Persiapan dokumentasi selesai, tetapi kompilasi belum boleh dimulai sampai semua masukan wajib terverifikasi.
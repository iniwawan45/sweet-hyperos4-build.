# Input Wajib untuk Melanjutkan Port HyperOS 4 — sweet

Tanggal audit: 1 Januari 2027  
Target: Redmi Note 10 Pro Global/Indonesia, `sweet`, firmware acuan `V14.0.2.0.TKFIDXM`.

## Keputusan saat ini

**HOLD — tidak ada kompilasi atau instalasi yang aman untuk dijalankan.** Repositori proyek saat ini berisi dokumentasi dan pemeriksaan awal, bukan source tree atau base ROM. Workflow `preflight.yml` hanya memeriksa keberadaan direktori; workflow itu bukan compiler.

Saya tidak akan mengisi direktori `device/`, `kernel/`, atau `vendor/` dengan file kosong, menyalin source AOSP yang tidak cocok, atau mengarang checksum/commit. Itu akan membuat status proyek tampak siap padahal tidak.

## Paket masukan yang harus diberikan maintainer

### A. Base HyperOS 4 khusus sweet
- URL unduhan asli dari maintainer port (bukan mirror anonim/video).
- Nama dan versi persis paket.
- Konfirmasi tertulis codename yang didukung: `sweet` (bukan otomatis `sweetin`).
- Firmware minimum dan region yang didukung; harus dijelaskan apakah `TKFIDXM` Indonesia didukung.
- SHA-256 yang diterbitkan maintainer atau manifest tepercaya.
- Lisensi/izin penggunaan untuk proses port dan distribusi.

### B. Donor dan bahan proprietary
- URL donor yang sah, versi/build ID, ukuran, dan SHA-256 tepercaya.
- Daftar partisi yang diambil dan pemetaan donor-ke-target.
- Provenance, ABI, versi, checksum, dan izin penggunaan untuk setiap blob/binary tambahan.
- Jangan masukkan keybox, attestation key, token, kredensial, atau private signing key ke repository.

### C. Manifest source yang immutable
Untuk setiap repositori device, common, kernel, vendor, hardware, dan dependency, catat:
- URL repositori;
- branch/tag asal;
- commit SHA penuh (40 karakter);
- lisensi;
- hubungan kompatibilitas dengan base HyperOS 4 yang dipakai.

Branch bernama `17` atau `17.0` saja tidak cukup. Semua commit harus dipasangkan dan dibuktikan cocok sebagai satu stack.

### D. Bukti kompatibilitas perangkat
- Model perangkat dan codename yang diuji.
- Firmware regional yang menjadi basis.
- Skema partisi, dynamic partitions, ukuran partisi, boot image format, VINTF/vendor API.
- Kernel defconfig, DTBO, vendor modules, SELinux policy, AVB/verity.
- Catatan hasil uji boot, modem/SIM, kamera, audio, fingerprint, sensor, enkripsi, thermal, dan recovery.

## Penolakan otomatis (fail closed)

Jangan mulai build jika salah satu kondisi berikut terjadi:
- base atau donor tidak memiliki checksum SHA-256 tepercaya;
- codename/region tidak cocok atau belum dijelaskan;
- commit source tidak dipin;
- blob/binary tidak memiliki asal-usul, ABI, atau izin penggunaan yang jelas;
- builder mematikan ADB secure, memaksa pemeriksaan konsistensi selalu lolos, menghapus fs-verity, atau menurunkan keamanan tanpa justifikasi yang dapat diaudit;
- installer menulis partisi tanpa pemeriksaan perangkat, ukuran image, checksum, dan prosedur pemulihan.

## Catatan regional

Target proyek adalah `sweet` Global/Indonesia dengan firmware yang dilaporkan `V14.0.2.0.TKFIDXM`. Jangan menggantinya dengan firmware India `TKFINXM`, tree `sweetin`, atau fingerprint Global `TKFMIXM` tanpa bukti kompatibilitas resmi dari maintainer. RAM 8 GB dan penyimpanan 128 GB tidak mengubah syarat kompatibilitas firmware/partisi.

## Yang bisa dilakukan setelah semua masukan tersedia

1. Validasi SHA-256 sebelum ekstraksi.
2. Ekstrak di runner terisolasi dan audit arsip/path traversal.
3. Cocokkan manifest source, partisi, VINTF, kernel, vendor, SELinux, dan AVB.
4. Jalankan build dengan log lengkap dan commit yang dipin.
5. Periksa output ZIP dan image, lalu buat SHA-256.
6. Publikasikan sebagai artefak uji saja; jangan beri label siap pakai sebelum pengujian pada perangkat cadangan dan prosedur pemulihan lulus.

## Status artefak

- Source tree lengkap: **belum tersedia**
- Base HyperOS 4 sweet terverifikasi: **belum tersedia**
- Donor terverifikasi: **belum tersedia**
- Build berhasil: **belum**
- ROM ZIP: **belum ada**
- Release/checksum: **belum ada**

Dokumen ini sengaja tidak mengubah status HOLD menjadi READY. Tujuannya mencegah source yang belum terbukti atau file palsu diperlakukan sebagai ROM yang bisa dipasang.

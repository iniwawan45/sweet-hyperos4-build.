# Audit Lanjutan Sumber HyperOS 4 — 1 Januari 2027

## Keputusan
**STATUS: HOLD / TIDAK AMAN UNTUK BUILD ATAU FLASH.**

Audit ini memeriksa repositori proyek sendiri dan kandidat port publik `RXSH06/RN10PRO` pada commit `3db6656ba1d3e498891b7e16285ebadf47d61ce1`. Kandidat tersebut berisi skrip port yang nyata, tetapi keberadaan skrip bukan bukti bahwa ROM berhasil dibuat, cocok untuk varian Indonesia, atau aman dipasang.

## Identitas target
- Redmi Note 10 Pro global/Indonesia, codename `sweet`.
- Firmware yang dilaporkan: `V14.0.2.0.TKFIDXM`.
- Jangan samakan dengan `sweetin` atau firmware India `TKFINXM`.
- Jangan gunakan fingerprint Global `TKFMIXM` sebagai identitas firmware Indonesia.

## Hasil audit kandidat RXSH06/RN10PRO

### 1. Prasyarat base dan donor belum terpenuhi
README kandidat meminta:
- Base `HOS4.0.0.9_CN_Sweet_A17-vFINAL.zip` dari @maxmax59.
- Donor Xiaomi 17 China `OS4.0.4.0.XPCCNXM`.
- Hasil ekstraksi partisi referensi dan donor.
- Patch tambahan framework, aplikasi, overlay, wallpaper, HAL lights, file konteks SELinux, tools EROFS/lpmake/AVB dan signing material.

README tidak menyertakan tautan unduhan base Sweet, checksum base, manifest source yang memetakan commit, atau bukti bahwa semua patch tersedia. Endpoint Releases repositori kandidat yang diperiksa tidak menyediakan rilis GitHub. Video promosi yang menyebut port 4.0.0.9 juga masih memiliki placeholder tautan unduhan, bukan URL ROM yang bisa diverifikasi.

### 2. Pengunduh donor tidak aman untuk dipercaya sebagai verifikasi
File: `HyperOS/scripts/download_donor_parallel.py`

Masalah:
- Hanya memeriksa ukuran file `11,819,347,140` byte dan kemudian menyebut paket "verified". Ukuran bukan checksum kriptografis.
- Tidak memeriksa SHA-256 dari sumber resmi/manifest tepercaya.
- Tidak memvalidasi status HTTP 206 dan header Content-Range untuk setiap segmen.
- Tidak memastikan tiap segmen memiliki panjang yang tepat sebelum digabung.
- Worker thread dapat gagal tetapi kegagalannya tidak dikumpulkan dan diteruskan dengan benar ke thread utama.
- File final yang ukurannya cocok dapat dilewati tanpa pemeriksaan isi.
- URL donor ditulis langsung di skrip; belum dibuktikan ketersediaan dan konsistensi arsipnya pada saat audit.

Tindakan: jangan gunakan skrip ini untuk mengunduh input produksi sebelum diganti dengan downloader yang memvalidasi HTTP Range, ukuran setiap segmen, SHA-256 tepercaya, dan kegagalan worker. Jangan menyatakan donor tervalidasi hanya karena ukuran cocok.

### 3. Builder melakukan perubahan keamanan yang tidak dapat diterima
File: `HyperOS/scripts/build_actual_port.py`

Temuan langsung pada kode:
- Mengubah `ro.adb.secure=1` menjadi `ro.adb.secure=0` dan menambahkan `ro.debuggable=1` di vendor default.prop.
- Mengaktifkan properti ADB/debug tambahan.
- Mengganti fingerprint vendor/odm dengan string buatan `RXSH OS 4.0`.
- Memanggil patch `Build.isBuildConsistent() -> permanently true`, yang memaksa pemeriksaan konsistensi selalu lolos, bukan memperbaiki ketidaksesuaian sebenarnya.
- Menghapus metadata fs-verity pada berkas tertentu.
- Mengandalkan patch framework dan binary HAL eksternal yang tidak disertakan atau tidak diverifikasi dalam input.

Risiko: menurunkan keamanan ADB, menyamarkan masalah ketidakcocokan partisi/build, mengubah mekanisme integritas file, dan memasukkan binary yang asal-usul/kompatibilitasnya belum dibuktikan.

Tindakan wajib:
- Hapus modifikasi yang mematikan autentikasi ADB dan mengaktifkan debug ADB secara default.
- Hapus bypass konsistensi build; selesaikan mismatch fingerprint dan properti secara benar berdasarkan manifest dan firmware target.
- Jangan menghapus fs-verity atau mengganti HAL tanpa sumber, hash, lisensi, ABI, dan uji perangkat.
- Pertahankan SELinux enforcing dan kebijakan keamanan yang sesuai.

### 4. Skrip flash memiliki risiko perangkat dan keamanan
File: `HyperOS/scripts/templates/flash_all.sh` dan `updater-script`

Temuan:
- Mem-flash `dtbo`, `boot`, `cust`, `vbmeta`, dan `super`.
- Menonaktifkan verifikasi AVB/verity.
- Mengizinkan identitas `sweet` maupun `sweetin`, padahal target proyek ini hanya varian global/Indonesia `sweet`.
- Tidak memeriksa model perangkat secara lebih ketat atau memverifikasi checksum semua image sebelum menulis partisi.
- Recovery script menulis langsung ke block device partisi.

Risiko: salah varian, salah firmware, image rusak, atau layout partisi berbeda dapat menyebabkan bootloop/brick dan kehilangan data. Nonaktifkan verified boot hanya bila memang diwajibkan dan didukung oleh desain ROM yang telah diaudit; jangan jadikan default.

Tindakan wajib:
- Batasi target ke perangkat/model yang benar-benar diuji untuk `sweet`; jangan gabungkan sweetin tanpa matriks kompatibilitas yang terbukti.
- Tambahkan validasi codename, model, firmware minimum, ukuran/hash image dan ruang partisi sebelum flash.
- Sediakan prosedur pemulihan yang teruji.
- Jangan menjalankan skrip flash pada perangkat pengguna selama audit.

### 5. Paket recovery ZIP belum terbukti lengkap
File `make_recovery_zip.py` mensyaratkan `boot.img`, `dtbo.img`, `cust.img`, `vbmeta_disabled.img`, dan `super.img`. Builder yang diperiksa secara eksplisit menyiapkan boot dan super, sedangkan keberadaan/asal-usul dtbo, cust, dan vbmeta_disabled harus dibuktikan dari input lain. Skrip packaging memakai MD5 untuk membandingkan isi ZIP dengan file lokal; ini hanya pemeriksaan konsistensi packaging, bukan autentikasi sumber atau bukti keamanan. Rilis harus menyertakan SHA-256 final.

## Informasi Android 17 yang ditemukan
Indeks ROM publik menampilkan build Android 17 untuk `sweetin` (PixelOS) dengan checksum SHA-256. Itu bukan bukti HyperOS 4 dan bukan target yang boleh otomatis dipakai untuk varian `sweet` Indonesia. Kanal komunitas juga menampilkan port Android 16 dan AOSP Android 17, tetapi bukan base HyperOS 4 terverifikasi untuk konfigurasi ini.

## Perbaikan yang disiapkan pada proyek ini
1. Pertahankan status HOLD dan jangan menjalankan workflow kompilasi dari sumber yang belum lengkap.
2. Jangan menyalin skrip kandidat ke repositori utama sebagai workflow build.
3. Jadikan checksum SHA-256 dan manifest sumber sebagai prasyarat wajib.
4. Tolak modifikasi ADB tidak aman, bypass konsistensi build, dan binary patch tanpa provenance.
5. Wajibkan pemeriksaan target `sweet` Indonesia, firmware `TKFIDXM`, VINTF, vendor API, kernel config, SELinux, AVB, partisi dinamis, serta lisensi blob.
6. Setelah input lolos audit, buat workflow build yang dipin ke commit SHA, menyimpan log, menguji artefak, dan menerbitkan checksum. Workflow build belum dibuat karena input dasarnya belum tersedia.

## Bukti dan tautan yang diperiksa
- Kandidat port README: https://github.com/RXSH06/RN10PRO/blob/3db6656ba1d3e498891b7e16285ebadf47d61ce1/HyperOS/README.md
- Builder: https://github.com/RXSH06/RN10PRO/blob/3db6656ba1d3e498891b7e16285ebadf47d61ce1/HyperOS/scripts/build_actual_port.py
- Downloader: https://github.com/RXSH06/RN10PRO/blob/3db6656ba1d3e498891b7e16285ebadf47d61ce1/HyperOS/scripts/download_donor_parallel.py
- Recovery packager: https://github.com/RXSH06/RN10PRO/blob/3db6656ba1d3e498891b7e16285ebadf47d61ce1/HyperOS/scripts/make_recovery_zip.py
- Fastboot flasher: https://github.com/RXSH06/RN10PRO/blob/3db6656ba1d3e498891b7e16285ebadf47d61ce1/HyperOS/scripts/templates/flash_all.sh
- Recovery installer: https://github.com/RXSH06/RN10PRO/blob/3db6656ba1d3e498891b7e16285ebadf47d61ce1/HyperOS/scripts/templates/updater-script
- Video promosi (deskripsi tautan unduhan masih placeholder): https://www.youtube.com/watch?v=2P9N_mAvjLI
- Indeks build Android 17 sweetin (bukan HyperOS 4 sweet Indonesia): https://xmfirmwareupdater.com/custom/sweetin/

## Kesimpulan akhir
**Belum ada ROM HyperOS 4 yang dapat dinyatakan siap untuk Redmi Note 10 Pro Indonesia milik pengguna.** Audit sumber menemukan skrip kandidat dengan perubahan keamanan berisiko. Jangan unduh base dari mirror tak dikenal, jangan jalankan downloader lama, dan jangan flash ZIP dari kandidat ini. Lanjutkan hanya setelah maintainer memberikan base asli, checksum SHA-256, instruksi yang cocok untuk `sweet` Indonesia, serta bukti sumber dan patch yang dapat diaudit.

## Pemeriksaan sumber tambahan — 1 Januari 2027

### Donor Xiaomi 17
- Paket `OS4.0.4.0.XPCCNXM` tercatat sebagai HyperOS 4 Android 17 untuk Xiaomi 17 dengan codename `pudding`, wilayah China (CNXM), bukan Redmi Note 10 Pro.
- Indeks firmware yang diperiksa menyebut paket fastboot sekitar 11 GB dan MD5 `3cef583e466f25b2379238d012b7bff1`; MD5 bukan SHA-256 dan tidak cukup sebagai satu-satunya validasi integritas.
- Kandidat builder `RXSH06/RN10PRO` memuat URL donor di `HyperOS/scripts/download_donor_parallel.py`, tetapi downloader menandai file verified hanya dari ukuran. Karena validasi segmen dan SHA-256 tepercaya tidak dilakukan, URL itu hanya petunjuk asal paket, bukan sumber yang disahkan untuk build.
- Rujukan paket: https://xmfirmwareupdater.com/hyperos/pudding/stable/OS4.0.4.0.XPCCNXM/ dan https://rom.123wen.cn/en/firmware/xiaomi-17-pudding/cn/os4.0.4.0.xpccnxm/

### Base Sweet HyperOS 4
- Video yang mempromosikan port `4.0.0.9 CN` menyebut @maxmax59 dan file bernama `HOS4.0.0.9_CN_Sweet_A17-vFINAL.zip`.
- Deskripsi video tidak memberikan URL unduhan ROM atau kanal dukungan yang dapat diverifikasi; kolom unduhan masih berupa placeholder.
- README kandidat GitHub juga hanya menyebut nama file dan maintainer, tanpa URL unduhan atau SHA-256.
- Karena itu base Sweet belum berhasil diperoleh atau diverifikasi. Jangan membuat URL unduhan berdasarkan tebakan.

### Pemeriksaan kandidat GitHub
- Repositori https://github.com/RXSH06/RN10PRO memang ada dan commit `3db6656ba1d3e498891b7e16285ebadf47d61ce1` berisi skrip builder/patch, bukan paket ROM siap flash.
- README-nya meminta base Sweet, donor Xiaomi 17, patch tambahan, file konteks SELinux, binary HAL, tools EROFS/lpmake/AVB, dan signing material lokal.
- Skrip flash yang disertakan menulis beberapa partisi dan mematikan AVB/verity. Downloader donor tidak memverifikasi SHA-256. Repositori ini bukan sumber ZIP yang telah terbukti aman untuk perangkat pengguna.

### Kesimpulan setelah pemeriksaan tambahan
**Status tetap HOLD.** Donor Xiaomi 17 teridentifikasi sebagai paket untuk perangkat lain dan hanya kandidat bahan port. Base HyperOS 4 Sweet yang menjadi prasyarat inti belum memiliki URL unduhan dan SHA-256 yang dapat diverifikasi. Tidak ada file ROM yang layak diberikan untuk dipasang. Sumber yang tersedia telah dicatat; tidak ada paket yang diunduh atau di-flash.
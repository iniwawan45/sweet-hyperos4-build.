# Evaluasi kandidat HyperOS 3 Android 16 tambahan — Sweet

Tanggal evaluasi: 2027-01-01
Target proyek: Redmi Note 10 Pro Global/Indonesia, model yang dilaporkan M2101K6G, codename sweet, firmware V14.0.2.0.TKFIDXM.

## Kandidat A — port Indonesia OS3.0.1.0.WNRIDXM

Posting kanal Redmi Note 10 Pro Updates tanggal 5 Maret 2026:
https://t.me/s/RedmiNote10ProChannel?q=%23HyperOS

Paket:
- Nama: Garnet_ID_Global-OS3.0.1.0.WNRIDXM-16.0-Sweet-Sweet.zip
- SourceForge: https://sourceforge.net/projects/interstellar-project/files/ROM/Sweet/HyperOS%203.0/
- Basis yang dinyatakan: HyperOS 3 Garnet Indonesia
- Kernel default yang dinyatakan: Strix 4.14.356
- Maintainer/port: @mhddonip
- Recovery yang direkomendasikan posting: OrangeFox R11.1_7 unofficial by Aryan

Penilaian:
- Paling dekat dari sisi region karena rilis berlabel ID/WNRIDXM dan basis Garnet Indonesia.
- Tetap port komunitas, bukan firmware resmi Xiaomi untuk sweet.
- Changelog dan installer perlu dikonfirmasi khusus rilis.
- Arsip 4.5 GB pernah tercatat di SourceForge, tetapi bytes ZIP, SHA-256, struktur partisi, assert, firmware requirements, izin, dan kesesuaian perangkat belum diverifikasi.
- Changelog maintainer sebelumnya menyebut Sweetin belum diketahui apakah boot. Proyek ini hanya mengunci target sweet.

## Kandidat B — CraftyOS / XiaomiEU OS3.0.306.0.WNRCNXM

Posting kanal:
https://t.me/s/RedmiNote10ProChannel?q=%23HyperOS
Download yang ditautkan:
https://pixeldrain.com/u/zEFyHvxK
Changelog:
https://telegra.ph/OS303060-EU-Changelog-08-22

Catatan posting tanggal 22 Agustus 2026:
- HyperOS 3 Android 16 port, label OS3.0.306.0.WNRCNXM.
- Paket bernama xiaomi.eu_SWEET_OS3.0.306.0.WNRCNXM_16.zip.
- Basis disebut Garnet; changelog menyebut Garnet Base dan Fully RW.
- KernelSU 3.2.0 dan Strix Interstellar disebut default.
- Bug yang diumumkan: AOD kustom hanya bekerja di lock screen, lag scrolling pada sebagian aplikasi, crash Bluetooth extension.
- Kredit vendor: @llxcd_EG; kernel: @Mhddonip; overlay fix: @maxmaxim59; tester disebut dalam posting.

Penilaian:
- Lebih baru daripada Kandidat A, tetapi merupakan paket China/XiaomiEU (WNRCNXM), bukan ID.
- Metadata Pixeldrain menampilkan nama file, tetapi ukuran/checksum dan isi ZIP tidak berhasil diverifikasi lewat pemeriksaan ini.
- Changelog singkat bukan dokumentasi instalasi lengkap.
- Tidak boleh menganggapnya lebih cocok untuk firmware Indonesia hanya karena tanggalnya lebih baru.
- Tidak boleh flash sampai maintainer mengonfirmasi device target tepat M2101K6G/sweet, prasyarat firmware Sweet/ID, recovery, dan langkah instalasi khusus rilis.

## Sumber perangkat Android 16 yang ditemukan

- LineageOS device metadata mengidentifikasi M2101K6G sebagai Redmi Note 10 Pro Global dengan codename sweet dan mencantumkan firmware Indonesia V14.0.2.0.TKFIDXM: https://github.com/LineageOS/lineage_wiki/blob/main/_data/devices/sweet_variant1.yml
- Aplikasi maintainer Axion yang disetujui pada 13 Juli 2026 mengajukan device tree https://github.com/CandyTrees/device_xiaomi_sweet, kernel https://github.com/tbyool/android_kernel_xiaomi_sm6150, dan vendor https://github.com/CandyTrees/vendor_xiaomi_sweet. Ini bukti kandidat sumber AOSP/maintainer, bukan bukti bahwa ketiganya adalah source port HyperOS atau telah diuji bersama dengan paket port Garnet.
- Kernel AGNI Reforged mengiklankan dukungan Sweet Android 14–17: https://github.com/MasMasBertelur/los_kernel_xiaomi_sm6150/releases. Itu kernel LineageOS-based dan tidak otomatis dapat menggantikan kernel Strix yang dipaketkan oleh port HyperOS.

## Keputusan

Belum ada kandidat yang lolos gerbang instalasi:
1. Tidak ada ZIP yang berhasil diunduh dan diperiksa byte-per-byte.
2. Tidak ada SHA-256 tepercaya yang dicocokkan.
3. Belum ada bukti prasyarat firmware Indonesia dan recovery untuk M2101K6G.
4. Source AOSP yang diajukan maintainer bukan source port HyperOS dan tidak boleh dimasukkan ke manifest sebagai donor HyperOS.
5. Belum ada hasil boot-test independen yang dapat diverifikasi pada perangkat pengguna.

**Rekomendasi audit:** pertahankan Kandidat A sebagai kandidat utama karena regional ID, dan Kandidat B sebagai pembanding teknis saja. Jangan flash keduanya sebelum seluruh pemeriksaan selesai. Tidak ada ROM hasil build dari repositori ini.


## Pemeriksaan tambahan — kandidat kernel Strix

Repositori publik yang ditemukan dari referensi workflow kernel:
- Repository: https://github.com/Rattenfangers1/strix_sweet_sm6150
- Branch default yang terindeks: `A16-HOS/OOS`.
- Workflow yang dapat dibaca: `.github/workflows/MIUI14.yml`.
- Workflow tersebut menyiapkan toolchain Clang/GCC, menjalankan `make O=out vendor/sweet_defconfig`, lalu mengunggah artefak kernel/AnyKernel3. Ini adalah workflow build kernel, bukan workflow build ROM.
- Commit terbaru yang dikembalikan pencarian commit repositori: `335f103f154490db45fd571569a6e981c5e2eca6`, bertanggal 2025-07-27. Ini berarti nama cabang A16-HOS/OOS saja tidak cukup untuk membuktikan bahwa kernel tersebut telah divalidasi untuk port HyperOS 3 Android 16 yang sedang dievaluasi.
- Lisensi kernel, konfigurasi final, kecocokan dengan vendor/boot image kandidat A, dan hasil boot-test pada M2101K6G belum diverifikasi.

Keputusan:
- Catat repositori ini sebagai **lead sumber kernel untuk audit**, bukan sebagai sumber yang sudah disetujui.
- Jangan isi `sources.lock.json` dengan kernel ini sebagai dependency final dan jangan mengganti kernel bawaan port sebelum maintainer mengonfirmasi commit yang dipakai dan kecocokannya.
- Workflow kernel tidak menghasilkan ROM dan tidak menyelesaikan kekurangan donor/vendor/device-tree maupun verifikasi ZIP.

## Status setelah pemeriksaan tambahan

Gerbang build tetap HOLD. Tidak ada ZIP hasil build, tidak ada artefak ROM, dan belum ada dasar aman untuk instruksi flash. Langkah yang masih wajib: memperoleh dan memeriksa arsip port, menghitung SHA-256 dari berkas yang benar-benar diunduh, mengonfirmasi instruksi instalasi khusus rilis, serta mengunci source/commit dan lisensi yang benar-benar dipakai.


## Pemeriksaan lanjutan — recovery dan port pembanding

### Recovery OrangeFox yang lebih baru

Kanal perangkat memuat dua rilis recovery tidak resmi:
- OrangeFox R11.3_1, 8 Maret 2026: pengembang mengklaim dukungan dekripsi Android 12–16 (FBEv2) dan EROFS serta optimasi HyperOS/MIUI/AOSP.
- OrangeFox R11.3_2, 9 Maret 2026: disebut sebagai V2 yang lebih stabil; changelog menyebut kernel Linux 4.14.356 dan peningkatan EROFS/dekripsi.
- Post kanal: https://t.me/s/RedmiNote10ProChannel?before=2665

Ini adalah klaim rilis recovery komunitas, bukan verifikasi independen. Kedua post menandai Sweet dan Sweetin; jangan flash ke perangkat pengguna sebelum image, codename, checksum, dan dukungan maintainer untuk M2101K6G/sweet dipastikan.

### Instruksi instalasi kandidat Indonesia

Link instalasi yang dipasang pada post HyperOS ID mengarah ke:
https://telegra.ph/langkah-instalasiinstallation-steps-05-24

Halaman tersebut bertanggal **24 Mei 2025**, sedangkan port HyperOS 3 ID baru diumumkan 5 Maret 2026. Isinya menyebut OrangeFox 11.1_7, wipe data/cache/dalvik/metadata, firmware, flash ROM, reboot recovery, dan format data. Karena panduan lebih lama sekitar sepuluh bulan dari rilis port, instruksi tersebut **tidak boleh dipakai sebagai prosedur final** tanpa konfirmasi maintainer untuk ZIP OS3.0.1.0.WNRIDXM. Hindari melakukan wipe/flash berdasarkan panduan lama ini.

### Kandidat HyperOS 3 pembanding tambahan

Kanal juga mencantumkan:
- HyperOS 3.0.3.0 EEA, Android 16, dirilis 22 Maret 2026. Catatan: NFC tidak berfungsi; Strix kernel dan Apex vendor disebut bawaan. Ini bukan varian Indonesia. Post: https://t.me/s/RedmiNote10ProChannel?q=%23Port
- CraftyOS/XiaomiEU OS3.0.306.0.WNRCNXM, Android 16, dirilis 22 Agustus 2026. Catatan bug: AOD kustom hanya pada lock screen, lag scrolling pada sebagian aplikasi, Bluetooth extension crash. Changelog: https://telegra.ph/OS303060-EU-Changelog-08-22
- Port HyperOS Global OS3.0.5.0 Android 15, diperbarui 1 September 2026, diklaim hybrid dan bisa dipasang via recovery/fastboot; post menyuruh memakai OrangeFox resmi terbaru dan membaca panduan flash khusus. Karena Android 15 dan bukan IDXM, ini pembanding saja, bukan pengganti otomatis untuk target Android 16/Indonesia.

### Keputusan diperbarui

Kandidat Indonesia OS3.0.1.0.WNRIDXM tetap paling sesuai secara label regional untuk target pengguna, tetapi prosedur instalasinya belum terverifikasi untuk rilis tersebut. Recovery R11.3_2 adalah lead pemeriksaan, bukan rekomendasi instalasi final. Kandidat EEA/China/Global tetap pembanding, bukan pilihan otomatis.

Gerbang build tetap HOLD: ZIP belum diperiksa byte-per-byte, checksum belum cocok, dan belum ada konfirmasi maintainer atas recovery/firmware/instalasi spesifik perangkat. Belum ada ROM hasil build atau artefak yang dapat diberikan.


## Pemeriksaan sumber GitHub AOSP tambahan (bukan donor HyperOS)

Ditemukan dan dibaca beberapa repositori publik untuk perangkat `sweet`:

1. `CandyTrees/device_xiaomi_sweet`, branch `lineage-23.2`
   - `lineage_sweet.mk` mengidentifikasi produk sebagai Redmi Note 10 Pro / `sweet`, tetapi mewarisi konfigurasi AxionAOSP dan LineageOS.
   - Build fingerprint di file tersebut adalah MIUI 14 Android 13 Global (`V14.0.9.0.TKFMIXM`), bukan firmware Indonesia pengguna `V14.0.2.0.TKFIDXM`.
   - `BoardConfig.mk` mewarisi `device/xiaomi/sm6150-common` dan memasukkan `vendor/xiaomi/sweet/BoardConfigVendor.mk`.
   - Lisensi file yang diperiksa menyatakan SPDX Apache-2.0.
   - Ini sumber AOSP yang relevan untuk memahami perangkat, tetapi bukan device tree HyperOS dan tidak dapat otomatis dipakai sebagai sumber port.

2. `CandyTrees/vendor_xiaomi_sweet`, branch `lineage-23.2`
   - Repositori vendor terdeteksi, tetapi file proprietary manifest yang dicari tidak ditemukan pada path yang diuji.
   - Isi, asal blob, lisensi redistribusi, dan kecocokannya dengan ROM Garnet ID belum diverifikasi. Jangan salin ke proyek port.

3. `tbyool/android_kernel_xiaomi_sm6150`, branch `17.0`
   - Makefile mengidentifikasi kernel Linux 4.14.357 dan SPDX GPL-2.0.
   - Branch bernama `17.0`, bukan bukti bahwa ini kernel Strix 4.14.356 yang dibundel dalam port HyperOS 3 Indonesia.
   - Tidak ada bukti bahwa kernel ini cocok dengan vendor/boot image port tersebut. Tidak dipilih sebagai dependency.

4. `Rattenfangers1/strix_sweet_sm6150`, branch `A16-HOS/OOS`
   - Workflow yang dibaca membangun kernel melalui `vendor/sweet_defconfig`, bukan ROM lengkap.
   - Metadata lisensi dan commit yang dipakai oleh port ID belum terikat/terkonfirmasi. Tetap hanya lead audit.

### Dampak untuk build

Tidak ada repositori di atas yang dapat menggantikan donor Garnet ID, vendor port, atau source Strix yang benar-benar digunakan oleh maintainer. Menggabungkan device tree AOSP, vendor LineageOS, dan kernel Strix tanpa pemetaan partisi, ABI, modules, sepolicy, init, firmware, dan boot image akan berisiko menghasilkan ROM gagal boot atau merusak data.

Karena itu, `sources.lock.json` sengaja tetap tidak diisi dengan tebakan. Preflight harus tetap gagal/HOLD sampai sumber tepat, commit, lisensi/izin, dan checksum arsip aktual tersedia. Tidak ada build ROM yang dijalankan dari campuran source yang belum terbukti cocok.


## Pembaruan basis resmi Garnet Indonesia (pemeriksaan 2027-01-01)

Pencarian GitHub menemukan metadata firmware resmi Garnet Indonesia yang lebih baru daripada basis port Sweet yang tercatat:

- `OS3.0.1.0.WNRIDXM` — Android 16; metadata rilis mencantumkan recovery ZIP dan fastboot TGZ.
- `OS3.0.3.0.WNRIDXM` — Android 16; metadata fastboot mencantumkan build bertanggal 2026-03-19.
- `OS3.0.301.0.WNRIDXM` — Android 16; metadata fastboot mencantumkan build bertanggal 2026-05-14.
- `OS3.0.302.0.WNRIDXM` — Android 16; metadata fastboot mencantumkan build bertanggal 2026-07-30.
- `OS3.0.303.0.WNRIDXM` — Android 16; metadata fastboot mencantumkan build bertanggal 2026-10-28.

Sumber metadata dan tautan firmware resmi tercantum pada repositori XiaomiFirmwareUpdater:
https://github.com/XiaomiFirmwareUpdater/xmfirmwareupdater.github.io/tree/main/pages/hyperos/updates/garnet

**Peringatan kompatibilitas:** seluruh paket di atas adalah firmware untuk perangkat `garnet` (Redmi Note 13 Pro 5G / POCO X6 5G), bukan untuk `sweet`. Paket ini hanya dapat dipertimbangkan sebagai basis donor setelah maintainer port mengonfirmasi basis dan metode ekstraksi. Jangan pernah flash firmware Garnet ke Redmi Note 10 Pro.

Port Sweet yang sudah ditemukan masih tercatat memakai basis `OS3.0.1.0.WNRIDXM` Garnet ID dan kernel Strix 4.14.356. Tidak ditemukan repositori publik GitHub yang dapat diikat secara meyakinkan ke akun `@mhddonip` atau sumber lengkap port tersebut. Pencarian repositori dan kode tidak menghasilkan source tree HyperOS Sweet yang dapat dibangun.

Konsekuensi: versi Garnet lebih baru tidak otomatis berarti port Sweet lebih baru atau aman diperbarui. Jangan mengganti donor, vendor, kernel, firmware, atau recovery berdasarkan nomor versi semata.


## Pembaruan recovery dan artefak kernel (audit lanjutan)

### OrangeFox resmi untuk sweet

Halaman perangkat resmi OrangeFox untuk `sweet` kini mencantumkan:
- OrangeFox R12.0_2
- Status Stable
- Dirilis 22 Mei 2026
- Maintainer: Mostafameesr
- Instruksi halaman: flash paket ZIP rilis tersebut, bukan hanya image recovery di dalam ZIP.

URL halaman:
https://orangefox.download/device/sweet

Ini lebih baru dan berstatus stabil dibanding rekomendasi tidak resmi R11.1_7 yang tercantum di pengumuman port HyperOS ID. Namun, status stabil OrangeFox untuk perangkat `sweet` **tidak otomatis membuktikan** kompatibilitas dengan port OS3.0.1.0.WNRIDXM. Sebelum memasang recovery atau ROM, maintainer port perlu mengonfirmasi recovery yang tepat untuk rilis tersebut. Jangan gunakan langkah wipe/format dari panduan lama sebagai instruksi final.

### Artefak kernel Strix

Tautan artefak kernel yang ditautkan langsung dari pengumuman Strix mengarah ke:
`STRIX-Interstellar-MIUI-OOS-07032026-1530.zip`
SourceForge menampilkan nama berkas dan maintainer Interstellar Project. Halaman unduh tidak menyediakan checksum SHA-256 yang dapat diverifikasi pada audit ini. Ini adalah binary kernel, bukan source tree lengkap; tidak cukup untuk membangun ROM penuh atau membuktikan bahwa binary tersebut identik dengan kernel yang tertanam pada ZIP port ID.

URL:
https://sourceforge.net/projects/interstellar-project/files/Kernel/MIUI-OOS/STRIX-Interstellar-MIUI-OOS-07032026-1530.zip/download

### Kesimpulan operasional

1. R12.0_2 Stable adalah kandidat recovery perangkat yang paling kuat secara status resmi, tetapi tetap menunggu konfirmasi maintainer port untuk kombinasi ROM tertentu.
2. Kernel Strix ZIP yang ditemukan hanya artefak binary; jangan mengganti kernel bawaan port atau memasukkannya sebagai source dependency.
3. Panduan instalasi port yang tertaut masih bertanggal 24 Mei 2025 dan menyebut OrangeFox R11.1_7. Panduan tersebut tidak cukup untuk memvalidasi prosedur instalasi rilis Android 16 tahun 2026.
4. Belum ada source tree lengkap, checksum arsip port, atau izin/sumber donor terverifikasi yang cukup untuk menjalankan build ROM yang dapat dipertanggungjawabkan.


## Koreksi atribusi vendor dan jalur sumber port Indonesia (audit 1 Januari 2027)

### Kredit vendor yang benar

Halaman Credits yang ditautkan langsung dari pengumuman port Indonesia OS3.0.1.0.WNRIDXM menyebut:
- `@Yar_Zloy`: vendor
- `@TheRealModder`: skrip instalasi ZIP
- `@dulquersalmaan22`: Leica Camera 6.1
- `@AmbadeuZ`: banner

Dengan demikian, atribusi sebelumnya yang menghubungkan vendor port Indonesia dengan `@llxcd_EGy` tidak didukung oleh halaman kredit rilis Indonesia. `@llxcd_EGy` disebut sebagai vendor untuk beberapa port lain (CraftyOS/XiaomiEU/China) pada kanal yang sama; itu tidak membuktikan bahwa vendor tersebut dipakai oleh port Indonesia ini.

Sumber kredit rilis:
https://telegra.ph/Credits-03-05-6

### Jalur kontak dan source discovery

- Pengumuman ROM Indonesia mengarahkan dukungan ke grup Interstellar Project Discussion: https://t.me/InterstellarProjectDiscussion
- Pemilik/maintainer SourceForge yang tercantum adalah `muhammaddoni007`; pengumuman menyebut pembuat port `@mhddonip`.
- Pencarian repositori dan kode GitHub untuk `Yar_Zloy`, `mhddonip`, dan `llxcd_EGy` tidak menemukan source tree publik yang dapat dibuktikan sebagai vendor port Indonesia.
- Repositori vendor publik seperti `TheMuppets/proprietary_vendor_xiaomi_sweet` berada pada jalur LineageOS/AOSP. Itu bukan bukti vendor Garnet/HyperOS yang digunakan dalam port Indonesia, sehingga tidak dimasukkan ke manifest build HyperOS.
- Device tree dan vendor AOSP `sweet` yang tersedia tetap hanya referensi perangkat; bukan source tree HyperOS port.

### Keputusan build

Status tetap HOLD. Tidak boleh mengisi URL vendor atau donor dengan tebakan, menyalin vendor dari port lain tanpa izin/kompatibilitas, atau menganggap binary ZIP sebagai source. Jalur paling langsung untuk menghilangkan hambatan adalah memperoleh dari pembuat port atau pemberi kredit vendor: source/manifest yang tepat, commit/tag, lisensi/izin redistribusi, dan checksum artefak yang cocok dengan rilis Indonesia OS3.0.1.0.WNRIDXM. Sampai itu tersedia, tidak ada dasar teknis untuk menghasilkan build baru yang setara dan aman.


## Verifikasi langsung halaman kredit dan kanal dukungan (1 Januari 2027)

Halaman Credits yang dibuka dari tautan nomor 102 pada posting rilis Telegram OS3.0.1.0.WNRIDXM mengonfirmasi:
- `@Yar_Zloy` — vendor.
- `@TheRealModder` — skrip instalasi ZIP.
- `@dulquersalmaan22` — Leica Camera 6.1.
- `@AmbadeuZ` — banner.

Ini mengonfirmasi atribusi vendor yang dipakai dalam bagian audit sebelumnya. Kanal dukungan yang ditautkan oleh posting rilis adalah `@InterstellarProjectDiscussion` (610 anggota saat halaman dibuka). Pengumuman rilis sendiri menyatakan pembuat port `@mhddonip`, base Garnet Indonesia, Android 16, dan kernel bawaan Strix 4.14.356.

Sumber:
- Pengumuman rilis dan tautan terkait: https://t.me/s/RedmiNote10ProChannel/2562
- Halaman Credits: https://telegra.ph/Credits-03-05-6
- Kanal dukungan: https://t.me/InterstellarProjectDiscussion

Pencarian sumber publik belum menghasilkan repositori vendor atau manifest yang dapat dipastikan milik `@Yar_Zloy` untuk rilis ini. Kanal dukungan merupakan jalur kontak yang ditemukan, bukan bukti bahwa source sudah diperoleh. Status build tetap HOLD sampai sumber, commit, lisensi/izin, dan checksum artefak yang tepat tersedia.


## Upaya pengambilan source langsung (1 Januari 2027)

### Yang dapat diambil secara publik

1. Rilis port Indonesia tersedia sebagai binary ZIP di SourceForge:
   `Garnet_ID_Global-OS3.0.1.0.WNRIDXM-16.0-Sweet-Sweet.zip` (4.5 GB).
   Halaman unduh menyebut pemeriksaan malware SourceForge, tetapi tidak memaparkan checksum SHA-256 atau source tree. Pemeriksaan malware bukan verifikasi integritas kriptografis atau bukti boot berhasil.
2. Tautan Google Drive mirror dari posting Telegram dapat dibuka sebagai URL, tetapi tidak dapat diperiksa isinya melalui browser riset ini.
3. Halaman instruksi instalasi yang ditautkan rilis berumur 24 Mei 2025. Isinya meminta OrangeFox 11.1_7 dan operasi wipe/format; tanggalnya mendahului port Android 16 2026 sehingga tidak diperlakukan sebagai panduan instalasi tervalidasi untuk rilis ini.
4. Halaman Credits mengonfirmasi `@Yar_Zloy` sebagai penyedia vendor dan `@TheRealModder` sebagai pembuat skrip instalasi ZIP.
5. Kanal dukungan publik yang ditautkan adalah `@InterstellarProjectDiscussion`.

### Pemeriksaan akun GitHub TheReal-Modder

Akun GitHub `TheReal-Modder` mempunyai repositori halaman profil/situs. README dan halaman HTML yang diperiksa hanya berisi deskripsi mod game PUBG/Unreal Engine dan tautan Telegram generik; tidak ada source Android, vendor Sweet, atau skrip installer ROM yang dapat diidentifikasi. Repositori tersebut bukan sumber yang cocok untuk proyek ini.

### Batas pengambilan saat ini

- Belum ada tautan repositori vendor dari `@Yar_Zloy` yang ditemukan pada pencarian publik GitHub.
- Belum ada source installer dari `@TheRealModder` yang ditemukan.
- Belum ada checksum resmi/terverifikasi untuk ZIP port.
- Binary ROM 4.5 GB belum diunduh atau diekstrak dalam lingkungan build ini; karena itu tidak ada klaim pemeriksaan isi, signature, payload, atau checksum.
- Tidak ada akses untuk mengirim pesan atas nama pengguna ke Telegram atau meminta file privat dari kontributor.

**Kesimpulan:** sumber publik yang tersedia telah ditelusuri sampai tautan rilis, credits, panduan, kanal dukungan, dan repositori GitHub yang terkait nama pembuat skrip. Belum ada bahan source yang sah dan cocok untuk membangun ulang ROM. Status tetap HOLD; jangan mengisi source manifest dengan URL tebakan atau mengeksekusi skrip ZIP yang belum diperiksa.

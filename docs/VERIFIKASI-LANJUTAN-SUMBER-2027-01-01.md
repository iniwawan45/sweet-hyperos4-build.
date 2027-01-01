# Verifikasi Lanjutan Sumber Sweet — 2027-01-01

## Ringkasan keputusan

Status proyek tetap **HOLD — belum boleh kompilasi HyperOS 4 atau membuat paket flash**. Pemeriksaan ini menemukan bukti ROM Android 17 lain untuk perangkat sweet, tetapi tidak menemukan paket HyperOS 4 yang dapat diverifikasi dan dipakai secara legal/teknis sebagai basis build.

## Pemeriksaan CI terbaru

Workflow **Sweet source preflight**, Run #23:
- Run ID: 53068379031
- Commit: 9df304748bcfd06e8a9f6295b39578a86e8af5e2
- Checkout: berhasil
- Validasi sintaks/JSON: berhasil
- Verifikasi tiga referensi Git upstream: berhasil
- Validasi manifest: gagal/HOLD karena sumber vendor, HyperOS 4 base, dan donor belum lengkap.
- Tidak ada proses kompilasi ROM dan tidak ada artefak ZIP.

Rincian: https://github.com/iniwawan45/sweet-hyperos4-build./actions/runs/53068379031

## Temuan sumber baru

### 1. Android 17 untuk sweet memang tersedia di ekosistem ROM lain

Halaman indeks unduhan custom ROM sweetin/sweet mencantumkan PixelOS 17.0 Android 17, build 25 Desember 2026, ukuran sekitar 3 GB, serta checksum SHA-256 yang dipublikasikan halaman tersebut. Ini bukti adanya jalur Android 17 untuk perangkat, **bukan** bukti kompatibilitas HyperOS 4 dan bukan izin untuk mengambil atau mendistribusikan ulang paket.

Sumber: https://xmfirmwareupdater.com/custom/sweetin/

Kanal komunitas perangkat juga mencantumkan beberapa ROM Android 17 seperti DerpFest dan ShinkaiProject. Ini tetap ROM AOSP/komunitas, bukan HyperOS 4.

Sumber: https://t.me/s/RedmiNote10ProChannel

### 2. Klaim video HyperOS 4 belum bisa dipakai sebagai sumber build

Video yang mengklaim port HyperOS 4 Android 17 untuk sweet menyebutkan bahwa itu port China tidak resmi dan Play Integrity/Play Certification tidak disertakan secara default. Bagian tautan unduhan justru masih berupa placeholder `[ADD ROM DOWNLOAD LINK HERE]`; karena itu tidak ada arsip yang dapat diunduh, diperiksa, atau dikunci checksum-nya.

Sumber: https://www.youtube.com/watch?v=2P9N_mAvjLI

### 3. Kandidat Xtended lama ditolak untuk Android 17

Repositori device tree Xtended-Devices/device_xiaomi_sweet terakhir didorong pada Juli 2023 dan default branch-nya `xt`. Repositori vendor_xiaomi_sweet terakhir didorong pada Februari 2022. Keduanya terlalu lama untuk dijadikan sumber vendor/device Android 17 tanpa porting dan audit besar; tidak dimasukkan ke `sources.lock.json`.

Sumber:
- https://github.com/Xtended-Devices/device_xiaomi_sweet
- https://github.com/Xtended-Devices/vendor_xiaomi_sweet

## Identitas perangkat dan firmware

LineageOS device metadata mengonfirmasi codename `sweet`, model M2101K6G/M2101K6R, dan entri firmware Indonesia V14.0.2.0.TKFIDXM. Ini cocok dengan identitas target yang dilaporkan, tetapi tidak menggantikan pemeriksaan firmware aktual di perangkat sebelum instalasi.

Sumber: https://github.com/LineageOS/lineage_wiki/blob/main/_data/devices/sweet_variant1.yml

## Keputusan teknis

1. Pertahankan tiga sumber AOSP Android 17 yang sudah dipin ke commit immutable sebagai baseline pengembangan saja.
2. Jangan isi `sources.vendor`, `hyperos4_base`, atau `donor` dengan URL/commit/checksum tebakan.
3. Jangan jalankan skrip port tidak tepercaya yang memalsukan fingerprint atau memaksa status build consistency.
4. Jangan menjanjikan Play Integrity BASIC/DEVICE/STRONG sebelum pengujian nyata pada perangkat dan status sertifikasi Play Protect.
5. Belum boleh membuat artefak flash sampai vendor, firmware, basis ROM, dependency, lisensi/izin, dan proses build tervalidasi.

## Langkah berikutnya

Prioritas tetap mencari rilis port HyperOS 4 yang memiliki tautan unduhan nyata dari maintainer, versi/build yang jelas, checksum SHA-256 tepercaya, daftar perangkat/firmware yang didukung, instruksi instalasi, dan bukti pengujian. Bila tidak tersedia, jalur Android 17 AOSP seperti PixelOS/crDroid dapat dipertimbangkan sebagai proyek alternatif terpisah; jangan mengganti target HyperOS 4 tanpa persetujuan pemilik perangkat.

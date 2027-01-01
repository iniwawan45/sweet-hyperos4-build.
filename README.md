# Proyek HyperOS 4 untuk Redmi Note 10 Pro (sweet)

**Status: persiapan — belum ada ROM yang dibangun.**

## Target perangkat
- Perangkat: Xiaomi Redmi Note 10 Pro
- Codename: `sweet`
- Varian: Indonesia
- RAM/penyimpanan: 8 GB / 128 GB
- Basis saat ini: MIUI 14, Android 13
- Versi firmware yang dilaporkan: `V14.0.2.0.TKFIDXM`
- Bootloader: unlocked
- Bahasa dokumentasi: Indonesia

## Tujuan
Meneliti kelayakan ROM berbasis HyperOS 4 untuk `sweet`, dengan fokus stabilitas, performa, Bahasa Indonesia, Google Play services, dan pengujian kompatibilitas.

## Batasan penting
HyperOS 4 untuk perangkat ini belum dinyatakan tersedia atau kompatibel. Build tidak boleh dimulai dengan device tree, kernel, vendor blobs, firmware, atau base ROM yang belum diverifikasi. Nama folder atau workflow saja tidak menghasilkan ROM.

## Tahapan
1. Verifikasi sumber device tree, kernel, vendor blobs, firmware, dan base ROM.
2. Cocokkan versi Android, partisi, kernel, vendor interface, dan firmware.
3. Siapkan konfigurasi build dan workflow cloud setelah sumber lengkap.
4. Kompilasi, lalu periksa hasil build dan log.
5. Uji boot, jaringan, kamera, audio, sensor, enkripsi, dan stabilitas sebelum rilis.

Lihat `docs/RENCANA-PROYEK.md`, `docs/INVENTARIS-SUMBER.md`, dan `docs/PANDUAN-PENGUJIAN.md`.

Daftar masukan wajib dari maintainer dan syarat untuk membuka status HOLD: [`docs/INPUT-WAJIB-DARI-MAINTAINER.md`](docs/INPUT-WAJIB-DARI-MAINTAINER.md).

Manifest sumber yang harus diisi dan dipin ke commit/checksum: [`sources.lock.json`](sources.lock.json). Pemeriksa otomatis: [`tools/check_source_manifest.py`](tools/check_source_manifest.py). Workflow preflight hanya memeriksa kelengkapan awal; bukan kompilasi ROM.

## Persiapan build HyperOS 4

Daftar masukan, sumber kandidat, pemeriksaan teknis, dan gerbang keselamatan: [`docs/PERSIAPAN-BUILD-HYPEROS4.md`](docs/PERSIAPAN-BUILD-HYPEROS4.md).

## Baseline sumber Android 17 untuk perangkat

Device tree sweet, common tree SM6150, dan kernel resmi crDroid Android 17 beserta commit yang diperiksa: [`docs/ANDROID17-SOURCE-BASELINE.md`](docs/ANDROID17-SOURCE-BASELINE.md). Ini baseline AOSP/crDroid untuk referensi perangkat, bukan base HyperOS 4.

## Audit sumber porting Android 17

Temuan repositori kandidat device tree, kernel, vendor, dan penghalang porting terbaru: [`docs/STATUS-PORTING-HYPEROS4-ANDROID17.md`](docs/STATUS-PORTING-HYPEROS4-ANDROID17.md).

## Audit lanjutan keamanan sumber

Hasil pemeriksaan skrip port, pengunduh donor, dan installer: [`docs/AUDIT-LANJUTAN-KEAMANAN-SUMBER.md`](docs/AUDIT-LANJUTAN-KEAMANAN-SUMBER.md). Status terbaru sumber publik: [`docs/STATUS-SUMBER-TERBARU.md`](docs/STATUS-SUMBER-TERBARU.md). Alternatif Android 17 yang memiliki paket dan checksum resmi (bukan HyperOS): [`docs/ALTERNATIF-ANDROID17-CRDROID.md`](docs/ALTERNATIF-ANDROID17-CRDROID.md). Status tetap HOLD; jangan build atau flash sebelum sumber dan risiko diperbaiki. Audit kode kandidat tambahan: [`docs/AUDIT-KEAMANAN-SKRIP-PORT-KANDIDAT.md`](docs/AUDIT-KEAMANAN-SKRIP-PORT-KANDIDAT.md).

## Baseline Android 17 untuk sweet

Hasil pemeriksaan menemukan rilis crDroid 17.0 untuk Redmi Note 10 Pro (`sweet`) dan referensi device tree/common/kernel Android 17. Ini baseline AOSP pihak ketiga, **bukan HyperOS 4**. Rincian commit, batas kompatibilitas, dan dependensi proprietary: [docs/BASELINE-ANDROID17-CRDROID-SWEET.md](docs/BASELINE-ANDROID17-CRDROID-SWEET.md).

Audit vendor kandidat, klaim port HyperOS 4 yang belum memiliki tautan unduhan terverifikasi, dan masalah Play Integrity: [docs/AUDIT-LANJUTAN-VENDOR-HYPEROS4-PLAY-INTEGRITY.md](docs/AUDIT-LANJUTAN-VENDOR-HYPEROS4-PLAY-INTEGRITY.md).

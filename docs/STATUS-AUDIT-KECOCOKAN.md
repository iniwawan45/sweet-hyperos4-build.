# Audit Kecocokan dan Risiko — 1 Januari 2027

## Hasil
**Status: HOLD — jangan mulai kompilasi ROM HyperOS 4 dan jangan flash.**

### Kecocokan yang dapat dipastikan
- Identitas keluarga perangkat `sweet` dan SoC Snapdragon 732G cocok dengan Redmi Note 10 Pro global.
- Firmware yang dilaporkan `V14.0.2.0.TKFIDXM` adalah paket Indonesia untuk `sweet`; LineageOS memisahkannya dari paket India `TKFINXM`.
- Ada kandidat device tree publik untuk Android 17 dan kandidat kernel/vendor yang diajukan maintainer.

### Yang belum terbukti
- Port HyperOS 4 @maxmax59 benar-benar tersedia sebagai paket unduhan yang sah.
- Port tersebut mendukung tepat varian Indonesia dan firmware TKFIDXM.
- Candidate device tree/kernel/vendor yang ditemukan merupakan set yang digunakan/kompatibel dengan port tersebut.
- Boot, RIL/modem, kamera, fingerprint, encryption, OTA, thermal, SELinux, dan recovery berfungsi.
- Play Store certified atau verdict Play Integrity tertentu dapat dicapai.

### Risiko yang perlu dicegah
- Salah firmware regional dapat menyebabkan bootloop atau hilangnya fungsi radio.
- Mencampur tree Android 17 AOSP dengan vendor HyperOS tanpa porting dan pengujian dapat menyebabkan boot failure atau crash.
- Paket tidak dikenal dapat mengandung modifikasi berbahaya atau merusak partisi.
- Menggunakan keybox atau identitas attestation pihak lain berisiko keamanan dan bukan perbaikan yang dapat diterima.

### Keputusan
Tidak membuat workflow kompilasi yang mengunduh source acak dan tidak mengarang source files. Workflow preflight hanya memeriksa kelengkapan direktori; lulus pemeriksaan direktori pun tidak membuktikan kompatibilitas. Build baru boleh disusun setelah maintainer memberikan sumber/manifest yang dapat diverifikasi dan seluruh komponen cocok.
# Audit Kandidat Port HyperOS Sweet — Android 15/16

Tanggal audit: 2027-01-01

## Hasil pencarian terbaru

Kanal komunitas Redmi Note 10 Pro memuat beberapa port yang relevan:

### A. HyperOS OS3.0.1.0.WNRIDXM — Android 16, basis Garnet Indonesia
- Label posting: HyperOS / ID / Port / Android 16.
- Diperbarui: 5 Maret 2026.
- Basis yang disebut: Garnet ID.
- Kernel yang disebut: Strix 4.14.356.
- Maintainer/poster: @mhddonip.
- Catatan posting menyebut penggunaan modul pihak ketiga untuk sertifikat Google Play dan recovery OrangeFox unofficial.

Ini kandidat paling dekat untuk dipelajari karena region Indonesia dan Android 16, tetapi **ini HyperOS OS3, bukan HyperOS 4**. Tidak boleh dilabeli ulang sebagai HyperOS 4. Persyaratan firmware, isi arsip, checksum, vendor, kernel, dan instruksi harus diperiksa sebelum dijadikan donor atau bahan port.

### B. CraftyOS / XiaomiEU Android 16
- Port komunitas untuk sweet/sweetin.
- Catatan kredit menyebut vendor dari kontributor lain dan kernel dari maintainer komunitas.
- Ini bukan bukti HyperOS 4; nama CraftyOS/XiaomiEU tidak boleh dianggap sebagai HyperOS 4.

### C. XiaomiEU 3.0.2.0.VLCCNXM — Android 15
- Port komunitas yang diposting untuk sweet/sweetin.
- Basis HyperOS/XiaomiEU Android 15.
- Ini juga bukan HyperOS 4.

### D. HyperOS 3.0.307.0 China — Android 16
- Port komunitas untuk sweet/sweetin.
- Ini HyperOS 3, bukan HyperOS 4.

Sumber kanal komunitas:
- https://t.me/s/RedmiNote10ProChannel?q=%23HyperOS
- https://t.me/s/RedmiNote10ProChannel/2516?q=%23Port

## Klaim HyperOS 4

Video yang mengklaim HyperOS 4.0.0.9 CN port untuk sweet menyebut developer @maxmax59 dan build date 4 September 2026. Namun bagian URL unduhan masih placeholder `[ADD ROM DOWNLOAD LINK HERE]` dan kanal distribusi juga placeholder. Video menyatakan port tidak resmi serta Play Integrity/Play Certification tidak disertakan secara default.

Kesimpulan: klaim ini belum menjadi sumber ROM yang bisa diverifikasi atau diunduh. Tidak boleh digunakan untuk build.

Sumber: https://www.youtube.com/watch?v=2P9N_mAvjLI

## Keputusan teknis

1. Android 15 dan Android 16 sekarang diterima sebagai basis yang mungkin, sesuai perubahan kriteria pemilik perangkat.
2. Tetap wajib membuktikan bahwa ROM final benar-benar HyperOS 4. Versi Android dasar tidak mengubah identitas versi HyperOS.
3. Port HyperOS 3 OS3.0.1.0.WNRIDXM Indonesia dapat menjadi referensi penelitian vendor/kernel/dependency, tetapi tidak boleh langsung dicampur atau dijadikan basis HyperOS 4 tanpa audit.
4. Jangan memakai modul spoofing sertifikasi sebagai bukti Play Integrity. Pengujian sertifikasi harus dilaporkan apa adanya.
5. Belum ada URL arsip HyperOS 4, checksum, manifest isi, dan izin donor yang dapat diverifikasi. Field sumber HyperOS 4/vendor tetap terkunci kosong.
6. Belum ada build atau ZIP instalasi.

## Status

**HOLD — pencarian port HyperOS 4 berlanjut.** Temuan terbaru mempersempit kandidat Android 15/16 untuk penelitian, tetapi belum menyelesaikan kebutuhan utama: sumber HyperOS 4 nyata untuk sweet.

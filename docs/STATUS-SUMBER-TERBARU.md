# Status sumber publik dan keputusan proyek — 1 Januari 2027

## Keputusan
**HOLD — jangan mulai build HyperOS 4 dan jangan flash apa pun.** Pemeriksaan publik terbaru belum menemukan base HyperOS 4 Android 17 untuk Redmi Note 10 Pro `sweet` yang memiliki tautan unduhan nyata, checksum SHA-256 tepercaya, dan instruksi maintainer yang dapat diverifikasi.

## Target yang dikunci
- Perangkat: Redmi Note 10 Pro global/Indonesia
- Codename: `sweet` (bukan `sweetin`)
- Firmware yang dilaporkan: `V14.0.2.0.TKFIDXM`
- Target proyek: HyperOS 4 / Android 17
- Jangan mencampur firmware, vendor, atau paket untuk varian India `sweetin`.

## Temuan publik terbaru
1. Video yang mengiklankan port HyperOS 4 Android 17 versi 4.0.0.9 untuk Sweet menyebut maintainer @maxmax59, tetapi deskripsinya masih menampilkan placeholder `[ADD ROM DOWNLOAD LINK HERE]`. Tidak ada URL ROM atau kanal dukungan yang bisa diverifikasi dari deskripsi itu. Rujukan: https://www.youtube.com/watch?v=2P9N_mAvjLI
2. Kanal komunitas Redmi Note 10 Pro yang diperiksa menampilkan port HyperOS 3 Android 16 dan AOSP Android 17. Temuan tersebut bukan base HyperOS 4 dan tidak boleh diperlakukan sebagai pengganti target proyek. Rujukan: https://t.me/s/RedmiNote10ProChannel
3. Indeks firmware Redmi Note 10 Pro menyatakan dukungan resmi perangkat telah berakhir; build resmi yang tercantum tetap pada MIUI 14 / Android 13. Karena itu HyperOS 4 yang dibahas di sini adalah proyek port tidak resmi, bukan pembaruan resmi Xiaomi. Rujukan: https://xiaomifirmware.com/firmware/sweet/
4. Paket donor Xiaomi 17 `OS4.0.4.0.XPCCNXM` adalah untuk codename `pudding` / wilayah China, bukan firmware yang dapat dipasang langsung pada `sweet`. Donor hanya boleh dipertimbangkan oleh maintainer port setelah provenance, lisensi, kompatibilitas partisi/ABI, dan checksum diverifikasi. Rujukan: https://xmfirmwareupdater.com/hyperos/pudding/stable/OS4.0.4.0.XPCCNXM/

## Tindakan keselamatan yang sudah ditetapkan
- Jangan menambahkan tautan unduhan tebakan atau mirror yang tidak jelas asalnya.
- Jangan menerima ukuran file atau MD5 sebagai pengganti SHA-256 tepercaya untuk input build.
- Jangan menggunakan skrip kandidat yang menonaktifkan autentikasi ADB, mengaktifkan debug ADB secara default, memaksa pemeriksaan konsistensi build selalu lolos, menghapus metadata fs-verity, atau mematikan AVB/verity tanpa justifikasi dan audit.
- Jangan menjalankan flashing otomatis pada perangkat pengguna.
- Jangan menjanjikan Play Integrity / Play Protect certification. Statusnya harus diuji pada perangkat dan tidak boleh dicapai dengan keybox curian atau bypass pemeriksaan.
- Workflow yang ada tetap preflight saja; status sukses workflow bukan bukti ROM telah dikompilasi.

## Gerbang untuk melanjutkan
Build baru boleh dirancang setelah tersedia semua hal berikut:
1. Base Sweet asli dari maintainer dengan URL langsung yang dapat diakses dan SHA-256 yang diterbitkan/diotorisasi maintainer.
2. Donor yang sah dan teridentifikasi, dengan SHA-256 tepercaya dan alasan teknis pemetaan partisinya.
3. Device tree, kernel, vendor blobs, common tree, firmware dan patch pada commit SHA penuh yang tetap.
4. Matriks kompatibilitas `sweet` Indonesia: model, firmware, dynamic partitions, VINTF/vendor API, kernel, SELinux, AVB, enkripsi dan recovery.
5. Lisensi/izin penggunaan semua sumber dan binary.
6. Proses build yang dapat direproduksi, pemeriksaan artefak, checksum ZIP akhir, log lengkap, dan rencana pemulihan yang diuji.

## Status hasil
- ROM ZIP: **belum ada**
- Release GitHub: **belum ada**
- Build artifact: **belum ada**
- Perangkat diuji: **belum**
- Status aman untuk flash: **tidak**

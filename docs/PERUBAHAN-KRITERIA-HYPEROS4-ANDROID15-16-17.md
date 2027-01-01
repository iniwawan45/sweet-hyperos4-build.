# Perubahan Kriteria Target HyperOS 4 untuk Sweet

Tanggal: 2027-01-01

## Keputusan pemilik perangkat

Prioritas utama adalah mendapatkan **HyperOS 4 yang benar-benar berjalan pada Redmi Note 10 Pro codename `sweet`**. Versi Android dasar tidak lagi dibatasi ke Android 17. Android 15, Android 16, atau Android 17 dapat diterima selama bukti paket/port menunjukkan bahwa sistem yang dihasilkan memang HyperOS 4.

## Kriteria penerimaan sumber

Sumber kandidat boleh berbasis Android 15/16/17, tetapi harus memenuhi semua hal berikut sebelum dimasukkan ke manifest build:
1. Identitas ROM menyebut HyperOS 4 secara eksplisit (bukan sekadar HyperOS 3, Xiaomi.eu, atau ROM AOSP).
2. Target perangkat menyertakan `sweet` / Redmi Note 10 Pro yang sesuai; jangan menganggap `sweetin` otomatis identik tanpa memeriksa varian.
3. Ada arsip unduhan nyata dari maintainer atau kanal resmi proyek, bukan placeholder atau tautan mati.
4. Versi/build, changelog, instruksi instalasi, dan checksum SHA-256 diverifikasi.
5. Basis Android, firmware prasyarat, vendor, kernel, recovery, dan dependency diperiksa kecocokannya dengan model M2101K6G / firmware Indonesia V14.0.2.0.TKFIDXM.
6. Hak penggunaan/redistribusi proprietary blobs dan donor diperiksa; jangan mengunggah ulang blob tanpa izin.
7. Paket diuji sebelum dinyatakan siap. Play Integrity/Play Protect tidak boleh dijanjikan tanpa hasil uji nyata.

## Kandidat yang ditemukan — belum memenuhi kriteria HyperOS 4

Kanal komunitas Redmi Note 10 Pro mencatat:
- Xiaomi.eu 3.0.2.0.VLCCNXM port berbasis Android 15.
- CraftyOS/XiaomiEU port berbasis Android 16.
- HyperOS 3.0.307.0 China port berbasis Android 16.

Kandidat-kandidat tersebut membuktikan adanya basis port HyperOS/Xiaomi.eu untuk sweet, tetapi **bukan bukti HyperOS 4**. Jangan mengubah label atau versi ROM tersebut menjadi HyperOS 4.

Sumber:
- https://t.me/s/RedmiNote10ProChannel?after=2616&q=%23Port
- https://t.me/s/RedmiNote10ProChannel/2725?q=%23SWEETIN

Sebuah video mengklaim HyperOS 4.0.0.9 CN port Android 17 untuk sweet, tetapi deskripsinya tidak menyediakan URL unduhan nyata (placeholder). Karena itu belum dapat dipakai sebagai sumber:
- https://www.youtube.com/watch?v=2P9N_mAvjLI

## Status manifest dan build

`sources.lock.json` tetap mempertahankan Android 17 sebagai baseline AOSP yang sudah dipin dan diverifikasi; itu bukan batasan versi Android untuk port HyperOS 4. Jangan mengubah sumber baseline menjadi Android 15/16 kecuali sumber spesifiknya telah diaudit dan dipin. Field HyperOS 4 base, donor, dan vendor tetap kosong sampai sumber nyata, versi, checksum, dan izin dapat diverifikasi.

**Status: HOLD. Belum ada ROM HyperOS 4 yang berhasil dibangun atau diuji untuk perangkat ini.**

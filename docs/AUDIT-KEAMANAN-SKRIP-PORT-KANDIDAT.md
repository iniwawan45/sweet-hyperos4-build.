# Audit keamanan skrip port kandidat HyperOS 4

Tanggal audit: 1 Januari 2027  
Repositori yang diperiksa: `RXSH06/RN10PRO`, commit `3db6656ba1d3e498891b7e16285ebadf47d61ce1`  
Metode: membaca kode sumber mentah pada commit tersebut; skrip TIDAK dijalankan dan tidak ada arsip ROM yang diunduh.

## Keputusan

**BLOKIR penggunaan skrip untuk build/rilis/flash.** Ditemukan perubahan keamanan dan klaim kompatibilitas yang tidak dapat diterima tanpa perbaikan serta audit independen. Temuan ini bukan bukti bahwa port mustahil, tetapi berarti skrip kandidat belum layak dipercaya.

## Temuan terverifikasi dari kode

1. **ADB dibuat tidak aman.** Fungsi `step_sync_sweet_vendor_odm()` mengubah `ro.adb.secure=1` menjadi `ro.adb.secure=0`, menambahkan `ro.debuggable=1`, dan mengaktifkan properti ADB/debug tambahan. Ini menonaktifkan autentikasi ADB dan membuka akses debugging yang tidak boleh ada pada ROM rilis. Harus dihapus, bukan sekadar disembunyikan.
2. **Fingerprint perangkat dipalsukan.** Skrip menulis fingerprint vendor/ODM buatan `Redmi/sweet_global/sweet:17/...` dan menyebutnya harmonisasi. Fingerprint tidak membuktikan kompatibilitas atau sertifikasi. Jangan gunakan untuk menyamarkan ketidakcocokan.
3. **Pemeriksaan konsistensi framework dilewati.** Skrip memanggil patch yang menurut komentar mengubah `Build.isBuildConsistent()` menjadi selalu true. Ini menutupi kondisi tidak konsisten, bukan memperbaikinya.
4. **Metadata fs-verity dihapus massal.** Fungsi `purge_fsv_meta()` menghapus semua berkas `.fsv_meta`. Penghapusan mekanisme integritas tanpa desain pengganti dan audit tanda tangan tidak dapat diterima.
5. **Paket donor berbeda kelas perangkat keras.** Skrip mengambil partisi system dari donor Xiaomi 17 (`pudding`, Snapdragon 8 Elite) dan menggabungkannya dengan vendor/ODM/boot referensi `sweet` (Snapdragon 732G/SM7150). Klaim “hardware compatibility” dalam komentar bukan bukti bahwa framework, HAL, VINTF, SELinux, init, dan ABI cocok.
6. **Downloader tidak membuktikan integritas unduhan.** Kode mengandalkan ukuran tetap, tetapi tidak memvalidasi respons HTTP 206, header `Content-Range`, panjang tiap segmen, atau SHA-256 dari sumber tepercaya. Ukuran akhir yang cocok bukan verifikasi isi arsip.
7. **Pembuat ZIP recovery belum memberi verifikasi rilis memadai.** Kode memeriksa CRC ZIP dan MD5 kecocokan image dengan file sumber. Itu bukan pengganti SHA-256 manifest tepercaya, pemeriksaan installer/partisi, atau uji perangkat.

## Tindakan wajib sebelum evaluasi ulang

- Jangan menjalankan skrip kandidat atau workflow build dari kode tersebut.
- Hapus seluruh modifikasi yang menonaktifkan ADB secure/debug authentication.
- Jangan memalsukan fingerprint; pertahankan identitas build yang benar dan dokumentasikan status sertifikasi secara jujur.
- Hapus patch yang memaksa pemeriksaan konsistensi selalu true.
- Pertahankan verifikasi fs-verity/AVB; setiap perubahan harus memiliki rancangan tanda tangan dan threat model yang ditinjau.
- Validasi downloader dengan HTTP status, Content-Range, ukuran setiap segmen, checksum tepercaya, serta pemeriksaan arsip.
- Buktikan kompatibilitas donor/base menggunakan matriks ABI, VINTF, kernel, vendor interface, SELinux, partisi dan firmware; lakukan review oleh maintainer sweet.
- Verifikasi izin distribusi seluruh blob, firmware, aplikasi, dan materi donor.
- Build hanya setelah base sweet dan semua sumber tersedia, dipin ke commit/checksum, dan disetujui.
- Uji pada perangkat cadangan dengan log lengkap; jangan flash ke perangkat utama sebelum uji pemulihan.

## Status

- [x] Builder, downloader, dan recovery ZIP script dibaca pada commit tetap.
- [x] Temuan ADB tidak aman, fingerprint buatan, bypass konsistensi, penghapusan fs-verity, dan kelemahan validasi unduhan dicatat.
- [ ] Skrip diperbaiki dan diaudit ulang.
- [ ] Base HyperOS 4 sweet dan checksum tepercaya diverifikasi.
- [ ] Build reproducible berhasil.
- [ ] ZIP dan SHA-256 diverifikasi.
- [ ] Pengujian perangkat nyata lulus.

**Status proyek tetap HOLD. Tidak ada ROM ZIP yang dihasilkan atau diuji.**

# Rencana Proyek HyperOS 4 — sweet

## Status
Tahap awal/pemeriksaan kelayakan. Belum ada source lengkap dan belum ada artefak ROM.

## Konfigurasi perangkat yang diketahui
- Codename: `sweet`
- Varian: Indonesia
- RAM: 8 GB
- Penyimpanan: 128 GB
- Sistem saat ini: MIUI 14 / Android 13
- Build saat ini: `V14.0.2.0.TKFIDXM`
- Bootloader: unlocked

## Gerbang kelayakan wajib
Build hanya boleh dilanjutkan jika semua hal berikut terbukti:
- Device tree khusus `sweet` cocok dengan target Android dan ROM.
- Kernel source/configuration cocok dengan perangkat dan basis Android.
- Vendor blobs berasal dari firmware yang tepat dan lisensinya memungkinkan penggunaan.
- Firmware/base ROM cocok dengan varian perangkat dan skema partisinya.
- Dependensi proprietary dan instruksi build tersedia serta dapat direproduksi.
- Kapasitas runner cloud dan ruang penyimpanan mencukupi.

## Keputusan teknis yang belum boleh diasumsikan
Versi Android dasar HyperOS 4, ketersediaan port untuk `sweet`, kebutuhan firmware, partisi dinamis, metode instalasi, dan kompatibilitas recovery harus diverifikasi dari sumber proyek yang benar. Jangan menebak atau mengganti sumber `sweet` dengan perangkat lain.

## Kebijakan rilis
Tidak menerbitkan ZIP sebagai ROM siap pakai sebelum build berhasil, checksum dibuat, log diperiksa, dan pengujian perangkat nyata selesai. Sertifikasi Play Store/Play Integrity tidak dapat dijamin hanya melalui konfigurasi build.

## Cara melanjutkan
Lengkapi inventaris sumber terlebih dahulu. Setelah semua sumber tervalidasi, workflow build khusus dapat ditambahkan. Workflow pemeriksaan awal bukan workflow kompilasi ROM.
# Play Integrity dan Keamanan — sweet

## Target yang realistis
- Sertakan Google Play services/Play Store hanya melalui paket GApps resmi/berlisensi yang sesuai dengan basis ROM dan arsitektur, jika distribusi serta lisensinya mengizinkan.
- Uji Play Store certification dan Play Integrity setelah build nyata dipasang.
- Tidak ada jaminan Basic, Device, atau Strong Integrity. Hasil bergantung pada sistem, bootloader, sertifikasi, hardware-backed attestation, status perangkat, dan kebijakan Google.

## Yang tidak akan dilakukan
- Tidak menyertakan keybox/attestation key hasil bocor atau milik perangkat lain.
- Tidak memalsukan fingerprint, model, boot state, atau identitas perangkat untuk mengelabui pemeriksaan.
- Tidak memasang modul bypass atau menyatakan bahwa aplikasi perbankan/Wallet pasti bekerja.
- Tidak mematikan SELinux, verifikasi boot, atau fitur keamanan demi mengejar verdict.

## Pemeriksaan yang aman
1. Gunakan GApps resmi yang cocok dengan Android target dan ketentuan distribusinya.
2. Pertahankan verified boot/SELinux sesuai desain ROM.
3. Periksa Play Store > Settings > About > Play Protect certification.
4. Jalankan aplikasi pemeriksa Play Integrity yang tepercaya setelah instalasi dan catat verdict aktual.
5. Jika tidak certified atau verdict gagal, dokumentasikan apa adanya dan cari penyebab pada build/sertifikasi melalui jalur resmi.

## Risiko
ROM port tidak resmi dapat gagal boot, kehilangan data, merusak partisi, menyebabkan modem/kamera/sensor tidak berfungsi, atau menurunkan keamanan. Jangan flash sebelum ada paket terverifikasi, checksum, instruksi maintainer, backup lengkap, dan cara pemulihan yang sesuai.
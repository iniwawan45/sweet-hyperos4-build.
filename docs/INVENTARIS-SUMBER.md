# Inventaris Sumber — sweet

| Komponen | Status | Bukti yang diperlukan |
|---|---|---|
| Device tree `sweet` | Belum diverifikasi | Repo upstream, branch/commit, dukungan target Android |
| Kernel source | Belum diverifikasi | Repo, konfigurasi, versi kernel, kompatibilitas target |
| Vendor blobs | Belum tersedia/terverifikasi | Ekstraksi dari firmware `sweet` yang tepat dan daftar proprietary files |
| Firmware | Belum diverifikasi | Paket resmi untuk varian/region yang sesuai |
| Base HyperOS 4 | Belum diverifikasi | Paket/port yang secara eksplisit mendukung `sweet` |
| Build instructions | Belum tersedia | Manifest, dependencies, lunch target, perintah build |

## Firmware perangkat yang dilaporkan
`V14.0.2.0.TKFIDXM` (MIUI 14, Android 13, Indonesia). Ini adalah informasi sistem saat ini, bukan bukti bahwa firmware tersebut cocok untuk ROM target.

## Aturan verifikasi
- Jangan memakai sumber untuk `veux`, `sweetin`, atau codename lain sebagai pengganti `sweet` tanpa bukti kompatibilitas eksplisit.
- Catat URL, branch, commit SHA, lisensi, tanggal pemeriksaan, dan instruksi build untuk setiap sumber.
- Jangan memasukkan kredensial, token, atau file proprietary yang tidak boleh didistribusikan ke repositori publik.
- Status “belum diverifikasi” harus tetap demikian sampai ada bukti yang dapat diperiksa.
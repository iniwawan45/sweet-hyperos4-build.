# Baseline Android 17 untuk Redmi Note 10 Pro (sweet)

**Tanggal pemeriksaan:** 2027-01-01  
**Perangkat:** Redmi Note 10 Pro / Pro Max, codename `sweet`, Qualcomm SM7150 Snapdragon 732G  
**Firmware pengguna:** `V14.0.2.0.TKFIDXM` (Indonesia)

## Temuan penting

Ditemukan rilis resmi crDroid 17.0 untuk perangkat `sweet`, sehingga Android 17 untuk perangkat ini bukan sekadar dugaan. Metadata OTA pada repositori resmi crDroid mencatat:

- Perangkat: Redmi Note 10 Pro/Max (`sweet`)
- Paket: `crDroidAndroid-17.0-20261222-sweet-v13.2.zip`
- Android SDK: 37 (Android 17)
- SHA-256: `6cbbed6ed4be0c938bd4e6facd9a29302fab573ce6289fbb6364c68f29862249`
- Ukuran: 1,783,079,140 byte
- Metadata sumber: [crDroid OTA sweet.json](https://github.com/crdroidandroid/android_vendor_crDroidOTA/blob/f5910aa70e629b3f1ea94df8757f6a62af053e1e/sweet.json)
- Forum proyek: https://xdaforums.com/t/rom-17-redmi-note-10-pro-crdroid-v13-official.4803800/

Ini membuktikan adanya ROM Android 17 untuk `sweet`; **ini bukan HyperOS 4 dan bukan paket untuk langsung dijadikan donor HyperOS**.

## Sumber kode Android 17 yang teridentifikasi

Semua commit berikut adalah referensi immutable dari repositori crDroid. Keberadaan branch/commit telah diperiksa melalui GitHub API pada tanggal di atas.

| Komponen | Repositori | Branch | Commit |
|---|---|---|---|
| Device tree sweet | https://github.com/crdroidandroid/android_device_xiaomi_sweet | `17.0` | `dadfcf1ff3c3619b5a42cd51504dac0c5ae887f1` |
| Common device tree SM6150 | https://github.com/crdroidandroid/android_device_xiaomi_sm6150-common | `17.0` | `1e648e4646f830679459b3b4da783affedf014d8` |
| Kernel SM6150 | https://github.com/crdroidandroid/android_kernel_xiaomi_sm6150 | `17.0` | `c7d92ebbea592adaf501dbaefa060f7d37aff9f7` |

Device tree `sweet` pada branch 17.0 menyertakan common device tree sebagai dependency. Common tree branch 17.0 juga menyertakan kernel SM6150. File BoardConfig menetapkan platform SM6150, konfigurasi kernel vendor, dan ukuran partisi; semuanya tetap perlu dicocokkan dengan layout perangkat/fimware sebelum build atau flash.

### Vendor proprietary

Device tree Android 17 merujuk ke repositori proprietary vendor melalui remote `crdroid-gitlab`:

- `proprietary_vendor_xiaomi_sweet`
- `proprietary_vendor_xiaomi_sm6150-common`
- `proprietary_vendor_xiaomi_dolby`
- `proprietary_vendor_xiaomi_miuicamera`

Repositori proprietary tersebut tidak dapat diperlakukan sebagai sumber terverifikasi hanya dari referensi dependency. URL final, commit, lisensi/izin redistribusi, dan checksum hasil ekstraksi belum dikunci. Vendor lama `android_vendor_xiaomi_sweet` yang tampak di GitHub adalah repositori historis dengan branch `11.0`, jadi **jangan menganggapnya vendor Android 17**.

## Verifikasi lisensi dan vendor

- Kernel menyediakan file `COPYING` yang menyatakan GNU GPL versi 2.
- Device tree dan common tree tidak memiliki file `LICENSE` pada root branch yang diperiksa. README memuat atribusi LineageOS/Paranoid Android, tetapi atribusi tersebut bukan pengganti pemeriksaan header lisensi setiap file.
- Karena itu manifest mengunci commit kode terbuka dengan catatan lisensi yang konservatif, bukan mengklaim satu lisensi tunggal untuk seluruh tree.
- File `crdroid.dependencies` menyebut vendor proprietary sweet dan SM6150-common pada remote `crdroid-gitlab`. URL GitLab final, commit, isi, checksum, hak redistribusi, dan kesesuaian terhadap firmware `TKFIDXM` belum diverifikasi. Vendor tidak boleh diambil dari repo vendor historis 2021.

## Keputusan teknis

1. Catat crDroid 17.0 sebagai **baseline Android 17 yang benar-benar tersedia untuk sweet**.
2. Jangan masukkan paket crDroid sebagai donor HyperOS; framework, partisi, proprietary blobs, dan installer-nya berbeda.
3. Jangan isi `sources.lock.json` bagian `hyperos4_base` atau `donor` dengan sumber crDroid.
4. Lanjutkan audit branch Android 17 dan dependensi proprietary secara terpisah.
5. HyperOS 4 tetap berstatus **belum memiliki base/donor sweet yang tervalidasi**. Port HyperOS memerlukan sumber HyperOS yang cocok, pemetaan partisi, penyesuaian framework/HAL, serta pengujian boot, radio, kamera, enkripsi, OTA, dan recovery.
6. Tidak ada izin untuk flashing sampai build dapat direproduksi, checksum diverifikasi, dan pengujian perangkat nyata lulus.

## Catatan kompatibilitas

Nama `sweet2` adalah Redmi Note 12 Pro 4G, bukan Redmi Note 10 Pro. Jangan mengambil tree/kernel/vendor khusus `sweet2` untuk proyek ini hanya karena sebagian repositorinya menggunakan SoC keluarga SM6150.

## Referensi langsung

- OTA resmi crDroid untuk sweet: https://github.com/crdroidandroid/android_vendor_crDroidOTA/blob/f5910aa70e629b3f1ea94df8757f6a62af053e1e/sweet.json
- Device tree sweet branch 17.0: https://github.com/crdroidandroid/android_device_xiaomi_sweet/tree/17.0
- Common tree branch 17.0: https://github.com/crdroidandroid/android_device_xiaomi_sm6150-common/tree/17.0
- Kernel branch 17.0: https://github.com/crdroidandroid/android_kernel_xiaomi_sm6150/tree/17.0

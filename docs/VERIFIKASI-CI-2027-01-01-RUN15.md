# Verifikasi CI — Run #15

**Tanggal:** 2027-01-01  
**Run:** https://github.com/iniwawan45/sweet-hyperos4-build./actions/runs/53067793956  
**Commit proyek:** `6a10e9e0ad504f91cd2f8eadf57036ed10497f7a`

## Hasil

| Tahap | Hasil |
|---|---|
| Checkout repositori | Lulus |
| Sintaks validator Python | Lulus |
| JSON `sources.lock.json` | Lulus |
| Sintaks pemeriksa Git refs | Lulus |
| Verifikasi upstream Git refs | Lulus untuk 3 sumber |
| Validasi kelengkapan sumber | HOLD (exit code 2) |
| Build ROM | Tidak dijalankan |

## Commit upstream terverifikasi

- Device tree sweet, branch `17.0`: `dadfcf1ff3c3619b5a42cd51504dac0c5ae887f1`
- Common tree SM6150, branch `17.0`: `1e648e4646f830679459b3b4da783affedf014d8`
- Kernel SM6150, branch `17.0`: `c7d92ebbea592adaf501dbaefa060f7d37aff9f7`

Ketiganya berhasil dicocokkan dengan HEAD branch upstream saat CI berjalan. Vendor tidak diperiksa karena URL/ref/commit belum dikunci.

## Alasan HOLD

Masih belum ada nilai terverifikasi untuk:
- HyperOS 4 base archive: URL, versi, SHA-256, izin/lisensi, dan verifier.
- Donor archive: URL, versi, SHA-256, izin/lisensi, dan verifier.
- Vendor proprietary: URL, ref, commit, dan lisensi/izin.

## Interpretasi

Run #15 **bukan kegagalan kompilasi**. Kompilasi tidak dimulai. Kegagalan validasi adalah perilaku fail-closed yang disengaja agar CI tidak mengklaim siap build ketika bahan utama belum ada.

Tidak ada ROM ZIP yang dihasilkan dari run ini.

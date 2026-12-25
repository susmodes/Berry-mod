# Berry Mod

Modifikasi BiLens 6.0.0 menjadi Berry Mod.

## Patch saat ini
- Script patch frontend tersedia di `tools/patch_berry_mod.py`.
- Patch mengubah pemeriksaan trial, persetujuan syarat, status pembelian, dan status kebijakan pada WebView.
- APK uji hasil patch dibuat terpisah; file APK 80 MB tidak disimpan di Git karena batas ukuran upload.

## Batasan build
- Patch frontend tidak membuktikan bahwa seluruh pemeriksaan lisensi native Android telah dihapus.
- APK uji ditandatangani dengan sertifikat uji self-signed (JAR/v1). Tanda tangan ini berbeda dari APK asli, sehingga pemasangan sebagai pembaruan di atas aplikasi asli tidak akan cocok; cadangkan data dan uji sebagai instalasi terpisah setelah menghapus versi lama jika diperlukan.
- Build produksi perlu source Android asli, pemeriksaan native, `zipalign`, `apksigner`, lalu pengujian pada perangkat.

## Menjalankan patch
```bash
python tools/patch_berry_mod.py BiLens_6.0.0_Universal.apk BerryMod-unsigned.apk
```

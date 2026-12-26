# Alih Aksara Lota

Kode sumber situs **[aksara.terus.in/lota](https://aksara.terus.in/lota/)**: alat gratis untuk menulis aksara Lota (Lota Ende, aksara Ende), aksara bahasa Ende dari pesisir Kabupaten Ende, Pulau Flores, Nusa Tenggara Timur. *Lota* berarti daun lontar.

Lota **belum ada di Unicode**. Menurut Pandey (2016, [L2/16-076](https://www.unicode.org/L2/L2016/16076-ende.pdf)) aksara ini perluasan aksara Bugis. Karena itu situs ini menulis Lota dengan **kode Unicode Bugis (Lontara)**. Font **Kelimutu** buatan situs ini menampilkan kode itu dengan bentuk Lota. Teks yang disalin ke tempat lain tampil sebagai aksara Lontara.

- **Alih aksara**: ubah tulisan Latin ke Lota dan sebaliknya. Tanda vokal i, u, e, o; konsonan tanpa vokal diberi tanda pemati; huruf gugus sengau mba, nda, ngga; huruf khusus bahasa Ende bba (ɓ), dda (ɗ), fa, gha (ɣ), rra, hha (ɦ).
- **Gambar**: jadikan tulisan aksara gambar untuk media sosial.
- **Dokumen**: tulis dokumen beraksara Lota, sisipkan gambar, lalu cetak atau simpan PDF.
- **Kata-kata Ende**: semboyan, gunung, rumah adat, tarian, tenun, dan kata serapan bahasa Ende.

## Font Kelimutu

| Kode | Lota |
|---|---|
| U+1A00–U+1A02, U+1A04–U+1A06, U+1A08–U+1A0A, U+1A0C–U+1A0E, U+1A10–U+1A14, U+1A16 | huruf dasar (ka ga nga pa ba ma ta da na ca ja nya ya ra la wa sa ha); sa digambar sebagai garis miring Ende, ha sebagai lengkung seperti angka 6 |
| U+1A07, U+1A0B, U+1A03 (huruf gugus sengau Bugis) | **mba, nda, ngga** |
| U+1A15 | huruf a (pembawa vokal) |
| U+1A17, U+1A18, U+1A19, U+1A1A | tanda vokal i, u, e, o |
| U+1A1B (tanda pepet Bugis) | **tanda pemati** |
| U+1A1E, U+1A1F | pallawa, tanda akhir bagian |
| ba+FE00, da+FE00, pa+FE00, ga+FE00, ra+FE00, ha+FE00 | huruf khusus **bba, dda, fa, gha, rra, hha** |

Huruf khusus memakai pemilih variasi (*variation selector*, tabel cmap format 14), jadi di tempat lain tetap terbaca sebagai huruf dasarnya (misalnya bba sebagai ba). Bentuk hurufnya mengikuti tabel aksara Ende karya van Suchtelen (1921: 223) yang dimuat dalam L2/16-076, digambar ulang dengan goresan bulat seperti tulisan kuas. Fontnya dibangun oleh `_alat/buat-font.py` dengan FontForge (`fontforge -lang=py -script _alat/buat-font.py`).

## Cara kerja

Situs ini hanya berisi HTML, CSS, dan JavaScript biasa. Mesin alih aksara ada di `transliterasi.js` (`AksaraLota.alihAksara(teks)`, `AksaraLota.analisis(teks)`, `AksaraLota.balik(aksara)`). `index.html` dibangun oleh `_alat/buat-lota.py` dari halaman [Alih Aksara Jawa](https://github.com/mahessassin/jawa), dan `dokumen/index.html` oleh `_alat/buat-dokumen.py` dari halaman Dokumen [Alih Aksara Kawi](https://github.com/mahessassin/kawi). Ubah skrip itu, jangan berkas HTML-nya langsung. Semua pengolahan teks terjadi di browser pengguna.

## Lisensi

- **Kode program**: MIT
- **Materi dan tulisan**: CC BY-NC-SA 4.0
- **Font Kelimutu**: SIL Open Font License 1.1

Rinciannya ada di [LICENSE](LICENSE).

Dibuat oleh **Mahesa Muhammad Elba**.

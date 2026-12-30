# Templat edit video TikTok dengan Claude

Rakam guna phone, letak dalam Google Drive, dan minta Claude mengedit. Anda tak perlu menaip kod atau membuka fail di sini.

## Mula

1. Tekan **Use this template → Create a new repository**, dan pilih **Private**.
2. Sediakan environment (sekali sahaja, lihat bawah).
3. Mulakan sesi baru dalam app Claude → **Code**, pilih repo anda, dan hantar:

```
/edit-video

Folder: [pautan folder Google Drive]
Produk: [nama produk, ejaan yang betul]
Pembeli saya: [siapa]
Ajakan di hujung: Tekan beg kuning sekarang
```

Claude akan menunjukkan preview dahulu. Video akhir hanya dihasilkan selepas anda berkata **"render"**.

## Sediakan environment

Hantar ini kepada Claude dalam sesi pertama, semak kad yang keluar, dan luluskan:

```
Ikut bahagian "Persediaan" dalam skill edit-video.
Sediakan environment peribadi untuk repo ini.
Jangan edit apa-apa video lagi.
```

Kemudian mulakan **sesi baru** dengan environment itu, dan hantar: `Jalankan toolkit/semak.sh dan beritahu apa yang belum sedia.`

## Folder Google Drive

- Satu folder untuk satu video. Letak klip di dalamnya, bukan dalam subfolder.
- Akses: **Anyone with the link**, peranan **Viewer**.
- Sesiapa yang ada pautan boleh melihatnya. Jangan campur gambar peribadi, dan tukar semula kepada **Restricted** selepas siap.

## Ayat yang berguna

| Anda mahu | Hantar |
|---|---|
| Buang satu ayat | "Buang ayat pada saat 0:12." |
| Tukar hook | "Tukar hook kepada: [ayat]" |
| Betulkan ejaan | "Ejaan yang betul ialah [perkataan]." |
| Lebih cerah | "Cerahkan sikit, terutama klip pertama." |
| Setuju | "Render." |

Muzik: tambah sendiri dalam TikTok daripada **Commercial Music Library**.

## Isi templat

| Folder | Isi |
|---|---|
| `.claude/skills/edit-video/` | Cara kerja yang Claude ikut |
| `toolkit/` | Skrip, fon dan bunyi kesan |

Fon Poppins dan Inter: lesen SIL Open Font License (fail `OFL-*.txt`). Bunyi kesan dihasilkan oleh `toolkit/buat_sfx.py`.

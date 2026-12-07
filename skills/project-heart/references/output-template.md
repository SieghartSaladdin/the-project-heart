# Output template

Write the file in the user's language. The skeleton below is in Indonesian; translate the labels for other languages. Keep the four parts in this order, with the simulation last. The only bold text is the net gain row printed by the script. No em dashes.

```markdown
# <Nama bisnis>: studi kasus <solusi yang dipilih>

<Satu kalimat: bisnis nyata atau fiktif. Angka (A) adalah asumsi, (S) bersumber.>

## 1. Cerita founder

<Dua sampai empat kalimat dari sudut pandang pemilik: apa yang dijual, ke siapa, kenapa memulai, apa yang paling dikhawatirkan.>

| Data | Nilai |
|---|---|
| Produk/jasa | |
| Aset atau stok | |
| Tim | |
| Omzet per bulan | <jumlah × harga per segmen> |

## 2. Workflow sekarang dan masalahnya

Cara kerja sekarang: <apa yang dipakai dan di mana informasi hilang, misalnya "catatan di Excel dan pesanan lewat chat">

| Langkah kerja | Siapa dan pakai apa | Yang sering salah |
|---|---|---|
| <pesan, serah terima, tagih, kembali, servis, ...> | | |

| No | Masalah utama | Rugi/bulan |
|---|---|---:|
| 1 | | |
| | Total | |

<Satu baris: masalah yang tidak bisa diselesaikan aplikasi, jika ada.>

## 3. Masalah yang diselesaikan

Cara kerja baru: <apa yang berubah, misalnya "pesanan dan stok tercatat di satu sistem, chat pelanggan dijawab agen AI">

Kenapa bukan opsi yang lebih murah: <satu sampai tiga kalimat: opsi yang lebih murah dan alasan opsi itu tidak cukup, atau saran mencoba opsi murah dulu>

| No | Fitur | Cara kerjanya | Dampak |
|---|---|---|---|
| 1 | | | <biaya turun / pendapatan naik / waktu staf> |

| Fase | Isi | Biaya |
|---|---|---:|
| 1 | | |

Target 3 bulan: <3-4 target terukur>

## 4. Simulasi kerugian dan keuntungan

### <Masalah 1>

| | Hitungan | Rp/bulan |
|---|---|---:|
| Sebelum | <jumlah × frekuensi × biaya per kejadian ÷ periode, dengan tag (A)/(S)> | −<rugi> |
| Sesudah (<fitur>) | <tingkat perbaikan dan hasilnya> | −<sisa rugi> |
| Untung | | +<untung> |

<Ulangi untuk setiap masalah utama.>

<Tempel seluruh keluaran scripts/simulate.py apa adanya. Isinya sudah memakai heading ###: Ringkasan per masalah, Biaya operasional per bulan, Total per bulan, Skenario, Hasil per fase (jika ada fase), dan kalimat penutup tentang balik modal.>

<Jika ada fase, satu kalimat: fase mana yang paling cepat balik modal, dan apakah fase berikutnya layak.>

<Opsional, satu kalimat: arti hasilnya bagi pemilik, misalnya untungnya tipis dan opsi murah perlu dicoba dulu.>

### Yang perlu dicek ke pemilik bisnis

<Tiga sampai lima pertanyaan untuk angka (A) yang paling memengaruhi hasil.>

<Jika masih ada angka (A) lain: tabel singkat "Asumsi lain" dengan kolom Angka | Nilai | Dipakai di.>
```

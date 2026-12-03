# Output template

Write the file in the user's language. The skeleton below is in Indonesian; translate the labels for other languages. Keep bold for the final net figure only, and use no em dashes.

```markdown
# <Nama bisnis>: kerugian sebelum dan sesudah <web app / AI agent>

<Satu atau dua kalimat: jenis bisnis, skala (unit, staf), omzet per bulan. Jika fiktif, tulis "Simulasi untuk bisnis fiktif". Tulis bahwa angka (A) adalah asumsi dan (S) bersumber.>

## 1. <Masalah>

| | Hitungan | Rp/bulan |
|---|---|---:|
| Sebelum | <jumlah × frekuensi × biaya per kejadian ÷ periode, dengan tag (A)/(S)> | −<rugi> |
| Sesudah (<fitur>) | <tingkat perbaikan dan hasilnya> | −<sisa rugi> |
| Untung | <jenis: pendapatan naik / biaya turun / waktu staf> | +<untung> |

<Ulangi untuk setiap masalah utama, paling banyak enam. Masalah dengan beberapa bagian (misalnya tagihan bocor: denda, kerusakan, kelebihan pemakaian) boleh memakai satu tabel dengan kolom Bagian | Sebelum | Sesudah | Untung dan baris Total.>

---

## Total per bulan

<Tempel tabel "Total per bulan" dari scripts/simulate.py.>

<Tempel tabel "Skenario" jika pengguna meminta rentang hasil.>

<Satu kalimat dari skrip: biaya pembuatan kembali dalam berapa bulan, dan untung bersih per tahun.>

## Yang perlu dicek ke pemilik bisnis

<Tiga sampai lima pertanyaan untuk angka (A) yang paling memengaruhi hasil.>
```

If the user asked for the full case, add these sections above the first problem, each kept short:

1. `## Cerita founder`: the table from `founder-story.md`.
2. `## Masalah di workflow sekarang`: the ranked list of main problems with their monthly loss.
3. `## Fitur yang menyelesaikan masalah`: the problem, feature, how it works, effect table from `solutions.md`, plus the phases and three-month targets.

# Output template

Write the file in the user's language. The skeleton below is in Indonesian; translate the headings and labels for other languages. It must render on GitHub: Mermaid `flowchart` only, no HTML, no em dashes. Bold only the impact numbers, callout prefixes, and totals.

````markdown
# <Nama project>: <apa yang dilakukan, dalam 4-8 kata>

> <Satu kalimat yang menjual: masalah apa yang hilang dan seberapa besar. Contoh: "Web app dan agen AI untuk rental laptop yang membebaskan 93 jam kerja admin per bulan dan menagih denda yang selama ini terlewat.">
>
> <Label: Studi kasus fiktif / prediksi dari data publik / bisnis nyata, plus angka apa yang bersumber dan apa yang asumsi. Tag: `(A)` asumsi, `(S)` bersumber, `(A/S)` gabungan.>

## Dampak sekilas

| | Jam staf terbebas | Uang diselamatkan | Biaya jalan | Hemat bersih (uang) |
|---|---:|---:|---:|---:|
| Sekarang | **<jam>/bulan** | **<uang>/bulan** | <biaya>/bulan | **<bersih>/bulan** |
| Di <g>x skala | <jam>/bulan (<orang> orang) | <uang>/bulan | <biaya>/bulan | <bersih>/bulan |

| Fase | Yang dibangun | Hemat uang/bulan | Status |
|---:|---|---:|---|
| 1 | <cakupan, maks 8 kata> | <"Tambahan fase ini (uang)" dari simulate.py> | <2-6 kata: Bangun sekarang / Bangun setelah fase 1 / Tunda: ukur <apa> dulu> |

<Tanpa paragraf di bagian ini. Alasan, syarat, dan pilihan desain (misalnya kenapa tidak pakai QRIS) masuk ke bagian 3 dan 4.>

## 1. Bisnisnya

| Parameter | Nilai |
|---|---|
| Usaha dan lokasi | |
| Pelanggan | |
| Aset / stok | |
| Tim | |
| Omzet/bulan | <volume × harga per segmen> |
| Utilisasi | <terpakai dari kapasitas, jika ada kerugian permintaan> |
| Alat sekarang | |

| Area | Catatan | Disimpan di | Sekarang | Tambah/bulan |
|---|---|---|---:|---:|
| <area operasional> | <apa yang dicatat> | <kertas / Sheet / folder Drive / chat WA / galeri HP> | | |

## 2. Masalahnya

| Area | Sekarang (manual) | Yang kacau saat tumbuh | Sesudah |
|---|---|---|---|
| <area> | <alat dan cara sekarang, frasa pendek> | <tanda yang rusak: dua sumber data, tidak ada kunci, kerja manual per catatan, susah dicari, hitung manual> | <Web app / Agen AI: apa yang berubah> |

| No | Masalah | Di mana macetnya | Rugi/bulan |
|---:|---|---|---:|
| 1 | <nama persis, dipakai di semua bagian> | | <dari simulate.py> |

> **Cukup Excel/SOP (tidak dibangun):** <masalah yang 70%+ selesai dengan Sheet/Form/SOP, beserta caranya.>

> **Di luar ranah aplikasi:** <risiko yang tetap ada dengan alat apa pun.>

## 3. Keputusan solusi

| Masalah | Solusi | Kenapa bukan opsi lain |
|---|---|---|
| | Web app / Agen AI | |

> **Software siap pakai:** <nama, harga dengan sumber, dan celah konkret yang tersisa. Jujur kalau software itu sebenarnya cukup.>

> **Pilihan desain:** <opsional: keputusan yang menekan biaya jalan, misalnya transfer dengan kode unik alih-alih QRIS, beserta angkanya.>

## 4. Yang dibangun

| Fase | Cakupan | Target 3 bulan |
|---:|---|---|
| 1 | <MVP> | <1-2 metrik terukur> |

**Use case**

```mermaid
flowchart LR
    A1["<Aktor kiri: pelanggan, agen AI>"]
    subgraph Sistem["<Nama sistem>"]
        UC1(["<Kata kerja + objek>"])
        UC2(["<Use case fase lanjut> (fase 2)"])
    end
    A2["<Aktor kanan: admin, pemilik, tugas terjadwal>"]
    A1 --- UC1
    UC2 --- A2
```

**Fitur MVP**

- <Fitur>: <masalah yang diselesaikan>

**Alur utama**

1. <langkah>

**Tabel data inti**

| Tabel | Kolom kunci |
|---|---|
| | |

```mermaid
flowchart LR
    <arsitektur singkat: web app, database, agen, layanan luar>
```

## 5. Simulasi penghematan

<Tempel seluruh keluaran scripts/simulate.py apa adanya.>

<Pilih salah satu penutup:>

### Asumsi kunci sensitif

| Parameter | Nilai dipakai | Kalau berubah |
|---|---|---|
| <4-6 asumsi (A) yang paling menggerakkan hasil> | | |

### Yang perlu dicek ke pemilik bisnis

| Pertanyaan | Nilai dipakai sekarang | Dampak ke hasil |
|---|---|---|
| <3-5 angka (A) paling sensitif> | | |

## 6. Sumber data

| No | Tag | Data | Nilai dan tanggal | Sumber | Dipakai di |
|---:|---|---|---|---|---|
| 1 | S | | | [<Penerbit: judul>](<URL halaman data>) | |
````

## README block

After writing the case study, give the developer a short block to paste into the project README:

```markdown
## Kenapa project ini ada

<Satu kalimat masalah dan dampaknya.> Studi kasus lengkap, termasuk keputusan web app vs agen AI dan simulasi penghematan: [docs/CASE-STUDY.md](docs/CASE-STUDY.md).
```

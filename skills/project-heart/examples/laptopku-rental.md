# LaptopKu Rental: booking, denda, dan chat WhatsApp yang berjalan sendiri

> Web app dan agen AI untuk rental laptop yang membebaskan **93 jam kerja admin per bulan**, menagih denda telat yang selama ini terlewat, dan membalas chat malam saat admin sudah pulang.
>
> Studi kasus fiktif (Jakarta, 1 toko, 120 laptop). Upah, tarif WhatsApp, pajak, dan harga software diambil dari data publik; frekuensi masalah adalah asumsi. Tag: `(A)` asumsi, `(S)` bersumber, `(A/S)` gabungan.

## Dampak sekilas

| Jam admin terbebas | Uang diselamatkan | Biaya jalan | Hemat bersih (uang) |
|---:|---:|---:|---:|
| **93 jam/bulan** | **+Rp3,26 jt/bulan** | Rp1,58 jt/bulan | **+Rp1,68 jt/bulan** |

| Fase | Yang dibangun | Hemat uang/bulan | Status |
|---:|---|---:|---|
| 1 | Booking per nomor seri, serah terima, rekap otomatis | +Rp0,59 jt | Bangun sekarang |
| 2 | Denda otomatis dan pengingat WhatsApp | +Rp1,51 jt | Bangun setelah fase 1 |
| 3 | Agen AI penjawab chat WhatsApp | −Rp0,42 jt | Tunda: ukur chat malam dulu |

## 1. Bisnisnya

| Parameter | Nilai |
|---|---|
| Usaha dan lokasi | Rental laptop untuk mahasiswa, event, dan kantor (Jakarta, 1 toko) |
| Pelanggan | Mahasiswa dan event sewa harian; 8 kantor sewa bulanan |
| Aset / stok | 120 laptop (A), 20 di antaranya spek tinggi |
| Tim | 3 admin di 2 shift, 1 teknisi (A) |
| Omzet/bulan | Rp101,00 jt (A): harian 300 transaksi × Rp250 rb = Rp75,00 jt; bulanan 40 unit × Rp650 rb = Rp26,00 jt |
| Utilisasi | 1.800 dari 3.600 unit-hari tersewa (50%): harian 300 × 2 hari + bulanan 40 × 30 hari (A) |
| Alat sekarang | Chat WhatsApp, satu Google Sheet bersama, cek transfer bank manual |

Jam 21.00 seorang mahasiswa bertanya lewat WhatsApp apakah laptop spek tinggi kosong untuk besok. Admin sudah pulang, jadi pesannya baru dibaca jam 08.00, dan saat itu mahasiswa tersebut sudah menyewa di tempat lain. Paginya tiga admin menyalin chat semalam ke Sheet sambil terus membalas chat baru. Saat laptop kembali telat, admin shift sore tidak tahu jam berapa unit itu seharusnya kembali, jadi dendanya sering tidak ditagih.

## 2. Masalahnya

```mermaid
flowchart LR
    subgraph Now["Sekarang: WA + Google Sheet"]
        N1["Chat masuk: malam tak dibalas"] --> N2["Salin ke Sheet: jadwal bentrok"]
        N2 --> N3["Laptop kembali telat: denda terlewat"]
        N3 --> N4["Rekap: cocokkan transfer manual"]
    end
    subgraph New["Sesudah: web app + agen AI"]
        T1["Agen AI balas 24 jam"] --> T2["Kalender kunci nomor seri"]
        T2 --> T3["Denda dihitung dari jam kembali"]
        T3 --> T4["Rekap kas otomatis"]
    end
    Now ==> New
```

| No | Masalah | Di mana macetnya | Rugi/bulan |
|---:|---|---|---:|
| 1 | Salin booking dari chat WA ke Sheet dan cocokkan transfer | 3 admin menyalin chat dan mencocokkan mutasi bank setiap hari | Rp4,26 jt (waktu staf) |
| 2 | Denda telat tidak tertagih | Jam kembali tidak tercatat, shift berikutnya tidak tahu unit telat | Rp2,70 jt |
| 3 | Admin menjawab chat berulang soal stok, harga, dan syarat | 900 chat per bulan dengan pertanyaan yang sama | Rp1,64 jt (waktu staf) |
| 4 | Pesanan hilang dari chat malam saat unit tersedia | Tidak ada yang membalas setelah jam kerja | Rp1,50 jt |
| 5 | Double booking unit spek tinggi saat stok penuh | Dua admin menjanjikan unit yang sama di musim skripsi dan event | Rp1,05 jt |

> **Cukup Excel/SOP (tidak dibangun):** Kondisi unit saat serah terima (Google Form dengan 3 foto wajib dan checklist), jadwal servis (`=TODAY()-TglMasuk` + warna merah lewat 7 hari), dan deposit KTP atau uang jaminan (SOP). Rumus denda di Sheet juga sudah menagih 70% denda telat, jadi hanya 30% sisanya yang dihitung di masalah 2.

> **Di luar ranah aplikasi:** Laptop dibawa kabur penyewa (ditangani deposit dan asuransi), permintaan yang sepi di luar musim skripsi dan event, dan harga sewa pesaing.

## 3. Keputusan solusi

| Masalah | Solusi | Kenapa bukan opsi lain |
|---|---|---|
| Salin booking dari chat WA ke Sheet dan cocokkan transfer | Web app | Form booking yang langsung mengisi jadwal menghapus langkah salin; agen AI tidak perlu karena datanya sudah terstruktur |
| Denda telat tidak tertagih | Web app | Butuh jam kembali yang tercatat dan dihitung otomatis lintas shift; rumus Sheet sudah menagih 70%, sisanya bocor saat pergantian shift |
| Admin menjawab chat berulang soal stok, harga, dan syarat | Agen AI | Pertanyaannya bebas dalam bahasa sehari-hari; jawabannya butuh stok live dari web app |
| Pesanan hilang dari chat malam saat unit tersedia | Agen AI | Chat datang saat admin pulang; web app saja tetap butuh orang untuk membalas |
| Double booking unit spek tinggi saat stok penuh | Web app | 3 admin di 2 shift mengubah jadwal yang sama; Sheet tidak bisa menolak jadwal yang bentrok |

> **Software siap pakai:** [Booqable](https://www.capterra.com/p/138689/Booqable/pricing/) paket Grow USD 69/bulan (Capterra, 2026), sekitar Rp1,14 jt/bulan pada kurs Rp16.500 (A/S), sudah punya kalender ketersediaan untuk rental. Celahnya: antarmuka dan tagihan dalam USD, pembayaran transfer bank lokal dan balasan WhatsApp tidak bawaan (perlu dicek), dan langganannya 2,8 kali biaya jalan web app ini (Rp0,41 jt/bulan). Untuk pemilik yang tidak punya developer, Booqable tetap pilihan yang masuk akal untuk fase 1.

## 4. Yang dibangun

| Fase | Cakupan | Target 3 bulan |
|---:|---|---|
| 1 | MVP: booking per nomor seri, serah terima, rekap otomatis | 100% booking lewat sistem; double booking 0 kasus di musim ramai |
| 2 | Denda otomatis dan pengingat WhatsApp | Minimal 85% denda telat tertagih |
| 3 | Agen AI penjawab chat WhatsApp | Minimal 50% chat selesai tanpa admin; dibangun hanya kalau jam admin yang terbebas punya tugas baru dan log chat 1 bulan menunjukkan minimal 6 penyewa hilang di malam hari |

**Use case**

```mermaid
flowchart LR
    Pelanggan["Pelanggan"]
    Agen["Agen AI (fase 3)"]
    subgraph Sistem["Web app LaptopKu"]
        UC1(["Cek ketersediaan"])
        UC2(["Booking laptop"])
        UC3(["Bayar DP"])
        UC5(["Tanya stok lewat WhatsApp (fase 3)"])
        UC6(["Konfirmasi DP"])
        UC7(["Serah terima unit"])
        UC8(["Terima pengembalian"])
        UC9(["Tagih denda telat (fase 2)"])
        UC10(["Lihat rekap harian"])
        UC11(["Kirim pengingat H-1 (fase 2)"])
    end
    Admin["Admin"]
    Pemilik["Pemilik"]
    Jadwal["Tugas terjadwal"]
    Pelanggan --- UC1
    Pelanggan --- UC2
    Pelanggan --- UC3
    Pelanggan --- UC5
    Agen --- UC5
    UC6 --- Admin
    UC7 --- Admin
    UC8 --- Admin
    UC9 --- Admin
    UC10 --- Pemilik
    UC11 --- Jadwal
```

Agen AI memakai cek ketersediaan dan booking yang sama dengan halaman booking; ia tidak punya data sendiri.

**Fitur MVP**

- Kalender per nomor seri dengan constraint database yang menolak jadwal tumpang tindih: double booking unit spek tinggi.
- Form booking (dipakai admin dan pelanggan) yang langsung mengisi jadwal dan rekap kas: salin chat ke Sheet.
- Serah terima dan pengembalian yang mencatat jam aktual, dasar hitung denda di fase 2: denda telat tidak tertagih.

**Alur utama**

1. Pelanggan atau admin memilih laptop dan tanggal; sistem hanya menampilkan unit yang kosong.
2. Booking tersimpan dengan status `menunggu DP`; unit tertahan 30 menit.
3. Admin menandai DP masuk setelah cek mutasi; status jadi `terkonfirmasi`.
4. Saat serah terima, admin memindai nomor seri dan sistem mencatat jam keluar.
5. Saat kembali, sistem mencatat jam masuk dan menghitung denda jika telat (fase 2).
6. Rekap harian (uang masuk, unit keluar, unit telat) terbentuk otomatis.

**Tabel data inti**

| Tabel | Kolom kunci |
|---|---|
| `units` | `serial`, `spec_tier`, `daily_rate`, `status` |
| `customers` | `id`, `name`, `phone`, `id_card_ref` |
| `bookings` | `id`, `unit_serial`, `customer_id`, `start_at`, `end_at`, `status` |
| `handovers` | `booking_id`, `out_at`, `in_at`, `condition_note` |
| `charges` | `booking_id`, `type` (sewa, denda, kerusakan), `amount`, `paid_at` |

```mermaid
flowchart LR
    Cust["Pelanggan"] -->|chat| WA["WhatsApp Cloud API"]
    WA --> Agent["Agen AI (fase 3)"]
    Agent -->|cek stok, buat booking| App["Web app"]
    Admin["Admin"] --> App
    App --> DB[("PostgreSQL")]
    App -->|pengingat H-1| WA
    Agent --> LLM["LLM API"]
```

## 5. Simulasi penghematan

### Dasar hitungan dan batas perbaikan

| Masalah | Rumus sebelum | Batas perbaikan realistis |
|---|---|---|
| Salin booking dari chat WA ke Sheet dan cocokkan transfer | 3 admin × 1,5 jam/hari × 26 hari = 117 jam/bln (A) × Rp36,43 rb/jam ([UMP DKI 2026](https://ekonomi.bisnis.com/read/20251224/12/1939424/sah-ump-dki-jakarta-2026-naik-617-tembus-rp572-juta) Rp5,73 jt (S) × 1,10 BPJS (A) ÷ 173 jam) | 60%; mutasi transfer bank tetap dicek manual sekali sehari dan penyewa walk-in tetap diinput admin |
| Denda telat tidak tertagih | 60 kasus telat/bln (A) × 1,5 hari × Rp100 rb = Rp9,00 jt; rumus denda di Sheet + SOP tagih saat kembali sudah menagih 70% (Stage 0), sisa 30% lolos karena beda shift dan tidak ada catatan jam kembali (A) | 60%; sebagian penyewa tetap menawar denda dan pemilik memilih memberi keringanan ke pelanggan tetap |
| Double booking unit spek tinggi saat stok penuh | 3 kasus/bln (A) × Rp350 rb sewa unit pengganti dari rekanan + kurir (A); hanya unit spek tinggi saat musim skripsi dan event, karena di luar itu admin bisa memberi unit lain dari 50% stok yang menganggur | 85%; penyewa sebelumnya yang telat kembali tetap bisa menggeser jadwal |
| Admin menjawab chat berulang soal stok, harga, dan syarat | 900 chat jam kerja/bln (A) × 3 menit = 45 jam × Rp36,43 rb/jam (A/S) | 50%; nego harga sewa korporat, komplain, dan kasus kerusakan tetap dioper ke admin |
| Pesanan hilang dari chat malam saat unit tersedia | 200 chat malam dan libur/bln (A); 9 calon penyewa pindah ke rental lain sebelum dibalas pagi, saat unit yang diminta sedang menganggur (A); halaman booking fase 1 sudah menangkap sepertiganya (yang mau membuka tautan), sisa 6 × Rp250 rb rata-rata transaksi; sewa laptop nyaris tanpa biaya variabel, jadi dihitung harga penuh (A) | 50%; sebagian calon penyewa hanya membandingkan harga dan tetap ingin bicara dengan manusia |

### Ringkasan per masalah

| Masalah | Fitur | Solusi | Fase | Dampak | Rugi sebelum | Rugi sesudah | Hemat | Turun |
|---|---|---|---:|---|---:|---:|---:|---|
| Salin booking dari chat WA ke Sheet dan cocokkan transfer | Form booking yang langsung mengisi jadwal, stok, dan rekap kas | Web app | 1 | Waktu staf | −Rp4,26 jt | −Rp1,70 jt | (+Rp2,56 jt) | ██████░░░░ 60% |
| Denda telat tidak tertagih | Denda dihitung otomatis dari jam kembali, pengingat H-1, dan tagihan terbuka per penyewa | Web app | 2 | Pendapatan naik | −Rp2,70 jt | −Rp1,08 jt | +Rp1,62 jt | ██████░░░░ 60% |
| Double booking unit spek tinggi saat stok penuh | Kalender per nomor seri yang menolak jadwal bentrok | Web app | 1 | Biaya turun | −Rp1,05 jt | −Rp0,16 jt | +Rp0,89 jt | █████████░ 85% |
| Admin menjawab chat berulang soal stok, harga, dan syarat | Agen AI membalas chat WA dengan data stok dan harga dari web app | Agen AI | 3 | Waktu staf | −Rp1,64 jt | −Rp0,82 jt | (+Rp0,82 jt) | █████░░░░░ 50% |
| Pesanan hilang dari chat malam saat unit tersedia | Agen AI menjawab 24 jam dan menahan unit 30 menit sampai DP masuk | Agen AI | 3 | Pendapatan naik | −Rp1,50 jt | −Rp0,75 jt | +Rp0,75 jt | █████░░░░░ 50% |

Angka dalam kurung adalah waktu staf yang terbebas, dihitung setara gaji. Angka itu baru jadi uang kalau bisnis tidak perlu menambah orang, bisa mengurangi shift, atau memakai jamnya untuk pekerjaan yang menghasilkan.

### Biaya jalan per bulan

Hanya infrastruktur dan layanan pihak ketiga. Biaya bangun dan perawatan tidak dihitung karena dikerjakan developer sendiri.

| Komponen | Solusi | Fase | Hitungan | Rp/bulan |
|---|---|---:|---|---:|
| Server, database, domain, dan backup | Web app | 1 | VPS 2 GB + PostgreSQL + domain + backup harian (A) | Rp0,30 jt |
| WhatsApp API: template pengingat | Web app | 2 | 300 pesan utility/bln (A) × USD 0,02 (A, cek rate card Meta) × Rp16.500 (A) × 1,11 ([PPN PMSE efektif 11%](https://pajak.go.id/id/tentang-pajak/digital), S) = Rp0,11 jt (A/S) | Rp0,11 jt |
| WhatsApp API: balasan agen | Agen AI | 3 | 1.100 chat × 3 balasan = 3.300 pesan layanan/bln (A) − 1.000 gratis ([Meta, berlaku 1 Okt 2026](https://developers.facebook.com/docs/whatsapp/pricing), S) = 2.300 × USD 0,02 (A) × Rp16.500 (A) × 1,11 (S) = Rp0,84 jt (A/S) | Rp0,84 jt |
| API LLM agen | Agen AI | 3 | 1.100 chat/bln (A) × Rp300/chat (A) | Rp0,33 jt |
| **Total** | | | | **Rp1,58 jt** |

### Total per bulan

| | Rp/bulan |
|---|---:|
| Kerugian sebelum | −Rp11,15 jt |
| Kerugian sesudah | −Rp4,51 jt |
| Uang yang diselamatkan (biaya turun + pendapatan naik) | +Rp3,26 jt |
| Waktu staf terbebas, setara gaji (93 jam/bulan) | (+Rp3,38 jt) |
| Biaya jalan | −Rp1,58 jt |
| **Hemat bersih (uang saja)** | **+Rp1,68 jt** |
| **Hemat bersih (uang + waktu staf)** | **+Rp5,06 jt** |

### Perbandingan web app dan agen AI

| Solusi | Jumlah masalah | Uang diselamatkan | Waktu staf | Biaya jalan | Bersih (uang) | Bersih (uang + waktu staf) |
|---|---:|---:|---:|---:|---:|---:|
| Web app | 3 | +Rp2,51 jt | (+Rp2,56 jt) | −Rp0,41 jt | +Rp2,10 jt | +Rp4,66 jt |
| Agen AI | 2 | +Rp0,75 jt | (+Rp0,82 jt) | −Rp1,17 jt | −Rp0,42 jt | +Rp0,40 jt |

Agen AI hanya untung kalau waktu staf dihitung (−Rp0,42 jt/bulan dari uang saja), jadi manfaatnya bergantung pada apakah jam yang terbebas benar-benar dipakai.

### Hasil per fase (kumulatif)

| Sampai fase | Uang diselamatkan | Waktu staf | Biaya jalan | Bersih (uang) | Bersih (uang + waktu staf) | Tambahan fase ini (uang) | Tambahan fase ini (uang + waktu staf) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1. MVP: booking per nomor seri, serah terima, rekap otomatis | +Rp0,89 jt | (+Rp2,56 jt) | −Rp0,30 jt | +Rp0,59 jt | +Rp3,15 jt | +Rp0,59 jt | +Rp3,15 jt |
| 2. Denda otomatis dan pengingat WhatsApp | +Rp2,51 jt | (+Rp2,56 jt) | −Rp0,41 jt | +Rp2,10 jt | +Rp4,66 jt | +Rp1,51 jt | +Rp1,51 jt |
| 3. Agen AI penjawab chat WhatsApp | +Rp3,26 jt | (+Rp3,38 jt) | −Rp1,58 jt | +Rp1,68 jt | +Rp5,06 jt | −Rp0,42 jt | +Rp0,40 jt |

Dengan cakupan penuh, bisnis menghemat +Rp1,68 jt/bulan dalam bentuk uang (sekitar Rp20,16 jt/tahun) setelah biaya jalan, ditambah waktu staf setara Rp3,38 jt/bulan.

### Asumsi kunci sensitif

| Parameter | Nilai dipakai | Kalau berubah |
|---|---|---|
| Waktu salin chat dan cocok transfer | 1,5 jam/admin/hari (117 jam/bulan) | Kalau separuhnya, jam terbebas fase 1 turun dari 70 ke 35 jam/bulan (setara Rp1,28 jt) |
| Denda telat yang masih lolos setelah rumus Sheet | 30% dari Rp9,00 jt | Kalau hanya 15%, uang dari denda turun dari +Rp1,62 jt ke +Rp0,81 jt/bulan |
| Tarif pesan WhatsApp Indonesia | USD 0,02/pesan (A, belum dicek di rate card Meta) | Kalau USD 0,04, biaya balasan agen jadi Rp1,69 jt dan agen AI rugi −Rp0,45 jt/bulan bahkan dengan waktu staf |
| Balasan agen per chat | 3 pesan | Kalau 5 pesan, biaya WhatsApp agen jadi Rp1,65 jt dan agen AI rugi −Rp0,41 jt/bulan |
| Pesanan malam yang hilang saat unit kosong | 6 per bulan | Kalau 12, uang dari agen naik ke +Rp1,50 jt dan agen AI untung +Rp0,33 jt/bulan dari uang saja |

## 6. Sumber data

| No | Tag | Data | Nilai dan tanggal | Sumber | Dipakai di |
|---:|---|---|---|---|---|
| 1 | S | UMP DKI Jakarta 2026 | Rp5.729.876/bulan, berlaku 1 Januari 2026 | [Bisnis.com: UMP DKI Jakarta 2026](https://ekonomi.bisnis.com/read/20251224/12/1939424/sah-ump-dki-jakarta-2026-naik-617-tembus-rp572-juta) | Biaya per jam admin (Rp36,43 rb) |
| 2 | S | Pesan layanan WhatsApp ditagih per pesan, 1.000 pesan layanan gratis per nomor per bulan | Berlaku 1 Oktober 2026 | [Meta for Developers: Pricing on the WhatsApp Business Platform](https://developers.facebook.com/docs/whatsapp/pricing) | Biaya jalan: balasan agen |
| 3 | S | PPN PMSE 12% × DPP 11/12, efektif 11% | 2025-2026 | [DJP: Informasi pemungutan PPN produk digital](https://pajak.go.id/id/tentang-pajak/digital) | Biaya jalan: WhatsApp API |
| 4 | A/S | Harga Booqable paket Grow | USD 69/bulan (2026) × kurs Rp16.500 (A) | [Capterra: Booqable pricing](https://www.capterra.com/p/138689/Booqable/pricing/) | Perbandingan software siap pakai |

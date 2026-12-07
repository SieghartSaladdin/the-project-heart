# LaptopKu Rental: booking, denda, dan chat WhatsApp yang tidak lagi disalin manual

> Web app untuk rental laptop yang membebaskan **70 jam kerja admin per bulan** dan menagih denda telat yang selama ini terlewat. Agen AI untuk chat WhatsApp ikut dihitung, tapi belum menutup biaya jalannya di volume sekarang.
>
> Studi kasus fiktif (Jakarta, 1 toko, 120 laptop). Upah, aturan WhatsApp, pajak, dan harga software diambil dari data publik; volume dan frekuensi masalah adalah asumsi. Tag: `(A)` asumsi, `(S)` bersumber, `(A/S)` gabungan.

## Dampak sekilas

| | Jam staf terbebas | Uang diselamatkan | Biaya jalan | Hemat bersih (uang) |
|---|---:|---:|---:|---:|
| Sekarang | **93 jam/bulan** | **+Rp2,51 jt/bulan** | Rp1,30 jt/bulan | **+Rp1,21 jt/bulan** |
| Di 2x skala | 186 jam/bulan (1,1 orang) | +Rp5,02 jt/bulan | Rp2,67 jt/bulan | +Rp2,35 jt/bulan |

| Fase | Yang dibangun | Hemat uang/bulan | Jam staf terbebas | Status |
|---:|---|---:|---:|---|
| 1 | Booking per nomor seri, serah terima, rekap otomatis | +Rp0,59 jt | 70 jam | Bangun sekarang |
| 2 | Denda otomatis dan pengingat WhatsApp | +Rp1,51 jt | 0 | Bangun setelah fase 1 |
| 3 | Agen AI penjawab chat WhatsApp | −Rp0,89 jt | 22 jam | Tunda: belum layak di volume ini |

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

| Area | Catatan | Disimpan di | Sekarang | Tambah/bulan |
|---|---|---|---:|---:|
| Stok dan jadwal | Unit per nomor seri, spek, status | Google Sheet, diedit 3 admin | 120 | 2 |
| Pesanan dan pembayaran | Booking dan DP | Chat WhatsApp, disalin ke Sheet | (A) | 300 |
| Pesanan dan pembayaran | Bukti transfer | Chat WhatsApp | (A) | 300 |
| Pengembalian dan denda | Jam kembali dan denda | Tidak dicatat; denda dihitung rumus Sheet | (A) | 300, 60 di antaranya telat |
| Data penyewa | Foto KTP | Galeri HP admin | (A) | 300 |
| Kondisi unit | Foto serah terima | Galeri HP admin | (A) | 300 |
| Pertanyaan pelanggan | Chat soal stok, harga, syarat | Chat WhatsApp | (A) | 900 |

## 2. Masalahnya

| Area | Sekarang (manual) | Yang kacau saat tumbuh | Sesudah |
|---|---|---|---|
| Stok dan jadwal | 120 unit di satu Google Sheet yang diedit 3 admin | Tidak ada kunci: unit spek tinggi dijanjikan dua kali saat musim ramai | Web app: kalender per nomor seri yang menolak jadwal bentrok |
| Pesanan dan pembayaran | 300 booking per bulan masuk lewat chat, disalin ke Sheet, bukti transfer dicocokkan ke mutasi | Kerja manual per catatan: jam salin dan cocok transfer naik sejalan jumlah booking | Web app: form booking langsung mengisi jadwal dan rekap kas |
| Pengembalian dan denda | Jam kembali tidak dicatat; denda dihitung rumus Sheet | Dua sumber data: shift berikutnya tidak tahu unit mana yang telat | Web app: jam kembali tercatat, denda dihitung otomatis, pengingat H-1 |
| Pertanyaan pelanggan | 900 chat per bulan soal stok, harga, dan syarat, dijawab admin dengan membuka Sheet | Kerja manual per chat | Agen AI: menjawab dari data stok web app, sisanya dioper ke admin |

| No | Masalah | Area | Rugi/bulan |
|---:|---|---|---:|
| 1 | Salin booking dari chat WA ke Sheet dan cocokkan transfer | Pesanan dan pembayaran | Rp4,26 jt (waktu staf) |
| 2 | Denda telat tidak tertagih | Pengembalian dan denda | Rp2,70 jt |
| 3 | Admin menjawab chat berulang soal stok, harga, dan syarat | Pertanyaan pelanggan | Rp1,64 jt (waktu staf) |
| 4 | Double booking unit spek tinggi saat stok penuh | Stok dan jadwal | Rp1,05 jt |

> **Cukup Excel/SOP (tidak dibangun):** Foto KTP dan foto serah terima lewat Google Form dengan unggahan wajib ke Drive, bukan galeri HP. Jadwal servis dengan rumus `=TODAY()-TglMasuk` dan warna merah lewat 7 hari. Deposit KTP atau uang jaminan sebagai aturan toko. Tagihan bulanan 8 kantor dari template Sheet. Rumus denda di Sheet sudah menagih 70% denda telat, jadi hanya 30% sisanya yang dihitung di masalah 2.

> **Di luar ranah aplikasi:** Laptop dibawa kabur penyewa (ditangani deposit dan asuransi), permintaan yang sepi di luar musim skripsi dan event, dan harga sewa pesaing.

## 3. Keputusan solusi

| Masalah | Solusi | Kenapa bukan opsi lain |
|---|---|---|
| Salin booking dari chat WA ke Sheet dan cocokkan transfer | Web app | Form booking yang langsung mengisi jadwal menghapus langkah salin; agen AI tidak perlu karena datanya sudah terstruktur |
| Denda telat tidak tertagih | Web app | Butuh jam kembali yang tercatat dan dihitung otomatis lintas shift; rumus Sheet sudah menagih 70%, sisanya bocor saat pergantian shift |
| Admin menjawab chat berulang soal stok, harga, dan syarat | Agen AI | Pertanyaannya bebas dalam bahasa sehari-hari dan jawabannya butuh stok live dari web app. Di 900 chat per bulan, biaya WhatsApp API dan LLM masih lebih besar dari jam admin yang dihemat |
| Double booking unit spek tinggi saat stok penuh | Web app | 3 admin di 2 shift mengubah jadwal yang sama; Sheet tidak bisa menolak jadwal yang bentrok |

> **Software siap pakai:** [Booqable](https://www.capterra.com/p/138689/Booqable/pricing/) paket Grow USD 69/bulan (Capterra, 2026), sekitar Rp1,14 jt/bulan pada kurs Rp16.500 (A/S), sudah punya kalender ketersediaan untuk rental. Celahnya: antarmuka dan tagihan dalam USD, pembayaran transfer bank lokal dan balasan WhatsApp tidak bawaan (perlu dicek), dan langganannya 2,8 kali biaya jalan web app ini (Rp0,41 jt/bulan). Untuk pemilik yang tidak punya developer, Booqable tetap pilihan yang masuk akal untuk fase 1.

## 4. Yang dibangun

| Fase | Cakupan | Target 3 bulan |
|---:|---|---|
| 1 | MVP: booking per nomor seri, serah terima, rekap otomatis | 100% booking lewat sistem; double booking 0 kasus di musim ramai |
| 2 | Denda otomatis dan pengingat WhatsApp | Minimal 85% denda telat tertagih |
| 3 | Agen AI penjawab chat WhatsApp | Tunda. Dibangun kalau rata-rata waktu per chat ternyata 5 menit atau lebih (diukur dari log chat 1 bulan), atau kalau tarif pesan WhatsApp turun |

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

### Ringkasan per masalah

| Masalah | Fitur | Solusi | Fase | Dampak | Rugi sebelum | Rugi sesudah | Hemat | Turun |
|---|---|---|---:|---|---:|---:|---:|---|
| Salin booking dari chat WA ke Sheet dan cocokkan transfer | Form booking yang langsung mengisi jadwal, stok, dan rekap kas | Web app | 1 | Waktu staf | −Rp4,26 jt | −Rp1,70 jt | (+Rp2,56 jt) | ██████░░░░ 60% |
| Denda telat tidak tertagih | Denda dihitung otomatis dari jam kembali, pengingat H-1, dan tagihan terbuka per penyewa | Web app | 2 | Pendapatan naik | −Rp2,70 jt | −Rp1,08 jt | +Rp1,62 jt | ██████░░░░ 60% |
| Double booking unit spek tinggi saat stok penuh | Kalender per nomor seri yang menolak jadwal bentrok | Web app | 1 | Biaya turun | −Rp1,05 jt | −Rp0,16 jt | +Rp0,89 jt | █████████░ 85% |
| Admin menjawab chat berulang soal stok, harga, dan syarat | Agen AI membalas chat WA dengan data stok dan harga dari web app, sisanya dioper ke admin | Agen AI | 3 | Waktu staf | −Rp1,64 jt | −Rp0,82 jt | (+Rp0,82 jt) | █████░░░░░ 50% |

Angka dalam kurung adalah waktu staf yang terbebas, dihitung setara gaji. Angka itu baru jadi uang kalau bisnis tidak perlu menambah orang, bisa mengurangi shift, atau memakai jamnya untuk pekerjaan yang menghasilkan.

### Biaya jalan per bulan

Hanya infrastruktur dan layanan pihak ketiga. Biaya bangun dan perawatan tidak dihitung karena dikerjakan developer sendiri.

| Komponen | Solusi | Fase | Hitungan | Rp/bulan |
|---|---|---:|---|---:|
| Server, database, domain, dan backup | Web app | 1 | VPS 2 GB + PostgreSQL + domain + backup harian (A) | Rp0,30 jt |
| WhatsApp API: template pengingat | Web app | 2 | 300 pesan utility/bln (A) × USD 0,02 (A, cek rate card Meta) × Rp16.500 (A) × 1,11 ([PPN PMSE efektif 11%](https://pajak.go.id/id/tentang-pajak/digital), S) = Rp0,11 jt (A/S) | Rp0,11 jt |
| WhatsApp API: balasan agen | Agen AI | 3 | 900 chat × 3 balasan = 2.700 pesan layanan/bln (A) − 1.000 gratis ([Meta, berlaku 1 Okt 2026](https://developers.facebook.com/docs/whatsapp/pricing), S) = 1.700 × USD 0,02 (A) × Rp16.500 (A) × 1,11 (S) = Rp0,62 jt (A/S); di 2x skala 4.400 × tarif yang sama = Rp1,61 jt | Rp0,62 jt |
| API LLM agen | Agen AI | 3 | 900 chat/bln (A) × Rp300/chat (A) | Rp0,27 jt |
| **Total** | | | | **Rp1,30 jt** |

### Total per bulan

| | Rp/bulan |
|---|---:|
| Kerugian sebelum | −Rp9,65 jt |
| Kerugian sesudah | −Rp3,76 jt |
| Uang yang diselamatkan (biaya turun + pendapatan naik) | +Rp2,51 jt |
| Waktu staf terbebas, setara gaji (93 jam/bulan) | (+Rp3,38 jt) |
| Biaya jalan | −Rp1,30 jt |
| **Hemat bersih (uang saja)** | **+Rp1,21 jt** |
| **Hemat bersih (uang + waktu staf)** | **+Rp4,59 jt** |

### Perbandingan web app dan agen AI

| Solusi | Jumlah masalah | Uang diselamatkan | Waktu staf | Biaya jalan | Bersih (uang) | Bersih (uang + waktu staf) |
|---|---:|---:|---:|---:|---:|---:|
| Web app | 3 | +Rp2,51 jt | (+Rp2,56 jt) | −Rp0,41 jt | +Rp2,10 jt | +Rp4,66 jt |
| Agen AI | 1 | 0 | (+Rp0,82 jt) | −Rp0,89 jt | −Rp0,89 jt | −Rp0,07 jt |

Agen AI belum menutup biaya jalannya sendiri (−Rp0,07 jt/bulan bahkan setelah waktu staf dihitung), jadi bagian ini perlu volume lebih besar atau dibuang dari cakupan.

### Saat bisnis 2 kali lebih besar

| | Sekarang | Di 2x skala |
|---|---:|---:|
| Jam staf terbebas per bulan | 93 | 186 |
| Setara orang (173 jam/bulan) | 0,5 | 1,1 |
| Uang diselamatkan | +Rp2,51 jt | +Rp5,02 jt |
| Waktu staf, setara gaji | (+Rp3,38 jt) | (+Rp6,76 jt) |
| Biaya jalan | −Rp1,30 jt | −Rp2,67 jt |
| **Hemat bersih (uang saja)** | **+Rp1,21 jt** | **+Rp2,35 jt** |
| **Hemat bersih (uang + waktu staf)** | **+Rp4,59 jt** | **+Rp9,11 jt** |

Di 2x skala, pekerjaan yang diambil alih aplikasi setara 1,1 orang (Rp6,76 jt/bulan). Tanpa aplikasi, bisnis perlu merekrut sebanyak itu; dengan aplikasi, rekrutmen itu tidak perlu, dan di titik itu waktu staf benar-benar jadi uang.

### Hasil per fase (kumulatif)

| Sampai fase | Uang diselamatkan | Waktu staf | Biaya jalan | Bersih (uang) | Bersih (uang + waktu staf) | Tambahan fase ini (uang) | Tambahan fase ini (uang + waktu staf) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1. MVP: booking per nomor seri, serah terima, rekap otomatis | +Rp0,89 jt | (+Rp2,56 jt) | −Rp0,30 jt | +Rp0,59 jt | +Rp3,15 jt | +Rp0,59 jt | +Rp3,15 jt |
| 2. Denda otomatis dan pengingat WhatsApp | +Rp2,51 jt | (+Rp2,56 jt) | −Rp0,41 jt | +Rp2,10 jt | +Rp4,66 jt | +Rp1,51 jt | +Rp1,51 jt |
| 3. Agen AI penjawab chat WhatsApp | +Rp2,51 jt | (+Rp3,38 jt) | −Rp1,30 jt | +Rp1,21 jt | +Rp4,59 jt | −Rp0,89 jt | −Rp0,07 jt |

Fase 3 menambah −Rp0,07 jt/bulan (uang + waktu staf), jadi fase ini sebaiknya ditunda sampai volumenya naik.

Dengan cakupan penuh, bisnis menghemat +Rp1,21 jt/bulan dalam bentuk uang (sekitar Rp14,52 jt/tahun) setelah biaya jalan, ditambah waktu staf setara Rp3,38 jt/bulan.

### Asumsi kunci sensitif

| Parameter | Nilai dipakai | Kalau berubah |
|---|---|---|
| Waktu salin chat dan cocok transfer | 1,5 jam per admin per hari (117 jam/bulan) | Kalau separuhnya, jam terbebas fase 1 turun dari 70 ke 35 jam/bulan (setara Rp1,28 jt) |
| Denda telat yang masih lolos setelah rumus Sheet | 30% dari Rp9,00 jt | Kalau hanya 15%, uang dari denda turun dari +Rp1,62 jt ke +Rp0,81 jt/bulan |
| Waktu admin per chat | 3 menit | Kalau 5 menit, agen AI membebaskan 37 jam dan untung +Rp0,48 jt/bulan setelah waktu staf dihitung |
| Tarif pesan WhatsApp Indonesia | USD 0,02 per pesan (A, belum dicek di rate card Meta) | Kalau USD 0,04, biaya balasan agen jadi Rp1,25 jt dan agen AI rugi −Rp0,70 jt/bulan bahkan dengan waktu staf |
| Faktor pertumbuhan | 2x | Di 2x skala agen AI tetap rugi −Rp0,51 jt/bulan dengan waktu staf, karena biaya pesan ikut naik setelah 1.000 pesan gratis habis |

## 6. Sumber data

| No | Tag | Data | Nilai dan tanggal | Sumber | Dipakai di |
|---:|---|---|---|---|---|
| 1 | S | UMP DKI Jakarta 2026 | Rp5.729.876/bulan, berlaku 1 Januari 2026 | [Bisnis.com: UMP DKI Jakarta 2026](https://ekonomi.bisnis.com/read/20251224/12/1939424/sah-ump-dki-jakarta-2026-naik-617-tembus-rp572-juta) | Biaya per jam admin (Rp36,43 rb) |
| 2 | S | Pesan layanan WhatsApp ditagih per pesan, 1.000 pesan layanan gratis per nomor per bulan | Berlaku 1 Oktober 2026 | [Meta for Developers: Pricing on the WhatsApp Business Platform](https://developers.facebook.com/docs/whatsapp/pricing) | Biaya jalan: balasan agen |
| 3 | S | PPN PMSE 12% × DPP 11/12, efektif 11% | 2025-2026 | [DJP: Informasi pemungutan PPN produk digital](https://pajak.go.id/id/tentang-pajak/digital) | Biaya jalan: WhatsApp API |
| 4 | A/S | Harga Booqable paket Grow | USD 69/bulan (2026) × kurs Rp16.500 (A) | [Capterra: Booqable pricing](https://www.capterra.com/p/138689/Booqable/pricing/) | Perbandingan software siap pakai |

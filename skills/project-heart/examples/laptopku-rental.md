# LaptopKu Rental: studi kasus web app dan agen AI

Simulasi untuk bisnis fiktif. Angka (A) adalah asumsi, (S) bersumber riset dengan tautan, (A/S) gabungan keduanya.

## 1. Cerita founder

Saya Hendra, pemilik LaptopKu Rental di Jakarta. Saya membeli laptop, PC, dan printer sendiri, lalu menyewakannya ke perusahaan dengan kontrak bulanan dan ke perorangan secara harian atau mingguan. Yang paling saya khawatirkan: unit yang tidak kembali, tagihan yang telat dibayar, dan saya tidak tahu unit mana yang sebenarnya menguntungkan.

| Data | Nilai |
|---|---|
| Produk/jasa | Sewa laptop, PC, dan printer |
| Aset | 200 unit: 120 laptop, 50 PC, 30 printer |
| Tim | 3 admin, 1 teknisi |
| Omzet per bulan | Rp185 jt (A): B2B 150 unit × Rp740 rb = Rp111 jt, perorangan 210 transaksi × Rp350 rb = Rp74 jt |

## 2. Workflow sekarang dan masalahnya

Cara kerja sekarang: catatan di Excel (Google Drive), pesanan lewat chat, foto KTP dikirim ke grup WhatsApp.

| Langkah kerja | Siapa dan pakai apa | Yang sering salah |
|---|---|---|
| Pesan | Admin, chat WhatsApp dan Excel | Unit yang sama dijanjikan ke dua penyewa |
| Verifikasi penyewa | Admin, foto KTP di grup WhatsApp | KTP dengan foto diganti lolos |
| Serah terima | Admin, tanpa foto kondisi | Kerusakan tidak bisa dibuktikan saat unit kembali |
| Tagih | Admin, invoice manual | Denda telat dan kelebihan cetak printer lupa ditagih |
| Kembali dan servis | Teknisi, buku tulis | Unit tertahan 21 hari, garansi terlewat |
| Rekap | 3 admin, Excel | Habis 2,5 jam per admin per hari, data tidak cocok |

| No | Masalah utama | Rugi/bulan |
|---|---|---:|
| 1 | Rekap manual oleh admin (waktu staf) | 6,5 jt |
| 2 | Tagihan bocor | 6,5 jt |
| 3 | Unit lama di servis | 5,4 jt |
| 4 | Unit dibawa kabur | 3 jt |
| 5 | Tidak ada jejak perubahan data | 1,85 jt |
| 6 | Unit merugi tetap dipertahankan | 0,7 jt |
| | Total | 23,95 jt |

Tidak bisa diselesaikan aplikasi: harga sewa B2B yang mulai kalah dari langganan resmi pabrikan.

## 3. Masalah yang diselesaikan

Cara kerja baru: semua unit, penyewa, dan tagihan tercatat di satu web app. Di fase 3, agen AI membaca foto meteran printer dan menagih lewat WhatsApp.

Kenapa bukan opsi yang lebih murah: Excel yang dirapikan tidak bisa menolak jadwal bentrok, menghitung denda, atau mencatat siapa mengubah data. Software rental siap pakai sudah dicoba dua minggu, tetapi tidak menangani tagihan meteran printer per klien dan kontrak B2B dengan unit pengganti.

| No | Solusi | Cara kerjanya | Dampak |
|---|---|---|---|
| 1 | Scan QR dan laporan otomatis | Status unit tercatat lewat scan, rekap dibuat sistem dari transaksi | Waktu staf |
| 2 | Denda otomatis, 3 foto wajib, input meteran printer | Sistem menghitung denda dan kelebihan cetak, foto jadi bukti kerusakan | Pendapatan naik |
| 2 | Agen AI tagihan (fase 3) | Membaca foto meteran yang dikirim klien dan mengirim pengingat bayar lewat WhatsApp | Pendapatan naik |
| 3 | Tiket servis, peringatan lebih dari 7 hari | Teknisi melihat tiket yang terlambat, garansi dicek dari nomor seri | Pendapatan naik |
| 4 | Verifikasi KTP dan selfie, deposit QRIS/VA | Wajah dicocokkan dengan data Dukcapil, deposit dibayar sebelum unit keluar | Biaya turun |
| 5 | Log aktivitas, persetujuan pemilik | Setiap perubahan tercatat, membatalkan denda harus disetujui pemilik | Biaya turun |
| 6 | Rapor laba per unit | Pendapatan dikurangi servis dan penyusutan per unit | Biaya turun |

| Fase | Isi | Biaya |
|---|---|---:|
| 1 | QR dan status unit, verifikasi penyewa, denda otomatis dan foto, log aktivitas | 35 jt (A) |
| 2 | Invoice B2B dan meteran printer, pengingat WhatsApp, tiket servis dan garansi | 30 jt (A) |
| 3 | Rapor laba per unit, portal klien B2B, agen AI tagihan | 20 jt (A) |

Target 3 bulan: 100% unit ber-QR, tidak ada perbaikan berbayar untuk unit bergaransi, rata-rata servis di bawah 10 hari, daftar unit merugi sudah ada.

## 4. Simulasi kerugian dan keuntungan

### Rekap manual oleh admin

| | Hitungan | Rp/bulan |
|---|---|---:|
| Sebelum | 3 admin × 2,5 jam per hari (A) = setara 1 admin penuh. [UMP DKI 2026](https://ekonomi.bisnis.com/read/20251224/12/1939424/sah-ump-dki-jakarta-2026-naik-617-tembus-rp572-juta) Rp5,73 jt (S) ditambah BPJS sekitar 10% (A), dibulatkan | −6,5 jt |
| Sesudah (scan QR, laporan otomatis) | Waktu rekap turun 70%. Admin tetap mengecek dan membetulkan data | −2 jt |
| Untung | Waktu staf, tidak dihitung sebagai uang | +4,5 jt |

### Tagihan bocor

| Bagian | Sebelum | Sesudah | Untung |
|---|---|---|---:|
| Denda telat | 50 kasus × 2 hari × Rp50 rb = Rp5 jt, yang tertagih hanya separuh, jadi bocor 2,5 jt (A) | Denda otomatis dan pengingat WhatsApp, 70% dari yang bocor jadi tertagih. Sebagian penyewa tetap menolak membayar | +1,75 jt |
| Kerusakan oleh penyewa | 2 kasus × Rp750 rb = Rp1,5 jt, yang tertagih hanya ⅓, jadi bocor 1 jt (A) | 3 foto wajib jadi bukti, 70% tertagih | +0,7 jt |
| Kelebihan cetak printer | 30 printer × 500 lembar × Rp300 = Rp4,5 jt, yang tertagih hanya ⅓, jadi bocor 3 jt (A) | Meteran dicatat tiap bulan, 70% tertagih | +2,1 jt |

### Unit lama di servis

| | Hitungan | Rp/bulan |
|---|---|---:|
| Sebelum | 13 unit masuk servis per bulan (A) × 21 hari ÷ 30 = 9,1 unit tertahan. Servis yang wajar (7 hari) hanya menahan 13 × 7 ÷ 30 = 3 unit, jadi 6 unit tertahan sia-sia × Rp900 rb sewa per bulan ([pasaran sewa laptop i5 Jakarta ±Rp970 rb](https://en.indotrading.com/jakarta/jasa-sewalaptop), A/S) | −5,4 jt |
| Sesudah (tiket servis, peringatan lebih dari 7 hari) | Servis selesai dalam 7 hari, jadi yang tertahan hanya 3 unit yang memang perlu diservis | 0 |
| Untung | 6 unit kembali disewakan | +5,4 jt |

### Unit dibawa kabur

| | Hitungan | Rp/bulan |
|---|---|---:|
| Sebelum | Dalam setahun hilang 2 MacBook Air (Rp34 jt) dan 1 printer (Rp2 jt) (A), dibagi 12 bulan. Modusnya e-KTP dengan foto diganti, seperti [kasus rental mobil di Yogyakarta](https://www.merdeka.com/peristiwa/pakai-e-ktp-palsu-buat-tipu-rental-mobil-4-orang-diciduk.html) (S) | −3 jt |
| Sesudah (verifikasi KTP dan selfie, deposit) | Kasus turun 80%. Penyewa dengan identitas asli tetap bisa kabur | −0,6 jt |
| Untung | | +2,4 jt |

### Tidak ada jejak perubahan data

| | Hitungan | Rp/bulan |
|---|---|---:|
| Sebelum | Salah input dan kecurangan kecil dianggap 1% omzet (A). [ACFE 2026](https://www.acfe.com/en-us/-/media/files/acfe/pdfs/rttn/2026/2026-report-to-the-nations.pdf) mencatat rata-rata 5% pendapatan (S) | −1,85 jt |
| Sesudah (log aktivitas, persetujuan pemilik) | Kerugian turun sekitar 70%. Kesalahan yang tidak sengaja tetap terjadi | −0,55 jt |
| Untung | | +1,3 jt |

### Unit merugi tetap dipertahankan

| | Hitungan | Rp/bulan |
|---|---|---:|
| Sebelum | 10 unit (A) masing-masing rugi Rp0,8 jt per tahun (sewa Rp6 jt − penyusutan Rp2,4 jt − servis Rp4,4 jt), dibagi 12 bulan | −0,7 jt |
| Sesudah (rapor laba per unit) | Ke-10 unit itu dijual, jadi penyebab ruginya hilang | 0 |
| Untung | | +0,7 jt |

### Ringkasan per masalah

| Masalah | Solusi | Fase | Dampak | Rugi sebelum | Rugi sesudah | Untung |
|---|---|---:|---|---:|---:|---:|
| Rekap manual oleh admin | Scan QR, laporan otomatis | 1 | Waktu staf | −Rp6,50 jt | −Rp2,00 jt | (+Rp4,50 jt) |
| Tagihan bocor: denda telat | Denda otomatis, pengingat WhatsApp | 1 | Pendapatan naik | −Rp2,50 jt | −Rp0,75 jt | +Rp1,75 jt |
| Tagihan bocor: kerusakan oleh penyewa | 3 foto wajib saat serah terima | 1 | Pendapatan naik | −Rp1,00 jt | −Rp0,30 jt | +Rp0,70 jt |
| Tagihan bocor: kelebihan cetak printer | Input meteran, agen AI membaca foto meteran | 2 | Pendapatan naik | −Rp3,00 jt | −Rp0,90 jt | +Rp2,10 jt |
| Unit lama di servis | Tiket servis, peringatan lebih dari 7 hari | 2 | Pendapatan naik | −Rp5,40 jt | 0 | +Rp5,40 jt |
| Unit dibawa kabur | Verifikasi KTP dan selfie, deposit | 1 | Biaya turun | −Rp3,00 jt | −Rp0,60 jt | +Rp2,40 jt |
| Tidak ada jejak perubahan data | Log aktivitas, persetujuan pemilik | 1 | Biaya turun | −Rp1,85 jt | −Rp0,55 jt | +Rp1,30 jt |
| Unit merugi tetap dipertahankan | Rapor laba per unit | 3 | Biaya turun | −Rp0,70 jt | 0 | +Rp0,70 jt |

Angka dalam kurung adalah waktu staf yang terbebas, bukan uang tunai.

### Biaya operasional per bulan

| Komponen | Hitungan | Rp/bulan |
|---|---|---:|
| Server dan domain | VPS dan backup (A) | Rp0,50 jt |
| WhatsApp API | 1.500 pesan utility × Rp356,65 + PPN 11% (S) | Rp0,60 jt |
| Verifikasi e-KYC | 60 pelanggan baru × ±Rp6 rb (A/S) | Rp0,35 jt |
| Maintenance | 15% × Rp85 jt per tahun ÷ 12 (A) | Rp1,05 jt |
| Cadangan | (A) | Rp0,50 jt |
| Total | | Rp3,00 jt |

### Total per bulan

| | Rp/bulan |
|---|---:|
| Kerugian sebelum | −Rp23,95 jt |
| Kerugian sesudah | −Rp5,10 jt |
| Selisih | +Rp18,85 jt |
| Dikurangi waktu staf yang terbebas (bukan uang tunai) | −Rp4,50 jt |
| Uang yang benar-benar didapat | +Rp14,35 jt |
| Biaya operasional | −Rp3,00 jt |
| **Untung bersih** | **+Rp11,35 jt** |

### Skenario

| Skenario | Yang dihitung | Untung/bulan | Bersih/bulan | Balik modal (bulan) | Bersih/tahun |
|---|---|---:|---:|---:|---:|
| Konservatif | Biaya turun saja | +Rp4,40 jt | +Rp1,40 jt | 60,7 | +Rp16,80 jt |
| Realistis | Biaya turun + pendapatan naik | +Rp14,35 jt | +Rp11,35 jt | 7,5 | +Rp136,20 jt |
| Penuh | Semua, termasuk waktu staf | +Rp18,85 jt | +Rp15,85 jt | 5,4 | +Rp190,20 jt |

### Hasil per fase (kumulatif, skenario realistis)

| Sampai fase | Biaya awal | Untung/bulan | Biaya operasional | Bersih/bulan | Balik modal (bulan) | Tambahan bersih fase ini | Balik modal fase ini |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1. Data unit, verifikasi, denda, log | Rp35,00 jt | +Rp6,15 jt | −Rp2,40 jt | +Rp3,75 jt | 9,3 | +Rp3,75 jt | 9,3 |
| 2. Invoice, meteran, WhatsApp, servis | Rp65,00 jt | +Rp13,65 jt | −Rp3,00 jt | +Rp10,65 jt | 6,1 | +Rp6,90 jt | 4,3 |
| 3. Rapor unit, portal B2B, agen AI | Rp85,00 jt | +Rp14,35 jt | −Rp3,00 jt | +Rp11,35 jt | 7,5 | +Rp0,70 jt | 28,6 |

Fase 3 sendiri butuh 28,6 bulan untuk menutup biayanya, lebih lama dari fase sebelumnya. Balik modal paling cepat dicapai dengan berhenti di fase 2 (6,1 bulan).

Biaya awal Rp85,00 jt kembali dalam sekitar 7,5 bulan (skenario realistis). Setelah itu untung bersih sekitar Rp136,20 jt per tahun.

Artinya bagi pemilik: mulai dari fase 1 dan 2. Rapor per unit dan agen AI di fase 3 dibuat setelah fase 2 terbukti, atau dicari versi yang lebih murah.

### Asumsi yang dipakai

Angka di bawah adalah prediksi untuk bisnis fiktif ini. Ganti dengan data asli kalau nanti ada.

| Pertanyaan | Jawaban prediksi | Dasar |
|---|---|---|
| Berapa jam per hari admin habis untuk rekap dan mencari data? | Sekitar 2,5 jam per admin per hari, tiga admin, jadi 7,5 jam per hari | Menyalin transaksi dari chat ke Excel, mencari foto KTP di grup WhatsApp, mencocokkan stok tiap sore |
| Berapa persen penyewa telat, dan berapa denda yang benar-benar tertagih? | 50 dari 210 sewa perorangan per bulan (25%), rata-rata 2 hari, denda Rp50 rb per hari, separuh tertagih | Admin lupa atau sungkan menagih pelanggan langganan |
| Berapa kuota dan tarif kelebihan cetak printer B2B? | Kuota 2.000 lembar, pemakaian rata-rata 2.500 lembar, tarif Rp300 per lembar, sepertiga tertagih | Meteran hanya dicatat kalau teknisi sempat datang |
| Berapa unit masuk servis per bulan, dan berapa hari rata-rata? | 13 unit per bulan, rata-rata 21 hari | Menunggu suku cadang, klaim garansi sering lupa diurus |
| Berapa unit hilang dalam setahun, dan berapa nilainya? | 3 unit: 2 MacBook Air (sekitar Rp34 jt) dan 1 printer (sekitar Rp2 jt), total Rp36 jt | Foto e-KTP yang diganti, klien kecil yang tidak mengembalikan unit |

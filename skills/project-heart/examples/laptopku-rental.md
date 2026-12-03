# LaptopKu Rental: kerugian sebelum dan sesudah web app

Simulasi untuk rental fiktif dengan 200 unit (120 laptop, 50 PC, 30 printer) dan omzet sekitar Rp185 jt per bulan. Semua angka adalah perkiraan dan belum dicek ke rental sungguhan.

## 1. Unit lama di servis

| | Hitungan | Rp/bulan |
|---|---|---:|
| Sebelum | 13 unit masuk servis per bulan × 21 hari ÷ 30 = 9,1 unit tertahan dan tidak bisa disewakan | −5,4 jt |
| Sesudah (tiket servis, peringatan jika lebih dari 7 hari) | 13 × 7 ÷ 30 = 3 unit tertahan, jadi 6 unit kembali disewakan | 0 |
| Untung | 6 unit × Rp900 rb sewa per bulan | +5,4 jt |

## 2. Rekap manual oleh admin

| | Hitungan | Rp/bulan |
|---|---|---:|
| Sebelum | 3 admin × 2,5 jam per hari = setara 1 admin penuh (UMP DKI 2026 ditambah BPJS) | −6,5 jt |
| Sesudah (scan QR, laporan otomatis) | Waktu rekap turun 70% | −2 jt |
| Untung | | +4,5 jt\* |

\* Angka ini baru jadi uang kalau admin dipindah ke pekerjaan yang menghasilkan, misalnya mengurus penjualan. Karena itu angka ini tidak ikut di total.

## 3. Unit dibawa kabur

| | Hitungan | Rp/bulan |
|---|---|---:|
| Sebelum | Dalam setahun hilang 2 MacBook Air (Rp34 jt) dan 1 printer (Rp2 jt), dibagi 12 bulan | −3 jt |
| Sesudah (verifikasi KTP dan selfie, deposit) | Kasus turun 80% | −0,6 jt |
| Untung | | +2,4 jt |

## 4. Tagihan bocor

| Bagian | Sebelum | Sesudah | Untung |
|---|---|---|---:|
| Denda telat | 50 kasus × 2 hari × Rp50 rb = Rp5 jt, yang tertagih hanya separuh, jadi bocor 2,5 jt | Denda dihitung otomatis, 70% dari yang bocor jadi tertagih | +1,75 jt |
| Kerusakan oleh penyewa | 2 kasus × Rp750 rb = Rp1,5 jt, yang tertagih hanya ⅓, jadi bocor 1 jt | 3 foto wajib saat serah terima jadi bukti, 70% tertagih | +0,7 jt |
| Kelebihan cetak printer | 30 printer × 500 lembar × Rp300 = Rp4,5 jt, yang tertagih hanya ⅓, jadi bocor 3 jt | Meteran dicatat tiap bulan, 70% tertagih | +2,1 jt |
| Total | −6,5 jt | −1,95 jt | +4,55 jt |

## 5. Tidak ada jejak perubahan data

| | Hitungan | Rp/bulan |
|---|---|---:|
| Sebelum | Salah input dan kecurangan kecil dianggap 1% omzet. Laporan ACFE 2026 mencatat rata-rata 5% | −1,85 jt |
| Sesudah (log aktivitas, persetujuan pemilik) | Kerugian turun 70% | −0,55 jt |
| Untung | | +1,3 jt |

## 6. Unit merugi tetap dipertahankan

| | Hitungan | Rp/bulan |
|---|---|---:|
| Sebelum | 10 unit masing-masing rugi Rp0,8 jt per tahun, dibagi 12 bulan | −0,7 jt |
| Sesudah (rapor laba per unit) | Ke-10 unit itu dijual | 0 |
| Untung | | +0,7 jt |

---

## Total per bulan

| | Rp/bulan |
|---|---:|
| Kerugian sebelum web app | −23,95 jt |
| Kerugian sesudah web app | −5,1 jt |
| Selisih | +18,85 jt |
| Waktu admin yang terbebas, tidak dihitung sebagai uang | −4,5 jt |
| Uang yang benar-benar didapat | +14,35 jt |
| Biaya operasional web app | −3 jt |
| **Untung bersih** | **+11,35 jt** |

Biaya pembuatan Rp85 jt kembali dalam sekitar 7,5 bulan. Setelah itu untung bersihnya sekitar Rp136 jt per tahun.

## Yang perlu dicek ke pemilik bisnis

1. Berapa unit masuk servis per bulan, dan berapa hari rata-rata?
2. Berapa jam per hari admin habis untuk rekap dan mencari data?
3. Berapa unit hilang atau tidak kembali dalam setahun, dan berapa nilainya?
4. Berapa persen penyewa telat, dan berapa denda yang benar-benar tertagih?
5. Berapa kuota dan tarif kelebihan cetak printer B2B, dan apakah meterannya dicatat tiap bulan?

Angka total di atas dihitung dengan `scripts/simulate.py examples/laptopku-rental.json`.

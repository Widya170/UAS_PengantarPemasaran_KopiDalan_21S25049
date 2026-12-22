# ☕ Kopi Arabika Sumatera Utara dalam Format *Drip Bag* untuk Konsumen Urban Muda Indonesia

**Proyek UAS Pengantar Pemasaran (21S2103) · S-1 Manajemen Rekayasa · TA 2026/2027**
**Widya W Ambarita · NIM 21S25049**

Proyek individu yang mengintegrasikan empat tahap pemasaran, yaitu *market intelligence*, *consumer insights* & STP, strategi & bauran pemasaran, serta analitik digital, peramalan permintaan, dan keselarasan operasi. Proyek ini menilai apakah kopi arabika Sumatera Utara (wilayah Toba–Humbang Hasundutan) dalam kemasan *drip bag* layak dipasarkan kepada konsumen urban muda Indonesia pada 2027.

> **Keputusan akhir: LANJUTKAN DENGAN DIPERSEMPIT.** Produk masuk lewat pilot *lean* berbiaya tetap rendah, dengan gerbang keputusan di bulan ke-6 dan ke-12 serta memo pengendalian berbasis pemicu.

---

## 📌 Ringkasan proyek

| Aspek | Keterangan |
|---|---|
| Jalur utama | **(B) Produk manufaktur *tangible*** — bauran 4P |
| Produk | Kopi sangrai bubuk arabika Sumut, 10 kantong × 10 g per kotak (nama kerja fiktif: **“Kopi Dalan”**) |
| Pembanding terbatas | Kategori substitusi: kopi sachet, kopi siap minum (RTD), kedai kopi |
| Wilayah | Indonesia; fokus awal Sumatera Utara dan Jabodetabek melalui e-commerce |
| Periode data | 2019–2026 (sebagian prakiraan 2026/27); simulasi Januari–Desember 2027 |
| Jenis data | Data sekunder saja: 12 sumber kredibel + 14 artikel jurnal *peer-reviewed* (11 terbit 2020–2026) |

---

## 🔎 Temuan per tahap

### Tahap 1 — Market Intelligence
- **Permintaan melandai.** Konsumsi kopi domestik tumbuh ±4,7% per tahun (2016/17–2024/25), lalu hanya ±0,2% per tahun sampai 2026/27 (USDA FAS). Peluangnya adalah merebut pangsa, bukan menunggu pasar membesar.
- **Biaya volatil.** Harga arabika internasional naik ±50% pada 2025 (255 → 383 US¢/lb).
- **Kanal digital siap.** Penetrasi internet 80,66% (APJII 2025); GMV e-commerce Indonesia US$71 miliar (+14,5%).
- Dilengkapi 8 indikator pasar, PESTLE, lingkungan mikro, Five Forces, dan matriks 8 sinyal peluang–ancaman.

### Tahap 2 — Consumer Insights & STP
- Desain riset sekunder campuran dengan peta sistem informasi pemasaran, matriks bukti perilaku konsumen, *customer decision journey*, dan tiga teori pembelajaran.
- **Target prioritas: Segmen A, pekerja muda urban usia 24–35 tahun** (skor tertimbang 4,20 dari 5).
- Positioning: kopi seduh berkualitas tanpa alat dalam ±3 menit, dengan asal wilayah dan tanggal sangrai tercetak.

### Tahap 3 — Strategi & Bauran 4P
- Spesifikasi produk mengacu pada SNI 8964:2021, serta strategi kanal, IMC (SOSTAC + AIDA), dan tiga aset komunikasi.
- **Harga Rp79.000 per kotak (±Rp7.900 per cangkir).** Margin kontribusi Rp28.320 (35,8%).
- **BEP ±510 kotak/bulan** (±230 kotak dalam mode pilot *lean*).

### Tahap 4 — Analitik, Peramalan & Operasi
- 14 KPI lengkap dengan rumus, pembilang, penyebut, satuan, periode, ambang, dan tindakan.
- **Uji A/B (simulasi):** CVR 2,2% vs 2,7%, p = 0,106 → belum signifikan; dibutuhkan ±15.006 kunjungan per varian.
- **Skenario 2027 (simulasi):** Rendah 1.384 · Dasar 5.854 (BEP stabil sejak Oktober) · Tinggi 18.251 kotak.
- Kapasitas lini kemas 3.168 kotak/bulan; *safety stock* 91 kotak; *reorder point* 529 kotak.

---

## 📁 Isi repository

| Berkas | Isi |
|---|---|
| `Laporan Proyek_UAS_...21S25049.pdf` | Laporan lengkap empat tahap: tabel, visual, perhitungan, kesimpulan, risiko, keterbatasan, daftar pustaka APA 7 |
| `Dashboard_Workbook_UAS_...21S25049.xlsx` | Dashboard dan workbook: sumber, indikator, definisi & rumus KPI, asumsi, harga & BEP, skenario, kapasitas & persediaan, uji A/B, segmentasi, register risiko |
| `PPT_UAS_...21S25049.pptx` | Slide presentasi untuk video demonstrasi |
| `kode_analisis_kopi_dalan.py` | Kode analisis yang menghitung ulang semua angka utama proyek |
| Naskah video (`.docx`) | Naskah demonstrasi 40–50 menit |
| Draft LinkedIn (`.docx`) | Draft unggahan LinkedIn (privat sampai disetujui dosen) |

Tiga aset komunikasi (artikel edukatif, naskah video ±60 detik, dan email penawaran B2B) ada di **Lampiran A** laporan. Memo pengendalian satu halaman ada di **Bab 5.5** laporan.

---

## ▶️ Cara menjalankan kode

Kode hanya memakai pustaka bawaan Python, jadi tidak perlu install apa pun.

```bash
python kode_analisis_kopi_dalan.py
```

Kode akan mencetak hasil keempat tahap: indikator pasar dan perhitungan turunannya, skor segmentasi, struktur biaya dan BEP beserta sensitivitasnya, skenario permintaan 2027, kapasitas dan persediaan, serta uji A/B.

## 📊 Cara membaca dashboard

- Teks **biru** = input/asumsi yang boleh diubah.
- Teks **hitam** = rumus.
- Teks **hijau** = tautan antar-sheet.
- Sel **kuning** = asumsi kunci yang paling sensitif.

Ubah input di sheet *Asumsi* atau *Harga_BEP*, maka BEP, skenario, utilisasi, dan grafik di sheet *Dashboard* ikut berubah otomatis.

---

## 📚 Sumber data utama

BPS (Statistik Kopi Indonesia, Sensus Penduduk 2020, inflasi), USDA Foreign Agricultural Service (GAIN Coffee Annual & Semi-annual), IMF Primary Commodity Prices melalui FRED, World Bank Pink Sheet, Bank Indonesia, APJII, Google–Temasek–Bain *e-Conomy SEA 2025*, BSN (SNI 8964:2021), dan regulasi jaminan produk halal (PP 42/2024 beserta perubahannya). Daftar lengkap, termasuk 14 jurnal ber-DOI, ada di daftar pustaka laporan.

## ⚠️ Keterbatasan & integritas

- Tidak ada data primer (survei, wawancara, observasi, atau uji konsumen), sesuai ketentuan tugas.
- Setiap angka diberi label: **observasi**, **proksi**, **estimasi**, **asumsi**, atau **simulasi**.
- Angka permintaan dan uji A/B adalah **simulasi**, bukan hasil penjualan atau kampanye nyata.
- Biaya, WTP, CTR, CVR, dan retensi adalah **asumsi** yang perlu divalidasi sebelum keputusan investasi.
- Nama pesaing dan platform disamarkan; nama produk bersifat fiktif; tidak ada data pribadi.
- Seluruh visual dibuat dari data dengan kode, tanpa gambar buatan AI.
- Proyek ini adalah karya akademik individual dan tidak mewakili posisi resmi institusi mana pun.

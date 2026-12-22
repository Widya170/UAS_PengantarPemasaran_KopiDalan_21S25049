"""
KODE ANALISIS — UAS Proyek Pemasaran (21S2103)
Kopi Arabika Sumatera Utara format Drip Bag ("Kopi Dalan", nama kerja fiktif)
Widya W Ambarita · NIM 21S25049

Hanya memakai pustaka bawaan Python (math, random) — tanpa install apa pun.
Jalankan:  python kode_analisis_kopi_dalan.py

Label data:
  OBSERVASI = angka sekunder bersumber (lihat daftar pustaka laporan)
  ASUMSI    = penilaian penulis, wajib divalidasi
  SIMULASI  = keluaran model, BUKAN hasil penjualan/kampanye nyata
"""
import math
import random

def rp(x):
    return "Rp" + f"{x:,.0f}".replace(",", ".")

def garis(judul):
    print("\n" + "=" * 72 + f"\n{judul}\n" + "=" * 72)

# ----------------------------------------------------------------------
# 1. INDIKATOR PASAR (OBSERVASI) + PERHITUNGAN TURUNAN (ESTIMASI)
# ----------------------------------------------------------------------
harga_arabika = {2019: 130.56, 2020: 150.83, 2021: 204.69, 2022: 255.47,
                 2023: 205.96, 2024: 255.44, 2025: 383.10}      # US¢/lb, IMF via FRED
konsumsi = {"2016/17": 3.32, "2024/25": 4.80, "2025/26": 4.81,
            "2026/27f": 4.82}                                    # juta karung 60 kg, USDA FAS
populasi_2025 = 284_440_000                                      # APJII 2025
kurs_akhir_2025 = 16_675                                         # Rp/US$, Bank Indonesia
gmv_ecommerce = {2024: 62, 2025: 71}                             # US$ miliar, e-Conomy SEA 2025

def tahap1():
    garis("TAHAP 1 — INDIKATOR PASAR & PERHITUNGAN TURUNAN")
    naik_2025 = harga_arabika[2025] / harga_arabika[2024] - 1
    cagr_harga = (harga_arabika[2025] / harga_arabika[2019]) ** (1 / 6) - 1
    cagr_kons = (konsumsi["2024/25"] / konsumsi["2016/17"]) ** (1 / 8) - 1
    tumbuh_baru = (konsumsi["2026/27f"] / konsumsi["2024/25"]) ** (1 / 2) - 1
    per_kapita = konsumsi["2024/25"] * 1e6 * 60 / populasi_2025
    paritas = harga_arabika[2025] / 100 * 2.20462 * kurs_akhir_2025
    gmv = gmv_ecommerce[2025] / gmv_ecommerce[2024] - 1
    print(f"Kenaikan harga arabika 2024→2025          : {naik_2025:6.1%}")
    print(f"CAGR harga arabika 2019→2025              : {cagr_harga:6.1%}")
    print(f"CAGR konsumsi domestik 2016/17→2024/25    : {cagr_kons:6.1%} per tahun")
    print(f"Pertumbuhan konsumsi 2024/25→2026/27f     : {tumbuh_baru:6.1%} per tahun (melandai)")
    print(f"Konsumsi per kapita (setara green bean)   : {per_kapita:6.2f} kg/tahun")
    print(f"Paritas harga arabika internasional 2025  : {rp(paritas)}/kg")
    print(f"Pertumbuhan GMV e-commerce 2025           : {gmv:6.1%}")

# ----------------------------------------------------------------------
# 2. SEGMENTASI (ASUMSI berbasis bukti, bobot transparan)
# ----------------------------------------------------------------------
BOBOT = {"ukuran": .25, "pertumbuhan": .15, "wtp_margin": .20,
         "jangkauan_digital": .15, "kecocokan": .15, "pesaing_inv": .10}
SEGMEN = {
    "A Pekerja muda praktis-kualitas (24-35)":     [4, 4, 4, 5, 5, 3],
    "B Mahasiswa/Gen Z hemat-eksploratif (18-23)": [5, 4, 2, 5, 3, 2],
    "C Hobiis kopi origin (25-40, punya alat)":    [2, 3, 5, 4, 2, 2],
    "D Pemberi hadiah & wisatawan Toba":           [3, 3, 4, 3, 4, 4],
}

def tahap2():
    garis("TAHAP 2 — SKOR DAYA TARIK SEGMEN (maks 5)")
    skor = {k: sum(w * s for w, s in zip(BOBOT.values(), v)) for k, v in SEGMEN.items()}
    for k, v in sorted(skor.items(), key=lambda x: -x[1]):
        print(f"{k:46s} {v:4.2f}")
    print("Target prioritas:", max(skor, key=skor.get))

# ----------------------------------------------------------------------
# 3. HARGA, BIAYA, BEP (ASUMSI biaya)
# ----------------------------------------------------------------------
A = dict(green_bean=150_000, susut_sangrai=0.16, susut_giling=0.02, gram=10, kantong=10,
         kemasan_kantong=1_000, kotak=4_000, tk_variabel=2_000, jasa_sangrai=25_000,
         harga=79_000, fee=0.12, promo=0.05)
BIAYA_TETAP = dict(tenaga_kerja=6_000_000, sewa=1_500_000, utilitas=700_000,
                   amortisasi_alat=1_250_000, sertifikasi_uji=500_000,
                   konten_tools=1_500_000, pemasaran_tetap=3_000_000)
BT = sum(BIAYA_TETAP.values())
BT_LEAN = 6_500_000

def unit(gb=None, harga=None):
    gb = gb or A["green_bean"]; harga = harga or A["harga"]
    kg = A["gram"] * A["kantong"] / 1000 / (1 - A["susut_sangrai"]) * (1 + A["susut_giling"])
    vc1 = kg * gb + kg * A["jasa_sangrai"] + A["kemasan_kantong"] * A["kantong"] + A["kotak"] + A["tk_variabel"]
    vc2 = harga * (A["fee"] + A["promo"])
    cm = harga - vc1 - vc2
    return dict(kg=kg, kopi=kg * gb, sangrai=kg * A["jasa_sangrai"], vc=vc1 + vc2, vc2=vc2, cm=cm, bep=BT / cm)

def tahap3():
    garis("TAHAP 3 — STRUKTUR BIAYA & BEP (per kotak isi 10)")
    u = unit()
    print(f"Green bean per kotak      : {u['kg']:.4f} kg")
    print(f"Biaya kopi                : {rp(u['kopi'])}")
    print(f"Jasa sangrai              : {rp(u['sangrai'])}")
    print(f"Fee kanal + promo (17%)   : {rp(u['vc2'])}")
    print(f"Total biaya variabel (VC) : {rp(u['vc'])}")
    print(f"Harga jual                : {rp(A['harga'])}  (±{rp(A['harga']/10)}/cangkir)")
    print(f"Margin kontribusi (CM)    : {rp(u['cm'])}  ({u['cm']/A['harga']:.1%})")
    print(f"Biaya tetap per bulan     : {rp(BT)}")
    print(f"BEP                       : {u['bep']:.0f} kotak/bulan  = {rp(u['bep']*A['harga'])}")
    print(f"BEP mode pilot lean       : {BT_LEAN/u['cm']:.0f} kotak/bulan")
    print("\nSensitivitas BEP terhadap harga green bean:")
    for g in (105_000, 120_000, 150_000, 180_000, 195_000):
        print(f"  {rp(g):>11}/kg → BEP {unit(gb=g)['bep']:5.0f} kotak")
    print("Sensitivitas BEP terhadap harga jual:")
    for h in (69_000, 79_000, 89_000):
        print(f"  {rp(h):>11}    → BEP {unit(harga=h)['bep']:5.0f} kotak")
    return u

# ----------------------------------------------------------------------
# 4. SKENARIO PERMINTAAN 2027 (SIMULASI), KAPASITAS, PERSEDIAAN, A/B
# ----------------------------------------------------------------------
BULAN = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]
SKENARIO = {
    "Rendah": dict(imp0=150_000, g=0.06, ctr=0.010, cvr=0.020, bpo=1.3, ret=0.15, off=20, b2b=0.5),
    "Dasar":  dict(imp0=250_000, g=0.10, ctr=0.015, cvr=0.030, bpo=1.5, ret=0.25, off=40, b2b=1.0),
    "Tinggi": dict(imp0=350_000, g=0.12, ctr=0.020, cvr=0.040, bpo=1.7, ret=0.35, off=60, b2b=1.5),
}
B2B_BASIS = {2: 250, 10: 300, 11: 300}   # Mar (Lebaran), Nov, Des — kotak hampers (ASUMSI)

def permintaan(p):
    hasil, aktif = [], 0
    for i in range(12):
        baru = p["imp0"] * (1 + p["g"]) ** i * p["ctr"] * p["cvr"]
        ulang = aktif * p["ret"]
        total = (baru + ulang) * p["bpo"] + (p["off"] if i >= 2 else 0) + B2B_BASIS.get(i, 0) * p["b2b"]
        hasil.append(total)
        aktif = baru + ulang
    return hasil

def tahap4(u):
    garis("TAHAP 4a — SKENARIO PERMINTAAN 2027 (SIMULASI, kotak/bulan)")
    print("Skenario " + " ".join(f"{b:>5}" for b in BULAN) + "   Total   Laba 2027")
    D = {}
    for k, p in SKENARIO.items():
        d = permintaan(p); D[k] = d
        laba = sum(x * u["cm"] - BT for x in d)
        print(f"{k:8s} " + " ".join(f"{x:5.0f}" for x in d) + f" {sum(d):7.0f}  {rp(laba)}")
        stabil = next((BULAN[i] for i in range(12) if all(d[j] >= u["bep"] for j in range(i, 12))), "tidak tercapai")
        print(f"         BEP berkelanjutan sejak: {stabil}")

    garis("TAHAP 4b — KAPASITAS & PERSEDIAAN")
    kapasitas = 2 * 120 * 6 * 22 / 10
    d_harian = D["Dasar"][11] / 22
    sigma = 0.4 * d_harian
    z = 1.645; lt = 10
    ss = z * sigma * math.sqrt(lt)
    rop = d_harian * lt + ss
    print(f"Kapasitas lini kemas      : {kapasitas:,.0f} kotak/bulan".replace(",", "."))
    print(f"Utilisasi Des — Dasar     : {D['Dasar'][11]/kapasitas:.1%}")
    print(f"Utilisasi Des — Tinggi    : {D['Tinggi'][11]/kapasitas:.1%}")
    print(f"Permintaan harian (Des)   : {d_harian:.1f} kotak")
    print(f"Safety stock = z·σ·√LT    : {ss:.0f} kotak")
    print(f"Reorder point = d·LT + SS : {rop:.0f} kotak")

    garis("TAHAP 4c — UJI A/B DUA PESAN (SIMULASI, bukan kampanye nyata)")
    nA = nB = 5000; xA, xB = 110, 135
    pA, pB = xA / nA, xB / nB; pp = (xA + xB) / (nA + nB)
    se = math.sqrt(pp * (1 - pp) * (1 / nA + 1 / nB))
    zstat = (pB - pA) / se
    pval = 2 * (1 - 0.5 * (1 + math.erf(abs(zstat) / math.sqrt(2))))
    za, zb = 1.959964, 0.841621; pbar = (pA + pB) / 2
    n_butuh = ((za * math.sqrt(2 * pbar * (1 - pbar)) + zb * math.sqrt(pA * (1 - pA) + pB * (1 - pB))) ** 2) / (pB - pA) ** 2
    print("H0: CVR_A = CVR_B ; alfa = 5% dua sisi")
    print(f"CVR A (asal-usul Toba)    : {pA:.1%}")
    print(f"CVR B (praktis 3 menit)   : {pB:.1%}   lift {(pB-pA)/pA:+.1%}")
    print(f"z = {zstat:.2f} ; p-value = {pval:.3f} → "
          + ("tolak H0" if pval < 0.05 else "gagal tolak H0 (belum signifikan)"))
    print(f"n per varian untuk daya uji 80%: {n_butuh:,.0f}".replace(",", "."))
    # Monte Carlo daya uji pada n = 5.000 (pendekatan normal untuk binomial)
    rng = random.Random(21025049); sims = 4000; sig = 0
    for _ in range(sims):
        a = round(rng.gauss(nA * 0.022, math.sqrt(nA * 0.022 * 0.978)))
        b = round(rng.gauss(nB * 0.027, math.sqrt(nB * 0.027 * 0.973)))
        q = (a + b) / (nA + nB); s = math.sqrt(q * (1 - q) * 2 / nA)
        sig += abs((b / nB - a / nA) / s) > 1.96
    print(f"Daya uji Monte Carlo pada n = 5.000: ±{sig/sims:.0%}")

if __name__ == "__main__":
    print("ANALISIS PROYEK KOPI DALAN — Widya W Ambarita (21S25049)")
    tahap1(); tahap2(); u = tahap3(); tahap4(u)
    print("\nCatatan: angka permintaan & A/B adalah SIMULASI; biaya adalah ASUMSI.")

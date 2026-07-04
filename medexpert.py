# ============================================================
# BASIS PENGETAHUAN & MESIN INFERENSI FORWARD CHAINING
# Sistem Pakar Diagnosa Penyakit Ringan
# Kelompok MEDEXPERT - Kelas IK24_BC (Gabungan)
# ============================================================

# ── 1. DAFTAR GEJALA ─────────────────────────────────────────
DAFTAR_GEJALA = {
    "G01": "Demam (suhu tubuh tinggi)",
    "G02": "Batuk",
    "G03": "Pilek / hidung tersumbat",
    "G04": "Nyeri otot / pegal-pegal",
    "G05": "Sakit kepala",
    "G06": "Bersin-bersin",
    "G07": "Tenggorokan sakit",
    "G08": "Mual",
    "G09": "Nyeri / kram perut",
    "G10": "Kembung",
    "G11": "Nafsu makan turun",
    "G12": "Diare (BAB cair > 3x/hari)",
    "G13": "Nyeri sendi",
    "G14": "Bintik merah / ruam pada kulit",
    "G15": "Gatal-gatal pada kulit",
    "G16": "Kulit kering / bersisik",
    "G17": "Mata merah / berair",
    "G18": "Lemas / kelelahan berlebihan",
    "G19": "Pusing / vertigo",
    "G20": "Nyeri di belakang mata",
}

# ── 2. BASIS PENGETAHUAN (Aturan IF-THEN) ────────────────────
BASIS_ATURAN = {
    "R01": {"premis": ["G01", "G02", "G03", "G04"], "konklusi": "Influenza (Flu)"},
    "R02": {"premis": ["G01", "G04", "G05", "G18"], "konklusi": "Influenza (Flu)"},
    "R03": {"premis": ["G02", "G03", "G06", "G07"], "konklusi": "Influenza (Flu)"},
    "R04": {"premis": ["G01", "G05", "G13", "G20"], "konklusi": "Demam Berdarah Dengue (Ringan)"},
    "R05": {"premis": ["G01", "G08", "G13", "G14"], "konklusi": "Demam Berdarah Dengue (Ringan)"},
    "R06": {"premis": ["G01", "G18", "G14", "G20"], "konklusi": "Demam Berdarah Dengue (Ringan)"},
    "R07": {"premis": ["G08", "G09", "G10", "G11"], "konklusi": "Maag / Gastritis"},
    "R08": {"premis": ["G09", "G10", "G19"], "konklusi": "Maag / Gastritis"},
    "R09": {"premis": ["G08", "G11", "G09"], "konklusi": "Maag / Gastritis"},
    "R10": {"premis": ["G12", "G09", "G08"], "konklusi": "Diare / Gastroenteritis"},
    "R11": {"premis": ["G12", "G01", "G18"], "konklusi": "Diare / Gastroenteritis"},
    "R12": {"premis": ["G12", "G09", "G10"], "konklusi": "Diare / Gastroenteritis"},
    "R13": {"premis": ["G15", "G14", "G16"], "konklusi": "Alergi Kulit"},
    "R14": {"premis": ["G15", "G17", "G03"], "konklusi": "Alergi Kulit"},
    "R15": {"premis": ["G15", "G14", "G17"], "konklusi": "Alergi Kulit"},
}

# ── 3. INFORMASI PENYAKIT ─────────────────────────────────────
INFO_PENYAKIT = {
    "Influenza (Flu)": {
        "deskripsi": "Influenza adalah infeksi virus akut pada saluran pernapasan yang "
                      "ditandai dengan demam, batuk, pilek, dan nyeri otot. Penularannya "
                      "terjadi melalui droplet saat batuk atau bersin.",
        "penanganan": [
            "Istirahat total minimal 2-3 hari",
            "Minum air putih minimal 8 gelas per hari",
            "Konsumsi obat penurun panas sesuai anjuran (parasetamol)",
            "Jaga asupan makanan bergizi untuk menjaga daya tahan tubuh",
        ],
        "perlu_dokter": False,
        "catatan": "Segera ke dokter jika demam > 39°C lebih dari 3 hari atau sesak napas.",
    },
    "Demam Berdarah Dengue (Ringan)": {
        "deskripsi": "Demam Berdarah Dengue (DBD) disebabkan oleh virus Dengue yang "
                      "ditularkan melalui gigitan nyamuk Aedes aegypti, ditandai dengan "
                      "demam tinggi mendadak, nyeri sendi, dan bintik merah pada kulit.",
        "penanganan": [
            "WAJIB periksa ke dokter atau puskesmas sesegera mungkin",
            "Perbanyak minum air putih untuk mencegah dehidrasi",
            "Pantau suhu tubuh dan tanda-tanda pendarahan secara berkala",
        ],
        "perlu_dokter": True,
        "catatan": "SEGERA ke IGD jika muncul pendarahan, nyeri perut hebat, atau muntah terus-menerus.",
    },
    "Maag / Gastritis": {
        "deskripsi": "Maag atau gastritis adalah peradangan pada dinding lambung yang "
                      "dapat disebabkan oleh pola makan tidak teratur, stres, atau infeksi "
                      "bakteri H. pylori.",
        "penanganan": [
            "Makan dengan porsi kecil namun sering",
            "Hindari makanan pedas, asam, dan berlemak",
            "Kelola stres dan hindari begadang",
        ],
        "perlu_dokter": False,
        "catatan": "Ke dokter jika nyeri tidak membaik dalam 3 hari atau disertai muntah darah.",
    },
    "Diare / Gastroenteritis": {
        "deskripsi": "Diare adalah kondisi BAB cair lebih dari 3 kali sehari, umumnya "
                      "disebabkan oleh infeksi virus, bakteri, atau makanan yang tidak "
                      "higienis.",
        "penanganan": [
            "Minum oralit atau larutan gula-garam",
            "Konsumsi makanan lunak yang mudah dicerna",
            "Jaga kebersihan makanan dan minuman",
        ],
        "perlu_dokter": False,
        "catatan": "Segera ke dokter jika diare > 2 hari, disertai darah, atau tanda dehidrasi berat.",
    },
    "Alergi Kulit": {
        "deskripsi": "Alergi kulit adalah reaksi sistem imun terhadap zat asing (alergen) "
                      "yang ditandai dengan gatal, ruam, dan kemerahan pada kulit.",
        "penanganan": [
            "Identifikasi dan hindari alergen penyebab",
            "Gunakan losion atau salep antigatal sesuai anjuran",
            "Hindari menggaruk area kulit yang gatal",
        ],
        "perlu_dokter": False,
        "catatan": "Ke dokter jika ruam menyebar luas atau disertai sesak napas (reaksi alergi berat).",
    },
}


# ── 4. MESIN INFERENSI FORWARD CHAINING ──────────────────────
def jalankan_forward_chaining(gejala_user: list) -> list:
    working_memory = set(gejala_user)
    hasil = []
    aturan_aktif = set()
    berubah = True

    while berubah:
        berubah = False
        for kode, aturan in BASIS_ATURAN.items():
            if kode in aturan_aktif:
                continue
            premis = set(aturan["premis"])
            premis_cocok = premis & working_memory
            if premis.issubset(working_memory):
                aturan_aktif.add(kode)
                working_memory.add(aturan["konklusi"])
                berubah = True
                hasil.append({
                    "aturan": kode,
                    "konklusi": aturan["konklusi"],
                    "premis_cocok": list(premis_cocok),
                    "skor": 1.0,
                    "status": "TERDIAGNOSA",
                })

    for kode, aturan in BASIS_ATURAN.items():
        if kode in aturan_aktif:
            continue
        premis_cocok = set(aturan["premis"]) & working_memory
        skor = len(premis_cocok) / len(aturan["premis"])
        if skor >= 0.5:
            hasil.append({
                "aturan": kode,
                "konklusi": aturan["konklusi"],
                "premis_cocok": list(premis_cocok),
                "skor": round(skor, 2),
                "status": "KEMUNGKINAN",
            })

    hasil.sort(key=lambda x: (x["status"] == "TERDIAGNOSA", x["skor"]), reverse=True)

    unik = []
    seen = set()
    for item in hasil:
        if item["konklusi"] not in seen:
            seen.add(item["konklusi"])
            unik.append(item)
    return unik


# ── 5. FUNGSI UTAMA (MAIN) ───────────────────────────────────
def main():
    print("=" * 50)
    print("SISTEM PAKAR DIAGNOSA PENYAKIT RINGAN")
    print("=" * 50)
    print("\nDaftar gejala yang tersedia:")
    for kode, deskripsi in DAFTAR_GEJALA.items():
        print(f"  {kode} : {deskripsi}")

    gejala_input = input("\nMasukkan kode gejala (pisahkan dengan spasi): ")
    gejala_user = [g.strip().upper() for g in gejala_input.split() if g.strip().upper() in DAFTAR_GEJALA]

    if not gejala_user:
        print("\nTidak ada gejala valid yang dimasukkan. Program berhenti.")
        return

    hasil = jalankan_forward_chaining(gejala_user)

    print("\n" + "=" * 50)
    print("HASIL DIAGNOSA")
    print("=" * 50)

    if not hasil:
        print("\nTidak ada penyakit yang cocok dengan gejala yang Anda masukkan.")
        print("Coba tambahkan gejala lain atau periksa kembali gejala Anda.")
    else:
        for h in hasil:
            print(f"\n▶ {h['konklusi']} [{h['status']}] (skor: {h['skor']})")
            if h['status'] == "TERDIAGNOSA":
                print("  ✅ Kemungkinan besar Anda mengalami penyakit ini.")
            else:
                print("  ⚠️ Kemungkinan, tetapi perlu gejala tambahan untuk kepastian.")

            if h['konklusi'] in INFO_PENYAKIT:
                info = INFO_PENYAKIT[h['konklusi']]
                print(f"\n  📖 Deskripsi: {info['deskripsi'][:150]}...")
                print("  🏥 Penanganan awal:")
                for tindakan in info['penanganan'][:2]:
                    print(f"     - {tindakan}")
                if info['perlu_dokter']:
                    print("  ⚠️ SEGERA KONSULTASI KE DOKTER!")
                print(f"  📝 Catatan: {info['catatan']}")
            print("-" * 40)


if __name__ == "__main__":
    main()

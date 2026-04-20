from typing import Dict, List

GEJALA = {
    "G1": "Nafas abnormal",
    "G2": "Suara serak",
    "G3": "Perubahan kulit",
    "G4": "Telinga penuh",
    "G5": "Nyeri bicara/menelan",
    "G6": "Nyeri tenggorokan",
    "G7": "Nyeri leher",
    "G8": "Pendarahan hidung",
    "G9": "Telinga berdenging",
    "G10": "Air liur menetes",
    "G11": "Perubahan suara",
    "G12": "Sakit kepala",
    "G13": "Nyeri pinggir hidung",
    "G14": "Serangan vertigo",
    "G15": "Getah bening membesar",
    "G16": "Leher bengkak",
    "G17": "Hidung tersumbat",
    "G18": "Infeksi sinus",
    "G19": "Berat badan turun",
    "G20": "Nyeri telinga",
    "G21": "Selaput lendir merah",
    "G22": "Benjolan di leher",
    "G23": "Tubuh tidak seimbang",
    "G24": "Bola mata bergerak",
    "G25": "Nyeri wajah",
    "G26": "Dahi sakit",
    "G27": "Batuk",
    "G28": "Tumbuh di mulut",
    "G29": "Benjolan di leher",
    "G30": "Nyeri antara mata",
    "G31": "Radang gendang telinga",
    "G32": "Tenggorokan gatal",
    "G33": "Hidung meler",
    "G34": "Tuli",
    "G35": "Mual muntah",
    "G36": "Letih lesu",
    "G37": "Demam",
}

PENYAKIT = [
    {"nama": "Tonsilitis",                  "gejala": ["G37","G12","G5","G27","G6","G21"]},
    {"nama": "Sinusitis Maksilaris",        "gejala": ["G37","G12","G27","G17","G33","G36","G29"]},
    {"nama": "Sinusitis Frontalis",         "gejala": ["G37","G12","G27","G17","G33","G36","G21","G26"]},
    {"nama": "Sinusitis Edmoidalis",        "gejala": ["G37","G12","G27","G17","G33","G36","G21","G30","G13","G26"]},
    {"nama": "Sinusitis Sfenoidalis",       "gejala": ["G37","G12","G27","G17","G33","G36","G29","G7"]},
    {"nama": "Abses Peritonsiler",          "gejala": ["G37","G12","G6","G15","G2","G29","G10"]},
    {"nama": "Faringitis",                  "gejala": ["G37","G5","G6","G7","G15"]},
    {"nama": "Kanker Laring",               "gejala": ["G5","G27","G6","G15","G2","G19","G1"]},
    {"nama": "Deviasi Septum",              "gejala": ["G37","G17","G20","G8","G18","G25"]},
    {"nama": "Laringitis",                  "gejala": ["G37","G5","G15","G16","G32"]},
    {"nama": "Kanker Leher & Kepala",       "gejala": ["G5","G22","G8","G28","G3","G11"]},
    {"nama": "Otitis Media Akut",           "gejala": ["G37","G20","G35","G31"]},
    {"nama": "Contact Ulcers",              "gejala": ["G5","G2"]},
    {"nama": "Abses Parafaringeal",         "gejala": ["G5","G16"]},
    {"nama": "Barotitis Media",             "gejala": ["G12","G20"]},
    {"nama": "Kanker Nasofaring",           "gejala": ["G17","G8"]},
    {"nama": "Kanker Tonsil",               "gejala": ["G6","G29"]},
    {"nama": "Neuronitis Vestibularis",     "gejala": ["G35","G24"]},
    {"nama": "Meniere",                     "gejala": ["G20","G35","G14","G4"]},
    {"nama": "Tumor Syaraf Pendengaran",    "gejala": ["G12","G34","G23"]},
    {"nama": "Kanker Leher Metastatik",     "gejala": ["G29"]},
    {"nama": "Osteosklerosis",              "gejala": ["G34","G9"]},
    {"nama": "Vertigo Postular",            "gejala": ["G24"]},
]

def inferensi(gejala_dipilih: List[str]) -> List[Dict[str, object]]:
    """
    Forward chaining: cocokkan gejala input terhadap setiap rule penyakit.
    Skor = bobot coverage (60%) + bobot precision (40%).
    Hanya kembalikan penyakit dengan minimal 1 gejala cocok.
    """
    if not gejala_dipilih:
        return []

    hasil = []
    for p in PENYAKIT:
        cocok = [g for g in p["gejala"] if g in gejala_dipilih]
        if not cocok:
            continue
        
        coverage  = len(cocok) / len(p["gejala"])
        precision = len(cocok) / len(gejala_dipilih)
        skor = round(coverage * 0.6 + precision * 0.4, 4)
        
        hasil.append({
            "nama":      p["nama"],
            "gejala":    p["gejala"],
            "cocok":     cocok,
            "coverage":  coverage,
            "precision": precision,
            "skor":      skor,
        })

    hasil.sort(key=lambda x: x["skor"], reverse=True)
    return hasil[:5]  # top-5

def tampilkan_gejala():
    print("\n" + "="*60)
    print(" DAFTAR GEJALA THT ".center(60))
    print("="*60)
    
    keys = list(GEJALA.keys())
    half = (len(keys) + 1) // 2
    for i in range(half):
        k1 = keys[i]
        col1 = f"[{k1}] {GEJALA[k1]}"
        
        if i + half < len(keys):
            k2 = keys[i + half]
            col2 = f"[{k2}] {GEJALA[k2]}"
        else:
            col2 = ""
            
        print(f"{col1:<35} {col2}")
    print("="*60)

def main():
    print("="*60)
    print(" SISTEM PAKAR DIAGNOSIS PENYAKIT THT ".center(60))
    print(" Berbasis Forward Chaining ".center(60))
    print("="*60)

    while True:
        tampilkan_gejala()
        
        print("\nPetunjuk: Masukkan kode gejala yang dialami dipisahkan dengan koma.")
        print("Contoh: G1, G5, G12")
        print("Ketik 'Q' atau 'Keluar' untuk menghentikan program.")
        
        input_user = input("\nMasukkan kode gejala: ").strip()
        
        if input_user.lower() in ['q', 'keluar', 'exit', 'quit']:
            print("\nTerima kasih telah menggunakan sistem pakar ini. Semoga sehat selalu!")
            break
            
        if not input_user:
            print("\n[!] Anda belum memasukkan kode gejala.")
            continue
            
        gejala_raw = [g.strip().upper() for g in input_user.split(",")]
        
        gejala_dipilih = []
        gejala_tidak_valid = []
        for g in gejala_raw:
            if g in GEJALA:
                gejala_dipilih.append(g)
            elif g:
                gejala_tidak_valid.append(g)
                
        if gejala_tidak_valid:
            print(f"\n[!] Kode gejala tidak dikenali: {', '.join(gejala_tidak_valid)}")
            print("Silakan coba lagi dengan kode yang benar.")
            continue
            
        if not gejala_dipilih:
            continue

        print("\n" + "-"*60)
        print(f"Gejala yang Anda pilih: {len(gejala_dipilih)} gejala")
        for g in gejala_dipilih:
            print(f" - {g}: {GEJALA[g]}")
            
        print("\nMemproses diagnosis...\n")
        hasil = inferensi(gejala_dipilih)
        
        if not hasil:
            print(">>> Tidak ditemukan penyakit yang sesuai dengan kombinasi gejala ini.")
        else:
            print("=== HASIL DIAGNOSIS TERATAS ===")
            for i, h in enumerate(hasil):
                skor_pct = int(h["skor"] * 100)
                cov_pct = int(h["coverage"] * 100)
                prec_pct = int(h["precision"] * 100)
                
                label = "KEMUNGKINAN UTAMA" if i == 0 else f"ALTERNATIF {i}"
                
                print(f"\n{i+1}. {h['nama']} ({label})")
                print(f"   Skor Kesesuaian : {skor_pct}% (Coverage: {cov_pct}% | Precision: {prec_pct}%)")
                
                gejala_penyakit = [f"{g}" for g in h["gejala"]]
                gejala_cocok_str = [f"{g}" for g in h["cocok"]]
                
                print(f"   Gejala cocok    : {', '.join(gejala_cocok_str)}")
                print(f"   Total gejala yg diharapkan pada penyakit ini: {', '.join(gejala_penyakit)}")
        
        print("\n" + "-"*60)
        lanjut = input("Apakah Anda ingin melakukan diagnosis ulang? (Y/N): ").strip().upper()
        if lanjut != 'Y':
            print("\nTerima kasih telah menggunakan sistem pakar ini. Semoga sehat selalu!")
            break

if __name__ == "__main__":
    import sys
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    
    main()
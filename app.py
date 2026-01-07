from flask import Flask, render_template, request, jsonify
from difflib import SequenceMatcher

app = Flask(__name__)

# ===================== DATASET / INTENTS =====================
intents = [
    {"keywords": ["bansos"], "response": "Info bansos RT: PKH, BPNT, BLT."},
    {"keywords": ["syarat bansos"], "response": "Syarat bansos: KTP, KK, DTKS, surat RT."},
    {"keywords": ["pkh"], "response": "PKH adalah bantuan bersyarat untuk keluarga miskin."},
    {"keywords": ["bpnt"], "response": "BPNT adalah bantuan sembako non-tunai."},
    {"keywords": ["blt"], "response": "BLT adalah bantuan langsung tunai."},

    {"keywords": ["surat"], "response": "Layanan surat tersedia melalui RT."},
    {"keywords": ["syarat surat"], "response": "Syarat surat: KTP dan KK."},
    {"keywords": ["surat domisili"], "response": "Surat domisili: KTP dan KK."},
    {"keywords": ["surat usaha"], "response": "Surat usaha: KTP, KK, tujuan usaha."},
    {"keywords": ["surat nikah"], "response": "Surat nikah: KTP, KK, pengantar RT."},
    {"keywords": ["surat pindah"], "response": "Surat pindah: KTP, KK, alamat tujuan."},
    {"keywords": ["surat kematian"], "response": "Surat kematian: KK almarhum dan KTP pelapor."},
    {"keywords": ["surat kelahiran"], "response": "Surat kelahiran: KK dan KTP orang tua."},
    {"keywords": ["surat kehilangan"], "response": "Surat kehilangan: KTP dan kronologi."},
    {"keywords": ["surat izin"], "response": "Surat izin dibuat melalui RT."},

    {"keywords": ["jadwal"], "response": "Pelayanan RT: Senin–Jumat, 19.00–21.00."},
    {"keywords": ["jam pelayanan"], "response": "Jam pelayanan RT malam hari."},
    {"keywords": ["hari libur"], "response": "Hari libur mengikuti kalender nasional."},

    {"keywords": ["ketua rt"], "response": "Ketua RT: Bapak Ahmad."},
    {"keywords": ["wakil rt"], "response": "Wakil RT: Bapak Budi."},
    {"keywords": ["sekretaris"], "response": "Sekretaris RT: Ibu Sari."},
    {"keywords": ["bendahara"], "response": "Bendahara RT: Ibu Lina."},
    {"keywords": ["rw"], "response": "RT ini berada di RW 05."},

    {"keywords": ["lapor"], "response": "Silakan sampaikan laporan Anda."},
    {"keywords": ["pengaduan"], "response": "Pengaduan akan diteruskan ke pengurus RT."},
    {"keywords": ["keamanan"], "response": "Masalah keamanan segera lapor RT."},
    {"keywords": ["keributan"], "response": "Keributan warga akan ditangani RT."},
    {"keywords": ["sampah"], "response": "Masalah sampah lapor ke petugas kebersihan."},
    {"keywords": ["drainase"], "response": "Masalah drainase dicatat RT."},
    {"keywords": ["lampu"], "response": "Lampu jalan mati akan dilaporkan."},
    {"keywords": ["banjir"], "response": "Banjir segera lapor RT."},
    {"keywords": ["kebakaran"], "response": "Darurat kebakaran hubungi 113."},

    {"keywords": ["iuran"], "response": "Iuran warga dibayar bulanan."},
    {"keywords": ["iuran sampah"], "response": "Iuran sampah Rp20.000 per bulan."},
    {"keywords": ["iuran keamanan"], "response": "Iuran keamanan Rp15.000 per bulan."},
    {"keywords": ["denda"], "response": "Denda ditetapkan hasil musyawarah warga."},

    {"keywords": ["halo"], "response": "Halo, ada yang bisa dibantu?"},
    {"keywords": ["terima kasih"], "response": "Sama-sama 😊"},
    {"keywords": ["makasih"], "response": "Dengan senang hati 😊"},
    {"keywords": ["help"], "response": "Ketik kata kunci layanan RT."}
]

# ===================== DASHBOARD DATA =====================
total_questions = 0
keyword_stats = {}

# ===================== SIMILARITY FUNCTION =====================
def similarity(a, b):
    return SequenceMatcher(None, a, b).ratio()

# ===================== CHATBOT LOGIC (SIMILARITY BASED) =====================
def get_response(user_input):
    best_score = 0
    best_response = "Maaf, saya belum memahami pertanyaan Anda."

    for intent in intents:
        for keyword in intent["keywords"]:
            score = similarity(user_input, keyword)
            if score > best_score:
                best_score = score
                best_response = intent["response"]

    # threshold kemiripan
    if best_score >= 0.6:
        return best_response
    else:
        return "Maaf, saya belum memahami pertanyaan Anda."

# ===================== ROUTES =====================
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    global total_questions, keyword_stats

    user_text = request.json["message"].lower().strip()
    total_questions += 1
    keyword_stats[user_text] = keyword_stats.get(user_text, 0) + 1

    reply = get_response(user_text)

    top_keyword = "-"
    if keyword_stats:
        top_keyword = max(keyword_stats, key=keyword_stats.get)

    return jsonify({
        "reply": reply,
        "total_questions": total_questions,
        "total_intents": len(intents),
        "top_keyword": top_keyword
    })

# ===================== RUN APP =====================
if __name__ == "__main__":
    app.run(debug=True)

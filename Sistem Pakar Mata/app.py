import streamlit as st
import pandas as pd
from rules import rules
from cf_calculation import diagnosa_penyakit

st.set_page_config(page_title="Sistem Pakar", layout="wide")

# ================= STYLE =================
st.markdown("""
<style>
.header {
    background: linear-gradient(135deg, #3b82f6, #2563eb);
    padding: 20px;
    border-radius: 15px;
    margin-bottom: 25px;
}
.card {
    background: #111827;
    padding: 15px;
    border-radius: 14px;
    margin-bottom: 10px;
}
.result-box {
    background: linear-gradient(135deg, #3b82f6, #2563eb);
    padding: 30px;
    border-radius: 20px;
    text-align: center;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# ================= DATA =================
pilihan = {
    "Tidak Pernah": 0,
    "Jarang": 0.3,
    "Sering": 0.6,
    "Sangat Sering": 1
}

if "page" not in st.session_state:
    st.session_state.page = "form"

# ================= PAGE FORM =================
if st.session_state.page == "form":

    st.markdown("""
    <div class="header" style="
        text-align: center;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
    ">
        <h2 style="margin-bottom:5px;">Sistem Pakar</h2>
        <p style="opacity:0.9;">Diagnosa Penyakit Mata</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Jawab pertanyaan berikut:")

    gejala_input = {}
    semua_gejala = sorted({g for p in rules for g in rules[p]})

    for i, g in enumerate(semua_gejala):
        col1, col2 = st.columns([4,1])

        with col1:
            st.markdown(f"""
            <div class="card">
                <b>{i+1}. {g}</b>
            """, unsafe_allow_html=True)

        with col2:
            val = st.selectbox("", list(pilihan.keys()), key=g)
            st.markdown("</div>", unsafe_allow_html=True)

        gejala_input[g] = pilihan[val]

    if st.button("Analisis Diagnosa"):
        with st.spinner("Menganalisis gejala..."):
            hasil = diagnosa_penyakit(rules, gejala_input)
            st.session_state.hasil = hasil
            st.session_state.input = gejala_input
            st.session_state.page = "result"
            st.rerun()

# ================= PAGE RESULT =================
elif st.session_state.page == "result":

    hasil = st.session_state.hasil
    gejala_input = st.session_state.input

    hasil_sorted = dict(sorted(hasil.items(), key=lambda x: x[1], reverse=True))
    diagnosa = list(hasil_sorted.keys())[0]
    nilai = hasil_sorted[diagnosa]

    # ================= HEADER =================
    st.markdown("""
    <div class="header" style="
        text-align: center;
        display: flex;
        justify-content: center;
        align-items: center;
    ">
        <h2 style="margin:0;">Hasil Diagnosa</h2>
    </div>
    """, unsafe_allow_html=True)

   # ================= DIAGNOSA UTAMA =================
    st.markdown(f"""
    <div style="
        background: linear-gradient(135deg, #4f46e5, #3b82f6);
        padding: 50px;
        border-radius: 22px;
        text-align: center;
        margin: 30px 0;
        color: white;
        box-shadow: 0px 10px 30px rgba(0,0,0,0.3);
    ">
        <h4>DIAGNOSA UTAMA</h4>
        <h1 style="margin:10px 0;">{diagnosa}</h1>
        <h3 style="margin:5px 0;">{nilai*100:.1f}%</h3>
    </div>
    """, unsafe_allow_html=True)
   
    # ================= RINGKASAN =================
    st.markdown("### Ringkasan Hasil")

    for i, (p, v) in enumerate(hasil_sorted.items()):
        label = "🟢 Tinggi" if v > 0.8 else "🟡 Sedang" if v > 0.5 else "🔴 Rendah"
        st.write(f"{i+1}. {p} — {v*100:.1f}% ({label})")

    # ================= BADGE LEVEL =================
    if nilai > 0.8:
        level = "🟢 Tingkat keyakinan sangat tinggi"
    elif nilai > 0.5:
        level = "🟡 Tingkat keyakinan sedang"
    else:
        level = "🔴 Tingkat keyakinan rendah"

    st.info(level)

    # ================= PENJELASAN AWAM =================
    st.markdown("### Apa artinya hasil ini?")

    penjelasan = {
        "Glaukoma": "Glaukoma adalah kondisi yang dapat merusak saraf mata akibat tekanan tinggi dalam mata. Jika tidak ditangani, kondisi ini dapat menyebabkan penurunan penglihatan secara bertahap.",
        "Katarak": "Katarak terjadi ketika lensa mata menjadi keruh sehingga penglihatan menjadi buram atau berkabut.",
        "Konjungtivitis": "Konjungtivitis adalah peradangan pada mata yang menyebabkan mata merah, gatal, dan berair.",
        "Retinopati Diabetik": "Retinopati diabetik adalah komplikasi diabetes yang dapat merusak pembuluh darah pada retina."
    }

    st.write(f"Berdasarkan hasil analisis, kemungkinan terbesar Anda mengalami **{diagnosa}**.")
    st.write(penjelasan.get(diagnosa, ""))

    # ================= GEJALA DOMINAN =================
    kontribusi = {g:v for g,v in gejala_input.items() if v > 0}
    top_gejala = sorted(kontribusi.items(), key=lambda x: x[1], reverse=True)[:3]

    st.markdown("### Gejala yang paling mempengaruhi:")
    for g,_ in top_gejala:
        st.write(f"✔ {g}")

    # ================= REKOMENDASI =================
    st.markdown("### Rekomendasi")

    rekomendasi = {
        "Glaukoma": "Segera konsultasikan ke dokter mata untuk pemeriksaan tekanan bola mata. Penanganan dini sangat penting.",
        "Katarak": "Periksa ke dokter mata. Jika sudah parah, biasanya diperlukan tindakan operasi.",
        "Konjungtivitis": "Jaga kebersihan mata, hindari menyentuh mata, dan gunakan obat tetes sesuai anjuran dokter.",
        "Retinopati Diabetik": "Kontrol kadar gula darah dan rutin periksa ke dokter spesialis mata."
    }

    st.warning(rekomendasi.get(diagnosa, ""))

    # ================= VISUAL =================
    st.markdown("### Diagram Visualisasi")

    import pandas as pd
    df = pd.DataFrame({
        "Penyakit": list(hasil_sorted.keys()),
        "Nilai": list(hasil_sorted.values())
    })
    st.bar_chart(df.set_index("Penyakit"))

    # ================= PROGRESS =================
    st.markdown("### Tingkat Keyakinan")

    for p, v in hasil_sorted.items():
        st.markdown(f"""
        <div style="margin-bottom:10px;">
            <div>{p} — {v*100:.1f}%</div>
            <div style="background:#1f2937; border-radius:10px; height:10px;">
                <div style="width:{v*100}%; background:#3b82f6; height:10px;"></div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    # ================= ACTION =================
    hasil_text = "\n".join([f"{p}: {v*100:.1f}%" for p,v in hasil_sorted.items()])
    st.download_button("📄 Download Hasil", hasil_text)

    if st.button("← Kembali"):
        st.session_state.page = "form"
        st.rerun()


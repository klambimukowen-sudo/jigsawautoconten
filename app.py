import streamlit as st

# --- KONFIGURASI HALAMAN ---
st.set_page_config(page_title="YouTube AI Tool Master Pro", page_icon="📽️", layout="wide")

# --- CSS CUSTOM UNTUK TAMPILAN MODERN ---
st.markdown("""
    <style>
    .main { background-color: #0e1117; color: white; }
    .stCodeBlock { background-color: #1e1e1e !important; border: 1px solid #ff4b4b; }
    .title-box { background: linear-gradient(90deg, #ff4b4b, #ff8181); padding: 20px; border_radius: 15px; text-align: center; color: white; margin-bottom: 25px; }
    .section-header { color: #ff4b4b; font-weight: bold; border-left: 5px solid #ff4b4b; padding-left: 10px; margin-top: 20px; }
    </style>
    """, unsafe_allow_html=True)

st.markdown("<div class='title-box'><h1>📽️ YouTube AI Video Content Master</h1><p>Generate Viral Prompts, SEO, and Physics Splitting Effects</p></div>", unsafe_allow_html=True)

# --- DATA MEREK & WARNA ---
brand_data = {
    "Stihl": "Classic Orange and Light Grey color scheme, professional forestry finish",
    "Husqvarna": "Deep Navy Blue and Bright Orange accents, rugged outdoor texture",
    "Makita": "Teal Blue and Black industrial design, metallic silver blade",
    "Echo": "Vibrant Orange and Black heavy-duty plastic finish",
    "DeWalt": "Signature Yellow and Black construction style",
    "Milwaukee": "Solid Red and Black high-performance look"
}

# --- SIDEBAR: KONTROL KONTEN ---
st.sidebar.header("🛠️ Pengaturan Alat & Objek")
merek = st.sidebar.selectbox("Pilih Merek Gergaji:", list(brand_data.keys()))
objek = st.sidebar.text_input("Objek yang dipotong:", "Batang Kayu Oak")
lokasi = st.sidebar.text_input("Latar Belakang Lokasi:", "Bengkel Kayu Modern")

st.sidebar.header("💥 Efek Fisika (Biar Terbelah)")
efek_potong = st.sidebar.radio("Hasil Potongan:", 
    ["Smooth Cut (Terbelah Rapi)", "Splitting Apart (Terbelah Dua)", "Exploding/Crushing (Hancur)", "Slicing through (Menembus)"])

st.sidebar.header("🎬 YouTube Settings")
tipe_video = st.sidebar.radio("Format Video:", ["YouTube Shorts (9:16)", "YouTube Regular (16:9)"])

# --- LOGIKA PERAKITAN PROMPT (PHYSICS REINFORCEMENT) ---
# Menambahkan kata kunci fisik agar AI tidak hanya "menempel"
physics_keywords = {
    "Smooth Cut (Terbelah Rapi)": f"the blade slices completely through the {objek}, creating a clean separation into two pieces,",
    "Splitting Apart (Terbelah Dua)": f"the {objek} is physically splitting and cracking open as the blade passes through, revealing the inner texture,",
    "Exploding/Crushing (Hancur)": f"the {objek} shatters and explodes into many small fragments upon contact with the blade,",
    "Slicing through (Menembus)": f"the spinning blade goes all the way through the {objek} until it reaches the bottom,"
}

vfx_detail = "hyper-realistic sawdust and debris flying towards the camera, motion blur on the blade, 8k resolution, cinematic lighting, sharp focus on the cutting point."

prompt_final = (
    f"A high-end {tipe_video} video of a miniature {merek} circular saw ({brand_data[merek]}). "
    f"The saw is actively {physics_keywords[efek_potong]} a {objek} located in a {lokasi}. "
    f"{vfx_detail} Extreme macro shot, highly detailed physics, professional camera work."
)

# --- LOGIKA YOUTUBE SEO ---
judul_yt = [
    f"CAN IT CUT? Miniature {merek} vs {objek}! 😱",
    f"Satisfying {merek} Saw Splitting {objek} into Half! (4K ASMR)",
    f"Smallest {merek} Saw in the World vs {objek}",
    f"Extreme Test: Miniature {merek} vs Solid {objek}"
]

hashtags = f"#miniaturetools #satisfying #asmr #{merek.lower()} #craftsmanship #aiart #precision #trend2026 #tools"

# --- TAMPILAN UTAMA (TABS) ---
tab1, tab2 = st.tabs(["🎯 AI Video Prompt", "🚀 YouTube Optimization"])

with tab1:
    st.markdown("<div class='section-header'>Prompt Generator (Copy ke Runway/Luma/Sora)</div>", unsafe_allow_html=True)
    st.code(prompt_final, language="text")
    
    st.warning("💡 **Tips Biar Terbelah:** Jika menggunakan AI Video (seperti Luma atau Kling), gunakan fitur **'End Frame'**. Masukkan foto objek yang SUDAH terbelah dua sebagai frame terakhir agar AI terpaksa membuat gerakan membelah.")

with tab2:
    col_a, col_b = st.columns(2)
    
    with col_a:
        st.markdown("<div class='section-header'>Pilihan Judul (High CTR)</div>", unsafe_allow_html=True)
        for i, judul in enumerate(judul_yt):
            st.write(f"{i+1}. {judul}")
            
    with col_b:
        st.markdown("<div class='section-header'>Trending Hashtags</div>", unsafe_allow_html=True)
        st.code(hashtags, language="text")

    st.markdown("<div class='section-header'>Deskripsi Video (SEO Optimized)</div>", unsafe_allow_html=True)
    deskripsi_lengkap = f"""Dalam eksperimen hari ini, kita menguji kekuatan miniatur gergaji {merek}! 
Apakah alat sekecil ini bisa membelah {objek} sampai putus? 

Tonton detail sinematiknya saat mata pisau {merek} ini menembus material secara presisi di {lokasi}. Efek serbuk dan percikannya sangat memuaskan (ASMR)!

✅ Jangan lupa Subscribe untuk eksperimen alat miniatur lainnya!
#miniature #tools #cuttingtest"""
    st.text_area("Copy Deskripsi:", value=deskripsi_lengkap, height=180)

st.divider()
st.caption("Dibuat untuk konten kreator YouTube & Facebook Pro 2026.")
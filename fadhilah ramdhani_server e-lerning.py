import streamlit as st
import pandas as pd

# ============================================================
# ANALISIS SERVER E-LEARNING
# Home dengan desain krem-cokelat
# Identitas: Fadhilah Ramadhani | 261011400175
# ============================================================

st.set_page_config(
    page_title="E-LEARNING SERVER",
    page_icon="🖥️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ------------------------- STYLE -------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;500;600;700;800&display=swap');
:root { --green:#527d62; --green-dark:#3f684f; --gray:#dedede; --ink:#354b3d; }
.stApp { background:#dedede; color:var(--ink); font-family:'Nunito',sans-serif; }
header[data-testid="stHeader"] {background:transparent;}
.block-container {max-width:1220px; padding-top:1rem; padding-bottom:2.5rem;}
h1,h2,h3 {color:#456b54 !important;}
p,label {color:#465d4c;}
.brand {color:#426c52;font-size:1.9rem;font-weight:800;letter-spacing:1.5px;}
.hero {display:grid;grid-template-columns:1.05fr .95fr;gap:22px;align-items:center;background:#f8f8f8;border-radius:28px;padding:28px 34px;margin:12px 0 28px;box-shadow:0 10px 24px #00000018;}
.hero h1 {font-family:'Nunito',sans-serif !important;font-size:clamp(2.2rem,4vw,3.8rem) !important;line-height:1.08;color:#365b45 !important;margin:0 0 12px;}
.hero p {font-size:1.05rem;line-height:1.65;color:#536b5b;max-width:560px;}
.hero-art {min-height:230px;display:flex;align-items:center;justify-content:center;}
.server-visual {width:min(360px,95%);padding:20px 24px;background:#527d62;border-radius:28px;box-shadow:0 16px 26px #00000025;transform:rotate(2deg);}
.server-unit {background:#f7f7f7;border-radius:15px;padding:15px;margin:10px 0;display:flex;align-items:center;gap:14px;box-shadow:0 5px 10px #00000015;}
.server-icon {font-size:2rem;}.server-lines {flex:1;}.server-lines i {display:block;height:6px;border-radius:8px;background:#9bb5a1;margin:6px 0;}.light {width:10px;height:10px;border-radius:50%;background:#69a879;}
.pill {display:inline-block;background:#527d62;color:white;border-radius:25px;padding:10px 22px;font-weight:800;margin:7px 7px 0 0;}
.pill.secondary {background:#e4e9e4;color:#456b54;}
.section-title {font-size:1.8rem;color:#456b54;margin:22px 0 15px;font-weight:800;}
.feature-card {background:#527d62;color:white;border-radius:24px;padding:20px 20px 22px;min-height:195px;box-shadow:0 10px 20px #00000024;text-align:center;}
.feature-card h3 {color:white !important;font-size:1.18rem;margin:8px 0;}.feature-card p {color:#f0f5f0;font-size:.92rem;}
.feature-icon {font-size:2.5rem;background:#f8f8f8;border-radius:50%;width:76px;height:76px;display:flex;align-items:center;justify-content:center;margin:-4px auto 10px;box-shadow:0 5px 12px #00000020;}
.info-strip {background:#f8f8f8;border-radius:24px;padding:22px 26px;margin-top:24px;display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;box-shadow:0 8px 18px #00000015;color:#52705b;}
.info-strip span {font-size:.95rem;}
div[data-testid="stMetric"] {background:#f8f8f8;border:0;padding:15px;border-radius:16px;box-shadow:0 5px 12px #00000012;}
.stButton>button {background:#527d62;color:white;border:0;border-radius:24px;font-weight:700;}.stButton>button:hover {background:#3f684f;color:white;}
.stTabs [data-baseweb="tab"] {color:#456b54;}
[data-testid="stSidebar"] {background:#e9e9e9;}
@media(max-width:750px){.hero{grid-template-columns:1fr;padding:22px;}.hero-art{min-height:190px;}.brand{font-size:1.5rem;}}
</style>
""", unsafe_allow_html=True)

# ------------------------- HELPER -------------------------
def rupiah(nilai):
    return "Rp " + f"{nilai:,.0f}".replace(",", ".")

def status_penggunaan(nilai):
    if nilai >= 85:
        return "Kritis"
    if nilai >= 70:
        return "Peringatan"
    return "Normal"

def tampilkan_status(label, nilai):
    status = status_penggunaan(nilai)
    pesan = f"{label}: {nilai}% — {status}"
    if status == "Kritis":
        st.error(pesan + ". Perlu evaluasi segera.")
    elif status == "Peringatan":
        st.warning(pesan + ". Perlu dipantau.")
    else:
        st.success(pesan + ".")

def risk_category(score):
    if score >= 20:
        return "KRITIS"
    if score >= 15:
        return "TINGGI"
    if score >= 8:
        return "SEDANG"
    return "RENDAH"

# ------------------------- IDENTITAS -------------------------
NAMA_DEFAULT = "Fadhilah Ramadhani"
NIM_DEFAULT = "261011400175"
KELAS_DEFAULT = "01TPLP003"

# ------------------------- SIDEBAR -------------------------
with st.sidebar:
    st.markdown("## Identitas Mahasiswa")
    nama = st.text_input("Nama Mahasiswa", NAMA_DEFAULT)
    nim = st.text_input("NIM", NIM_DEFAULT)
    kelas = st.text_input("Kelas", KELAS_DEFAULT)

    st.caption("Project Akhir — Arsitektur dan Organisasi Komputer")
    st.divider()

    st.markdown("## Parameter Sistem")
    jumlah_pengguna = st.number_input(
        "Jumlah Pengguna Aktif", min_value=1, value=500, step=50
    )
    anggaran = st.number_input(
        "Anggaran Server (Rp)", min_value=1, value=15000000, step=500000
    )
    aktivitas = st.selectbox(
        "Aktivitas Server",
        [
            "Pembelajaran Online",
            "Video Conference",
            "Ujian Online",
            "Upload dan Download Materi",
            "Semua Aktivitas E-Learning",
        ],
        index=4,
    )
    keamanan = st.selectbox(
        "Kebutuhan Keamanan",
        ["Standar", "Tinggi", "Sangat Tinggi"],
        index=1,
    )

    st.divider()
    st.markdown("## Simulasi Penggunaan")
    cpu_usage = st.slider("Penggunaan CPU (%)", 0, 100, 20)
    ram_usage = st.slider("Penggunaan RAM (%)", 0, 100, 30)
    storage_usage = st.slider("Penggunaan Storage (%)", 0, 100, 15)
    io_usage = st.slider("Penggunaan I/O (%)", 0, 100, 15)

    st.divider()
    st.markdown("## Spesifikasi Hardware")
    core = st.number_input("Jumlah Core", min_value=1, value=8)
    thread = st.number_input("Jumlah Thread", min_value=1, value=16)
    clock = st.number_input(
        "Clock Speed (GHz)", min_value=0.1, value=3.2, step=0.1
    )
    arsitektur = st.selectbox("Arsitektur CPU", ["x86-64", "ARM64"])
    ram_size = st.selectbox(
        "Kapasitas RAM (GB)", [8, 16, 32, 64, 128], index=2
    )
    l1 = st.number_input("Cache L1 (KB)", min_value=0, value=512)
    l2 = st.number_input("Cache L2 (KB)", min_value=0, value=4096)
    l3 = st.number_input("Cache L3 (MB)", min_value=0, value=16)
    jenis_storage = st.selectbox(
        "Jenis Storage", ["HDD", "SSD SATA", "SSD NVMe"], index=2
    )
    kapasitas = st.selectbox(
        "Kapasitas Storage (GB)", [256, 512, 1000, 2000, 4000], index=2
    )
    speed = st.number_input(
        "Kecepatan Storage (MB/s)", min_value=1, value=3500
    )
    pcie = st.selectbox(
        "PCIe", ["PCIe 3.0", "PCIe 4.0", "PCIe 5.0"], index=1
    )
    sata = st.selectbox("SATA", ["SATA II", "SATA III"], index=1)
    usb = st.selectbox(
        "USB", ["USB 2.0", "USB 3.0", "USB 3.2", "USB 4.0"], index=1
    )
    memory_bus = st.selectbox(
        "Memory Bus", ["64-bit", "128-bit", "256-bit", "512-bit"], index=2
    )

# ------------------------- DATA HASIL -------------------------
komponen_performa = {
    "CPU": cpu_usage,
    "RAM": ram_usage,
    "Storage": storage_usage,
    "I/O": io_usage,
}
tertinggi_nama = max(komponen_performa, key=komponen_performa.get)
tertinggi_nilai = komponen_performa[tertinggi_nama]
overall_status = status_penggunaan(tertinggi_nilai)

if jumlah_pengguna > 1000 or aktivitas in ["Video Conference", "Ujian Online"]:
    rekom_cpu = "16 Core / 32 Thread"
    rekom_ram = "64 GB"
    rekom_storage = "2 TB NVMe SSD"
elif jumlah_pengguna > 300 or aktivitas == "Semua Aktivitas E-Learning":
    rekom_cpu = "8 Core / 16 Thread"
    rekom_ram = "32 GB"
    rekom_storage = "1 TB NVMe SSD"
else:
    rekom_cpu = "4 Core"
    rekom_ram = "16 GB"
    rekom_storage = "512 GB SSD"

if keamanan == "Sangat Tinggi" and rekom_ram == "16 GB":
    rekom_ram = "32 GB"

alternatif_a = {
    "CPU": "8 Core / 16 Thread",
    "RAM": "32 GB",
    "Storage": "1 TB SATA SSD",
    "Harga": 12000000,
}
alternatif_b = {
    "CPU": "16 Core / 32 Thread",
    "RAM": "64 GB",
    "Storage": "2 TB NVMe SSD",
    "Harga": 20000000,
}

# ------------------------- NAVIGASI -------------------------
nav1, nav2, nav3 = st.columns([2, 3, 2])

with nav1:
    st.markdown(
        '<div class="brand">E-LEARNING</div>',
        unsafe_allow_html=True,
    )

with nav2:
    halaman = st.radio(
        "Navigasi",
        ["Home", "Menu", "About"],
        horizontal=True,
        label_visibility="collapsed",
        key="main_navigation",
    )

with nav3:
    st.markdown(
        f'<div style="text-align:right;padding-top:12px;font-weight:700;">'
        f'{nama}</div>',
        unsafe_allow_html=True,
    )

# ------------------------- HOME -------------------------
if halaman == "Home":
    st.markdown(f"""
    <div class="hero">
      <div>
        <h1>Smart Server<br>For Better Learning</h1>
        <p><b>Server e-learning</b> membantu proses belajar online berjalan lebih cepat,
        stabil, dan aman. Kenali kebutuhan perangkat dan pantau performa server
        melalui satu dashboard analisis.</p>
        <span class="pill">Server Analyzer</span>
        <span class="pill secondary">Fadhilah Ramadhani · 261011400175</span>
      </div>
      <div class="hero-art">
        <div class="server-visual">
          <div class="server-unit"><span class="server-icon">🖥️</span><div class="server-lines"><i></i><i></i><i></i></div><span class="light"></span></div>
          <div class="server-unit"><span class="server-icon">💾</span><div class="server-lines"><i></i><i></i><i></i></div><span class="light"></span></div>
          <div class="server-unit"><span class="server-icon">🌐</span><div class="server-lines"><i></i><i></i><i></i></div><span class="light"></span></div>
        </div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Fitur Utama Server Analyzer</div>', unsafe_allow_html=True)
    f1, f2, f3 = st.columns(3, gap="large")
    with f1:
        st.markdown('<div class="feature-card"><div class="feature-icon">⚙️</div><h3>Hardware Analyzer</h3><p>Analisis CPU, core, thread, RAM, cache, dan spesifikasi perangkat server.</p></div>', unsafe_allow_html=True)
    with f2:
        st.markdown('<div class="feature-card"><div class="feature-icon">📊</div><h3>Performance Monitor</h3><p>Pantau simulasi penggunaan CPU, RAM, storage, serta jalur I/O.</p></div>', unsafe_allow_html=True)
    with f3:
        st.markdown('<div class="feature-card"><div class="feature-icon">🛡️</div><h3>Security Assessment</h3><p>Identifikasi ancaman, tingkat risiko, dan rekomendasi keamanan server.</p></div>', unsafe_allow_html=True)

    st.markdown('<div class="section-title">Server Overview</div>', unsafe_allow_html=True)
    a, b, c, d = st.columns(4, gap="medium")
    a.metric("Pengguna Aktif", f"{jumlah_pengguna:,}".replace(",", "."))
    b.metric("CPU Usage", f"{cpu_usage}%")
    c.metric("RAM Usage", f"{ram_usage}%")
    d.metric("Status Sistem", overall_status)

    st.markdown("""
    <div class="info-strip">
      <span>▣ Hardware Analysis</span><span>▤ Performance Report</span>
      <span>♧ Security Check</span><span>⌁ E-Learning Support</span>
    </div>
    """, unsafe_allow_html=True)
    st.caption("Gunakan menu di bagian atas untuk membuka seluruh fitur analisis. Atur parameter sistem melalui panel di sebelah kiri.")

# ------------------------- ABOUT -------------------------
elif halaman == "About":
    st.markdown(
        '<div class="section-title">About This Project</div>',
        unsafe_allow_html=True,
    )
    st.write(
        "Analisis Server E-Learning merupakan aplikasi simulasi untuk Project Akhir "
        "mata kuliah Arsitektur dan Organisasi Komputer. Aplikasi ini membantu "
        "mengidentifikasi kebutuhan perangkat keras, melihat simulasi performa, "
        "membandingkan konfigurasi server, dan menilai risiko keamanan."
    )

    x, y = st.columns(2)
    with x:
        st.markdown(
            f'<div class="feature-card"><h3>Identitas Mahasiswa</h3>'
            f'<p><b>Nama:</b> {nama}<br>'
            f'<b>NIM:</b> {nim}<br>'
            f'<b>Kelas:</b> {kelas}</p></div>',
            unsafe_allow_html=True,
        )
    with y:
        st.markdown(
            '<div class="feature-card"><h3>Program Studi</h3>'
            '<p>Teknik Informatika<br>Universitas Pamulang</p></div>',
            unsafe_allow_html=True,
        )

    st.info(
        "Nilai performa dan harga pada aplikasi ini merupakan simulasi "
        "pembelajaran, bukan monitoring perangkat nyata atau penawaran toko."
    )

# ------------------------- MENU / ANALISIS -------------------------
else:
    pilihan = st.selectbox(
        "Pilih Halaman Analisis",
        [
            "Dashboard",
            "Identitas & Kebutuhan",
            "Spesifikasi Hardware",
            "Storage",
            "I/O dan Interconnection",
            "Analisis Performa",
            "Alternatif Arsitektur",
            "Analisis Keamanan",
            "Hasil & Rekomendasi",
            "Laporan Analisis",
        ],
    )

    if pilihan == "Dashboard":
        st.subheader("Dashboard Utama")
        st.write(
            f"**Nama:** {nama}  |  **NIM:** {nim}  |  **Kelas:** {kelas}"
        )
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("CPU Usage", f"{cpu_usage}%")
        c2.metric("RAM Usage", f"{ram_usage}%")
        c3.metric("Storage Usage", f"{storage_usage}%")
        c4.metric("I/O Usage", f"{io_usage}%")

        df = pd.DataFrame({
            "Komponen": list(komponen_performa.keys()),
            "Penggunaan (%)": list(komponen_performa.values()),
        })
        st.bar_chart(df, x="Komponen", y="Penggunaan (%)")

        for label, nilai in komponen_performa.items():
            tampilkan_status(label, nilai)

        st.success(
            f"Rekomendasi awal: CPU {rekom_cpu}, RAM {rekom_ram}, "
            f"Storage {rekom_storage}."
        )

    elif pilihan == "Identitas & Kebutuhan":
        st.subheader("A. Identitas dan Kebutuhan Sistem")
        st.table(pd.DataFrame(
            [
                ["Nama", nama],
                ["NIM", nim],
                ["Kelas", kelas],
                ["Studi Kasus", "Server E-Learning"],
                ["Jumlah Pengguna Aktif", jumlah_pengguna],
                ["Anggaran", rupiah(anggaran)],
                ["Aktivitas", aktivitas],
                ["Keamanan", keamanan],
            ],
            columns=["Parameter", "Keterangan"],
        ))
        st.write(
            "Server e-learning melayani login mahasiswa dan dosen, akses materi, "
            "pengumpulan tugas, kuis, ujian, dan aktivitas pembelajaran daring."
        )
        st.success(
            f"Rekomendasi CPU: {rekom_cpu} | RAM: {rekom_ram} | "
            f"Storage: {rekom_storage}"
        )

    elif pilihan == "Spesifikasi Hardware":
        st.subheader("B. Spesifikasi CPU, Memory, dan Cache")
        a, b, c, d = st.columns(4)
        a.metric("Core", core)
        b.metric("Thread", thread)
        c.metric("Clock Speed", f"{clock} GHz")
        d.metric("Arsitektur", arsitektur)
        st.table(pd.DataFrame(
            [
                ["RAM", f"{ram_size} GB"],
                ["Cache L1", f"{l1} KB"],
                ["Cache L2", f"{l2} KB"],
                ["Cache L3", f"{l3} MB"],
            ],
            columns=["Komponen", "Spesifikasi"],
        ))

    elif pilihan == "Storage":
        st.subheader("C. Storage")
        a, b, c = st.columns(3)
        a.metric("Jenis Storage", jenis_storage)
        b.metric("Kapasitas", f"{kapasitas} GB")
        c.metric("Kecepatan", f"{speed} MB/s")
        st.write(
            "Storage digunakan untuk sistem operasi, aplikasi e-learning, "
            "basis data, materi pembelajaran, dan berkas tugas."
        )
        if jenis_storage == "HDD":
            st.warning(
                "HDD ekonomis per kapasitas, tetapi akses data relatif lebih lambat."
            )
        elif jenis_storage == "SSD SATA":
            st.info("SSD SATA menawarkan peningkatan performa dibanding HDD.")
        else:
            st.success("SSD NVMe cocok untuk akses data berkecepatan tinggi.")

    elif pilihan == "I/O dan Interconnection":
        st.subheader("D. I/O dan Interconnection")
        st.table(pd.DataFrame(
            [
                ["PCIe", pcie, "Menghubungkan perangkat berkecepatan tinggi seperti NVMe SSD."],
                ["SATA", sata, "Menghubungkan media penyimpanan SATA."],
                ["USB", usb, "Menghubungkan perangkat eksternal."],
                ["Memory Bus", memory_bus, "Jalur komunikasi prosesor dan memori."],
                ["Ethernet", "Gigabit Ethernet (simulasi)", "Menghubungkan server ke jaringan."],
            ],
            columns=["Antarmuka", "Pilihan", "Fungsi"],
        ))
        st.code(
            "Pengguna → Jaringan → Server\n"
            "                    ↓\n"
            "                 CPU ↔ RAM\n"
            "                    ↓\n"
            "              SSD / Database"
        )

    elif pilihan == "Analisis Performa":
        st.subheader("E. Analisis Performa Hardware")
        st.caption(
            "Normal: di bawah 70%; Peringatan: 70–84%; Kritis: 85–100%."
        )
        df = pd.DataFrame({
            "Komponen": list(komponen_performa.keys()),
            "Penggunaan (%)": list(komponen_performa.values()),
        })
        st.bar_chart(df, x="Komponen", y="Penggunaan (%)")

        for label, nilai in komponen_performa.items():
            st.progress(nilai / 100, text=f"{label}: {nilai}%")
            tampilkan_status(label, nilai)

    elif pilihan == "Alternatif Arsitektur":
        st.subheader("F. Alternatif Arsitektur")
        df = pd.DataFrame(
            [
                ["CPU", alternatif_a["CPU"], alternatif_b["CPU"]],
                ["RAM", alternatif_a["RAM"], alternatif_b["RAM"]],
                ["Storage", alternatif_a["Storage"], alternatif_b["Storage"]],
                ["Beban Kerja", "Ringan–Sedang", "Sedang–Berat"],
                [
                    "Estimasi Harga",
                    rupiah(alternatif_a["Harga"]),
                    rupiah(alternatif_b["Harga"]),
                ],
            ],
            columns=["Spesifikasi", "Konfigurasi A", "Konfigurasi B"],
        )
        st.dataframe(df, use_container_width=True, hide_index=True)

        ca, cb = st.columns(2)
        ca.metric("Konfigurasi A", rupiah(alternatif_a["Harga"]))
        cb.metric("Konfigurasi B", rupiah(alternatif_b["Harga"]))

        st.bar_chart(pd.DataFrame({
            "Konfigurasi": ["A", "B"],
            "Biaya (juta rupiah)": [12, 20],
        }), x="Konfigurasi", y="Biaya (juta rupiah)")

        if anggaran < alternatif_a["Harga"]:
            st.warning("Anggaran belum mencukupi Konfigurasi A.")
        elif anggaran < alternatif_b["Harga"]:
            st.info("Konfigurasi A lebih sesuai dengan anggaran.")
        else:
            st.success("Anggaran memungkinkan pertimbangan Konfigurasi B.")

    elif pilihan == "Analisis Keamanan":
        st.subheader("G. Analisis Keamanan Hardware dan Sistem")
        ancaman = {
            "CPU": ["Spectre", "Meltdown", "Side-Channel Attack"],
            "RAM": ["Buffer Overflow", "Rowhammer", "Cold Boot Attack"],
            "Cache": ["Side-Channel Attack"],
            "SSD/HDD": ["Ransomware", "Data Theft"],
            "BIOS/UEFI": ["Firmware Attack"],
            "USB": ["Malware", "Unauthorized Access"],
            "Operating System": ["Privilege Escalation", "Rootkit"],
            "Jaringan": ["Unauthorized Access", "DDoS", "Packet Sniffing"],
        }

        komponen = st.selectbox("Pilih Komponen Komputer", list(ancaman.keys()))
        jenis_ancaman = st.selectbox(
            "Pilih Jenis Ancaman", ancaman[komponen]
        )
        likelihood = st.slider(
            "Likelihood (Kemungkinan Terjadi)", 1, 5, 3
        )
        impact = st.slider("Impact (Dampak Ancaman)", 1, 5, 3)

        if st.button("ANALISIS RISIKO"):
            score = likelihood * impact
            kategori = risk_category(score)

            a, b, c = st.columns(3)
            a.metric("Komponen", komponen)
            b.metric("Ancaman", jenis_ancaman)
            c.metric("Risk Score", f"{score}/25")
            st.progress(score / 25)

            if kategori == "KRITIS":
                st.error(
                    f"Kategori Risiko: {kategori}. Lakukan penanganan segera."
                )
            elif kategori == "TINGGI":
                st.warning(
                    f"Kategori Risiko: {kategori}. Prioritaskan perbaikan."
                )
            elif kategori == "SEDANG":
                st.info(
                    f"Kategori Risiko: {kategori}. "
                    "Lakukan monitoring dan mitigasi."
                )
            else:
                st.success(
                    f"Kategori Risiko: {kategori}. Pantau secara berkala."
                )

            solusi = {
                "CPU": "Perbarui microcode CPU, BIOS/UEFI, dan sistem operasi.",
                "RAM": "Terapkan validasi input dan perlindungan memori.",
                "Cache": "Terapkan pembaruan dan mitigasi side-channel.",
                "SSD/HDD": "Gunakan enkripsi, backup data, dan pembatasan akses.",
                "BIOS/UEFI": "Aktifkan Secure Boot dan perbarui firmware.",
                "USB": "Batasi akses perangkat eksternal dan pindai malware.",
                "Operating System": "Lakukan security patch dan pembatasan hak akses.",
                "Jaringan": "Gunakan firewall, autentikasi kuat, dan pemantauan trafik.",
            }
            st.markdown("**Rekomendasi Keamanan**")
            st.write(solusi[komponen])

    elif pilihan in ("Hasil & Rekomendasi", "Laporan Analisis"):
        st.subheader("H. Laporan Analisis Server E-Learning")
        st.caption(
            "Laporan ini dirangkum berdasarkan identitas, kebutuhan, "
            "spesifikasi hardware, dan nilai simulasi yang dimasukkan."
        )
        st.markdown("### Identitas dan Kebutuhan Sistem")
        st.write(
            f"**Nama:** {nama}  |  **NIM:** {nim}  |  **Kelas:** {kelas}"
        )
        st.write(
            f"**Pengguna aktif:** {jumlah_pengguna}  |  "
            f"**Aktivitas:** {aktivitas}  |  "
            f"**Anggaran:** {rupiah(anggaran)}"
        )

        st.markdown("### Ringkasan Performa")
        a, b, c, d = st.columns(4)
        a.metric("CPU", f"{cpu_usage}%")
        b.metric("RAM", f"{ram_usage}%")
        c.metric("Storage", f"{storage_usage}%")
        d.metric("I/O", f"{io_usage}%")

        st.warning(
            f"Bottleneck simulasi tertinggi: {tertinggi_nama} "
            f"({tertinggi_nilai}%) — {overall_status}."
        )

        saran = []
        if cpu_usage >= 70:
            saran.append(
                "Optimalkan proses CPU dan evaluasi kebutuhan core/thread."
            )
        if ram_usage >= 70:
            saran.append(
                "Tingkatkan kapasitas RAM atau optimalkan penggunaan memori."
            )
        if storage_usage >= 70:
            saran.append(
                "Evaluasi performa storage dan proses baca/tulis."
            )
        if io_usage >= 70:
            saran.append(
                "Evaluasi jalur komunikasi I/O dan kecepatan transfer."
            )
        if ram_size < 16:
            saran.append("Pertimbangkan peningkatan RAM minimal 16 GB.")
        if core < 4:
            saran.append(
                "Pertimbangkan prosesor dengan jumlah core lebih banyak."
            )
        if speed < 500:
            saran.append(
                "Pertimbangkan SSD untuk meningkatkan kecepatan akses."
            )
        if jumlah_pengguna > 1000 and ram_size < 64:
            saran.append(
                "Uji kebutuhan RAM 64 GB atau lebih untuk lebih dari 1.000 pengguna."
            )
        if not saran:
            saran.append(
                "Penggunaan komponen di bawah ambang peringatan. "
                "Lakukan monitoring berkala."
            )

        for item in saran:
            st.write("- " + item)

        st.markdown("### Spesifikasi Hardware")
        st.write(
            f"**CPU:** {core} Core / {thread} Thread, {clock} GHz, {arsitektur}  |  "
            f"**RAM:** {ram_size} GB  |  "
            f"**Cache:** L1 {l1} KB, L2 {l2} KB, L3 {l3} MB"
        )
        st.write(
            f"**Storage:** {jenis_storage}, {kapasitas} GB, {speed} MB/s  |  "
            f"**Interconnection:** {pcie}, {sata}, {usb}, Memory Bus {memory_bus}"
        )

        st.subheader("Ringkasan Sistem")
        st.table(pd.DataFrame(
            [
                ["Nama", nama],
                ["NIM", nim],
                ["Kelas", kelas],
                ["Pengguna Aktif", jumlah_pengguna],
                ["Anggaran", rupiah(anggaran)],
                ["CPU", f"{core} Core / {thread} Thread"],
                ["Clock Speed", f"{clock} GHz"],
                ["Arsitektur", arsitektur],
                ["RAM", f"{ram_size} GB"],
                ["Cache", f"{l1} KB / {l2} KB / {l3} MB"],
                [
                    "Storage",
                    f"{jenis_storage}, {kapasitas} GB, {speed} MB/s",
                ],
                ["PCIe / SATA / USB", f"{pcie} / {sata} / {usb}"],
                ["Memory Bus", memory_bus],
                ["Status Performa", overall_status],
            ],
            columns=["Parameter", "Nilai"],
        ))

        st.subheader("Kesimpulan")
        st.write(
            f"Server e-learning disimulasikan untuk {jumlah_pengguna} pengguna "
            f"dengan aktivitas {aktivitas.lower()}. Rekomendasi awal: "
            f"CPU {rekom_cpu}, RAM {rekom_ram}, dan storage {rekom_storage}. "
            "Keputusan akhir perlu mempertimbangkan pengujian beban, keamanan, "
            "kebutuhan layanan, dan anggaran."
        )

# ------------------------- FOOTER -------------------------
st.divider()
st.caption(
    "PROJECT AKHIR ARSITEKTUR DAN ORGANISASI KOMPUTER | "
    "TEKNIK INFORMATIKA — UNIVERSITAS PAMULANG | "
    f"{nama} | NIM {nim}"
)

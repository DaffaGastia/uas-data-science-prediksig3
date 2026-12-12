from pathlib import Path
import base64
import mimetypes

import altair as alt
import joblib
import pandas as pd
import streamlit as st

# ============================================================
# 1. KONFIGURASI APLIKASI DAN LOKASI MODEL
# ============================================================
BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / "assets"
MODEL_PATH = BASE_DIR / "model_prediksi_prestasi_siswa.joblib"

st.set_page_config(
    page_title="PrediksiG3 · Prediksi Prestasi Akademik Siswa",
    page_icon=str(ASSETS_DIR / "favicon.png"),
    layout="wide",
)

# Urutan kolom harus sama dengan fitur saat model dilatih.
FEATURES = ["studytime", "absences", "failures", "Medu", "Fedu", "famsup", "schoolsup"]


# ============================================================
# 2. TAMPILAN (CSS)
# ============================================================
def html(markup: str):
    """Render HTML tanpa indentasi dan tanpa baris kosong (agar tidak dibaca sebagai code block)."""
    cleaned = "\n".join(line.strip() for line in markup.strip().splitlines() if line.strip())
    st.markdown(cleaned, unsafe_allow_html=True)


# Aset visual lokal: ikon SVG disematkan sebagai data URI agar dapat tampil tanpa
# konfigurasi static file server tambahan di Streamlit.
def asset_data_uri(filename: str) -> str:
    asset_path = ASSETS_DIR / filename
    if not asset_path.is_file():
        raise FileNotFoundError(f"Aset gambar tidak ditemukan: {asset_path}")
    mime_type = mimetypes.guess_type(asset_path.name)[0] or "application/octet-stream"
    encoded = base64.b64encode(asset_path.read_bytes()).decode("ascii")
    return f"data:{mime_type};base64,{encoded}"


BRAND_IMAGE = asset_data_uri("brand-mark.svg")


html(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700;12..96,800&family=IBM+Plex+Sans:wght@400;500;600&display=swap');

:root {
    --ink: #14213d;
    --ink-soft: #3b4a6b;
    --paper: #fbfaf5;
    --rule: #cfdcf0;
    --blue: #2f6fd0;
    --marker: #ffd23f;
    --margin: #e4572e;
    --ok: #1f9d6b;
    --warn: #e08a00;
    --bad: #d6403a;
}

html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"] { scroll-behavior: smooth; }
html, body, .stMarkdown, label, button, input, textarea {
    font-family: 'IBM Plex Sans', system-ui, sans-serif;
}
h1, h2, h3, h4, .display {
    font-family: 'Bricolage Grotesque', 'IBM Plex Sans', sans-serif !important;
    letter-spacing: -0.01em;
}

.stApp {
    background-image:
        radial-gradient(circle at 8% -5%, rgba(255,210,63,.14), transparent 38%),
        radial-gradient(circle at 96% 8%, rgba(47,111,208,.16), transparent 42%);
    background-attachment: fixed;
}

/* Sembunyikan chrome bawaan Streamlit agar terasa seperti website */
#MainMenu, footer, [data-testid="stHeader"], [data-testid="stToolbar"], [data-testid="stDecoration"] { display: none !important; }
.block-container { padding-top: 5.2rem; padding-bottom: 2rem; max-width: 1180px; }

@keyframes rise { from { opacity: 0; transform: translateY(10px); } to { opacity: 1; transform: none; } }
@keyframes sweep { from { stroke-dasharray: 0 100; } }
@keyframes floaty { 0%,100% { transform: translateY(0) rotate(-6deg); } 50% { transform: translateY(-6px) rotate(-4deg); } }
@media (prefers-reduced-motion: reduce) { * { animation: none !important; transition: none !important; scroll-behavior: auto !important; } }

/* ---------- Navbar ---------- */
.nav {
    position: fixed; top: 0; left: 0; right: 0; z-index: 1000;
    background: rgba(20,33,61,.94); backdrop-filter: blur(10px);
    border-bottom: 3px solid var(--marker);
}
.nav .in {
    max-width: 1180px; margin: 0 auto; padding: 0 1.2rem; height: 58px;
    display: flex; align-items: center; justify-content: space-between; gap: 1rem;
}
.nav .brand { font-family: 'Bricolage Grotesque', sans-serif; font-weight: 800; font-size: 1.2rem; color: #fff !important; text-decoration: none !important; }
.nav .brand span { color: var(--marker); }
.nav .links { display: flex; align-items: center; gap: .2rem; }
.nav .links a {
    color: #cdd8f1 !important; text-decoration: none !important;
    font-size: .9rem; font-weight: 500; padding: .4rem .8rem; border-radius: 999px;
}
.nav .links a:hover { background: rgba(255,255,255,.1); color: #fff !important; }
.nav .links a.cta { background: var(--marker); color: var(--ink) !important; font-weight: 700; margin-left: .4rem; }
.nav .links a.cta:hover { background: #ffdc66; }
@media (max-width: 820px) { .nav .links a:not(.cta) { display: none; } }

.anchor { scroll-margin-top: 80px; height: 0; }

/* ---------- Hero ---------- */
.hero {
    position: relative; border-radius: 22px;
    padding: 2.8rem 2.4rem 2.4rem 4.2rem; color: #f4f7ff;
    background:
        linear-gradient(90deg, transparent 3.1rem, var(--margin) 3.1rem, var(--margin) 3.18rem, transparent 3.18rem),
        repeating-linear-gradient(180deg, transparent 0, transparent 33px, rgba(255,255,255,.09) 33px, rgba(255,255,255,.09) 34px),
        radial-gradient(circle at 85% 20%, rgba(47,111,208,.55), transparent 45%),
        var(--ink);
    box-shadow: 0 22px 44px -24px rgba(20,33,61,.8);
    overflow: hidden; animation: rise .6s ease-out;
}
.hero .eyebrow-dark { display: inline-block; margin-bottom: 1rem; padding: .25rem .8rem; border-radius: 999px; background: rgba(255,210,63,.16); border: 1px solid rgba(255,210,63,.45); color: var(--marker); font-size: .78rem; font-weight: 600; letter-spacing: .06em; text-transform: uppercase; }
.hero .h1 {
    margin: 0 0 .8rem 0; font-family: 'Bricolage Grotesque', sans-serif;
    font-size: clamp(2.1rem, 4.6vw, 3.4rem); line-height: 1.05; font-weight: 800; color: #fff;
}
.hero .h1 .hl { background: linear-gradient(transparent 62%, rgba(255,210,63,.85) 62%, rgba(255,210,63,.85) 92%, transparent 92%); padding: 0 .15em; }
.hero p { margin: 0; max-width: 38rem; font-size: 1.08rem; line-height: 1.65; color: #cdd8f1; }
.hero .actions { display: flex; flex-wrap: wrap; gap: .8rem; margin-top: 1.6rem; }
.btn { display: inline-block; padding: .75rem 1.4rem; border-radius: 14px; font-weight: 700; font-size: 1rem; text-decoration: none !important; transition: transform .12s ease, box-shadow .12s ease; }
.btn.primary { background: var(--marker); color: var(--ink) !important; border: 2px solid var(--marker); box-shadow: 0 5px 0 #b8940f; }
.btn.primary:hover { transform: translateY(-2px); box-shadow: 0 7px 0 #b8940f; }
.btn.ghost { color: #fff !important; border: 2px solid rgba(255,255,255,.4); }
.btn.ghost:hover { background: rgba(255,255,255,.1); }
.hero .chips { display: flex; flex-wrap: wrap; gap: .5rem; margin-top: 1.6rem; }
.hero .chip { padding: .3rem .8rem; border-radius: 999px; background: rgba(255,255,255,.09); border: 1px solid rgba(255,255,255,.16); color: #eaf0ff; font-size: .82rem; }
.hero .stamp {
    position: absolute; right: 2.2rem; top: 2.2rem; padding: .6rem 1.2rem;
    border: 3px solid var(--marker); border-radius: 14px; color: var(--marker);
    text-align: center; line-height: 1; animation: floaty 5s ease-in-out infinite;
}
.hero .stamp b { display: block; font-family: 'Bricolage Grotesque', sans-serif; font-size: 2.8rem; font-weight: 800; }
.hero .stamp span { font-size: .78rem; }
@media (max-width: 860px) { .hero .stamp { display: none; } .hero { padding-left: 3.6rem; } }

/* ---------- Statistik ---------- */
.stats { display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr)); gap: .9rem; margin-top: 1.2rem; }
.stat { background: var(--paper); color: var(--ink); border: 2px solid var(--ink); border-radius: 16px; padding: .9rem 1.1rem; box-shadow: 4px 4px 0 var(--ink); }
.stat b { display: block; font-family: 'Bricolage Grotesque', sans-serif; font-size: 1.9rem; font-weight: 800; line-height: 1.1; }
.stat span { font-size: .85rem; color: var(--ink-soft); }

/* ---------- Judul seksi ---------- */
.head { margin: 3.2rem 0 1.4rem 0; }
.head .eyebrow { display: inline-block; padding: .2rem .75rem; border-radius: 999px; background: var(--marker); color: var(--ink); font-size: .74rem; font-weight: 700; letter-spacing: .08em; text-transform: uppercase; }
.head .ttl { margin: .6rem 0 .3rem 0; font-family: 'Bricolage Grotesque', sans-serif; font-weight: 800; font-size: clamp(1.7rem, 3.2vw, 2.3rem); line-height: 1.1; color: inherit; }
.head .sub { margin: 0; max-width: 40rem; opacity: .78; line-height: 1.6; }

/* ---------- Kartu umum ---------- */
.grid { display: grid; gap: 1.1rem; grid-template-columns: repeat(auto-fit, minmax(230px, 1fr)); }
.card {
    background: var(--paper); color: var(--ink); border: 2px solid var(--ink); border-radius: 18px;
    padding: 1.2rem 1.3rem 1.3rem 1.3rem; box-shadow: 5px 5px 0 var(--ink);
    transition: transform .15s ease, box-shadow .15s ease;
}
.card:hover { transform: translate(-2px, -2px); box-shadow: 7px 7px 0 var(--ink); }
.card .ico { display: flex; align-items: center; justify-content: flex-start; width: 44px; height: 44px; margin-bottom: .25rem; }
.card .ico img { display: block; width: 44px; height: 44px; object-fit: contain; }
.brand-logo { display: inline-block; width: 34px; height: 34px; object-fit: contain; vertical-align: middle; margin-right: .55rem; }
.footer-logo { display: inline-block; width: 30px; height: 30px; object-fit: contain; vertical-align: middle; margin-right: .45rem; }
.preset-visual { display: flex; justify-content: center; margin: .15rem auto .45rem; }
.preset-visual img { width: 42px; height: 42px; object-fit: contain; }
.card .ct { margin: .6rem 0 .3rem 0; font-family: 'Bricolage Grotesque', sans-serif; font-weight: 700; font-size: 1.12rem; color: var(--ink); }
.card .cd { margin: 0; font-size: .9rem; line-height: 1.55; color: var(--ink-soft); }
.card .tag { display: inline-block; margin-top: .7rem; margin-right: .3rem; padding: .15rem .6rem; border-radius: 999px; background: #eef2fa; border: 1px solid var(--rule); font-size: .76rem; color: var(--ink); font-family: ui-monospace, Menlo, monospace; }
.card .n { font-family: 'Bricolage Grotesque', sans-serif; font-weight: 800; font-size: 2.6rem; line-height: 1; color: var(--marker); -webkit-text-stroke: 2px var(--ink); }
.card ul { margin: .4rem 0 0 0; padding-left: 1.1rem; color: var(--ink-soft); font-size: .88rem; line-height: 1.6; }

/* ---------- Form & widget ---------- */
.sec { display: flex; align-items: center; gap: .7rem; margin: .2rem 0 .7rem 0; font-family: 'Bricolage Grotesque', sans-serif; font-weight: 700; font-size: 1.2rem; color: inherit; }
.sec .num { display: inline-grid; place-items: center; width: 1.9rem; height: 1.9rem; border-radius: 50%; background: var(--marker); color: var(--ink); font-size: .95rem; font-weight: 800; box-shadow: 0 0 0 2px var(--ink), 2px 3px 0 2px var(--ink); }
.hint { color: inherit; opacity: .75; font-size: .88rem; line-height: 1.5; margin: 0 0 1rem 0; }
.preset-label { font-size: .85rem; font-weight: 600; opacity: .8; margin-bottom: .3rem; }

[data-testid="stVerticalBlockBorderWrapper"] { border-radius: 16px; }
[data-testid="stWidgetLabel"] p { font-weight: 600; font-size: .92rem; }
[data-baseweb="select"] > div, [data-baseweb="input"], [data-baseweb="base-input"] { border-radius: 10px; }
.stButton button, .stDownloadButton button { border-radius: 999px; font-weight: 600; border: 2px solid rgba(127,127,127,.45); transition: transform .12s ease, border-color .12s ease; }
.stButton button:hover, .stDownloadButton button:hover { border-color: var(--blue); transform: translateY(-1px); }
.stDownloadButton button { background: var(--marker); color: var(--ink); border-color: var(--ink); }
.stDownloadButton button:hover { background: #ffdc66; color: var(--ink); border-color: var(--ink); }

div[data-testid="stColumn"]:has(.report), div[data-testid="column"]:has(.report) { position: sticky; top: 4.8rem; align-self: flex-start; }

/* ---------- Panel hasil ---------- */
.report { background: var(--paper); color: var(--ink); border: 2px solid var(--ink); border-radius: 20px; padding: 1.3rem 1.4rem 1.4rem 1.4rem; box-shadow: 8px 8px 0 var(--ink); margin-bottom: .8rem; }
.report .label { font-size: .85rem; font-weight: 600; letter-spacing: .06em; text-transform: uppercase; color: var(--ink-soft); }
.report .live { float: right; font-size: .72rem; font-weight: 600; color: var(--ok); }
.report .live::before { content: "● "; }
.gauge-wrap { margin: .4rem 0 0 0; text-align: center; }
.gauge-wrap svg { width: 100%; max-width: 300px; }
.gauge-wrap .track { fill: none; stroke: #e6ebf5; stroke-width: 16; stroke-linecap: round; }
.gauge-wrap .bar { fill: none; stroke-width: 16; stroke-linecap: round; animation: sweep .8s ease-out; }
.gauge-wrap .tick { stroke: var(--ink); stroke-width: 2; opacity: .5; }
.gauge-wrap text { font-family: 'Bricolage Grotesque', sans-serif; fill: var(--ink); }
.gauge-wrap .sub { font-family: 'IBM Plex Sans', sans-serif; fill: var(--ink-soft); font-size: 9px; }
.report .badge-row { text-align: center; margin: .2rem 0 1rem 0; }
.report .badge { display: inline-block; padding: .35rem 1rem; border-radius: 999px; font-weight: 600; font-size: .92rem; color: #fff; }
.pills { display: flex; flex-wrap: wrap; gap: .4rem; margin-top: .2rem; }
.pills span { padding: .25rem .7rem; border-radius: 999px; background: #eef2fa; border: 1px solid var(--rule); font-size: .8rem; color: var(--ink); }
.pills b { font-weight: 600; color: var(--blue); }
.report .note { margin-top: 1rem; font-size: .82rem; line-height: 1.55; color: var(--ink-soft); }

/* ---------- Footer ---------- */
.footer { margin-top: 3.5rem; border-radius: 22px; padding: 2.2rem 2.4rem 1.6rem 2.4rem; color: #cdd8f1; background: var(--ink); border-top: 4px solid var(--marker); }
.footer .cols { display: grid; gap: 1.6rem; grid-template-columns: 1.5fr 1fr 1fr; }
@media (max-width: 760px) { .footer .cols { grid-template-columns: 1fr; } }
.footer .fb { font-family: 'Bricolage Grotesque', sans-serif; font-weight: 800; font-size: 1.3rem; color: #fff; }
.footer .fb span { color: var(--marker); }
.footer .fh { font-weight: 700; color: #fff; margin-bottom: .5rem; font-size: .95rem; }
.footer p { margin: .5rem 0 0 0; font-size: .88rem; line-height: 1.6; }
.footer a { display: block; color: #cdd8f1 !important; text-decoration: none !important; font-size: .9rem; padding: .15rem 0; }
.footer a:hover { color: var(--marker) !important; }
.footer .copy { margin-top: 1.5rem; padding-top: 1rem; border-top: 1px solid rgba(255,255,255,.15); font-size: .8rem; opacity: .8; }
</style>
"""
)


# ============================================================
# 3. MEMUAT MODEL
# ============================================================
@st.cache_resource(show_spinner="Memuat model prediksi...")
def load_artifact(path: str):
    """Memuat file model dan metadata yang disimpan dalam joblib."""
    return joblib.load(path)


if not MODEL_PATH.exists():
    st.error(
        "File model tidak ditemukan. Pastikan file "
        "'model_prediksi_prestasi_siswa.joblib' berada satu folder dengan app.py.\n\n"
        f"Lokasi yang diperiksa: {MODEL_PATH}"
    )
    st.stop()

try:
    artifact = load_artifact(str(MODEL_PATH))
    model = artifact["model"]
    nama_model = artifact.get("nama_model", "Model regresi")
except Exception as exc:
    st.error(f"Model gagal dimuat. Detail kesalahan: {exc}")
    st.stop()

# Metrik evaluasi (opsional): ditampilkan hanya jika tersimpan di file model.
_metrics_raw = artifact.get("metrik") or artifact.get("metrics") or {}
metrics = {
    str(k): float(v)
    for k, v in (_metrics_raw.items() if isinstance(_metrics_raw, dict) else [])
    if isinstance(v, (int, float))
}


# ============================================================
# 4. NAVBAR + HERO + STATISTIK
# ============================================================
html(
    f"""
<div class="nav"><div class="in">
<a class="brand" href="#beranda" target="_self"><img class="brand-logo" src="{BRAND_IMAGE}" alt="Logo PrediksiG3">Prediksi<span>G3</span></a>
<div class="links">
<a href="#cara-kerja" target="_self">Cara kerja</a>
<a href="#prediksi" target="_self">Prediksi</a>
<a href="#faktor" target="_self">Faktor</a>
<a href="#tentang" target="_self">Tentang</a>
<a href="#faq" target="_self">FAQ</a>
<a class="cta" href="#prediksi" target="_self">Mulai prediksi</a>
</div>
</div></div>
<div class="anchor" id="beranda"></div>
"""
)

html(
    f"""
<div class="hero">
<div class="stamp"><b>G3</b><span>nilai akhir · skala 20</span></div>
<span class="eyebrow-dark">Proyek machine learning · regresi</span>
<div class="h1">Prediksi Prestasi<br><span class="hl">Akademik</span> Siswa</div>
<p>Masukkan kebiasaan belajar, kehadiran, riwayat akademik, pendidikan orang tua, dan
dukungan belajar. Estimasi nilai akhir (G3) langsung muncul, lengkap dengan simulasi
"bagaimana jika" untuk melihat pengaruh tiap faktor.</p>
<div class="actions">
<a class="btn primary" href="#prediksi" target="_self">Mulai prediksi →</a>
<a class="btn ghost" href="#cara-kerja" target="_self">Lihat cara kerja</a>
</div>
<div class="chips">
<span class="chip">Model: {nama_model}</span>
<span class="chip">Dataset UCI Student Performance</span>
<span class="chip">Hasil real-time</span>
</div>
</div>
<div class="stats">
<div class="stat"><b>7</b><span>variabel input</span></div>
<div class="stat"><b>0–20</b><span>skala nilai G3</span></div>
<div class="stat"><b>Real-time</b><span>hasil langsung</span></div>
<div class="stat"><b>3</b><span>simulasi "bagaimana jika"</span></div>
</div>
"""
)


def head(anchor: str, eyebrow: str, title: str, sub: str = ""):
    html(
        f"""
<div class="anchor" id="{anchor}"></div>
<div class="head">
<span class="eyebrow">{eyebrow}</span>
<div class="ttl">{title}</div>
{f'<p class="sub">{sub}</p>' if sub else ''}
</div>
"""
    )


# ============================================================
# 5. CARA KERJA
# ============================================================
head(
    "cara-kerja",
    "Cara kerja",
    "Tiga langkah, hasil dalam hitungan detik",
    "Tidak perlu pengetahuan teknis. Cukup pilih kondisi siswa dan baca hasilnya.",
)
html(
    """
<div class="grid">
<div class="card"><div class="n">1</div><div class="ct">Isi data siswa</div>
<p class="cd">Pilih tujuh variabel: waktu belajar, ketidakhadiran, kegagalan sebelumnya, pendidikan ibu dan ayah, serta dukungan keluarga dan sekolah.</p></div>
<div class="card"><div class="n">2</div><div class="ct">Model menghitung</div>
<p class="cd">Model regresi yang sudah dilatih pada dataset Student Performance menghitung estimasi nilai akhir G3 dari pola yang ia pelajari.</p></div>
<div class="card"><div class="n">3</div><div class="ct">Baca & simulasikan</div>
<p class="cd">Lihat nilai estimasi, kategorinya, lalu ubah satu faktor pada simulasi untuk melihat bagaimana estimasi bergeser.</p></div>
</div>
"""
)

# ============================================================
# 6. LABEL KATEGORI, PRESET, DAN FUNGSI BANTU
# ============================================================
studytime_labels = {
    1: "1 — Kurang dari 2 jam per minggu",
    2: "2 — 2 sampai 5 jam per minggu",
    3: "3 — 5 sampai 10 jam per minggu",
    4: "4 — Lebih dari 10 jam per minggu",
}

failure_labels = {
    0: "0 — Tidak pernah",
    1: "1 — Satu kali",
    2: "2 — Dua kali",
    3: "3 — Kategori tertinggi pada dataset",
}

education_labels = {
    0: "0 — Tidak pernah mengenyam pendidikan formal",
    1: "1 — Pendidikan dasar (sekitar kelas 4)",
    2: "2 — Kelas 5 sampai kelas 9",
    3: "3 — Pendidikan menengah",
    4: "4 — Pendidikan tinggi",
}

support_labels = {
    "yes": "Ya — dukungan tersedia/diterima",
    "no": "Tidak — dukungan tidak tersedia/tidak diterima",
}

DEFAULTS = {"studytime": 2, "absences": 2, "failures": 0, "medu": 2, "fedu": 2, "famsup": "yes", "schoolsup": "no"}
PRESETS = {
    "rata": DEFAULTS,
    "rajin": {"studytime": 4, "absences": 0, "failures": 0, "medu": 4, "fedu": 4, "famsup": "yes", "schoolsup": "no"},
    "berisiko": {"studytime": 1, "absences": 15, "failures": 2, "medu": 1, "fedu": 1, "famsup": "no", "schoolsup": "no"},
}
for _k, _v in DEFAULTS.items():
    st.session_state.setdefault(_k, _v)


def apply_preset(name: str):
    for k, v in PRESETS[name].items():
        st.session_state[k] = v


def section(num: int, title: str, hint: str = ""):
    html(f'<div class="sec"><span class="num">{num}</span>{title}</div>')
    if hint:
        html(f'<div class="hint">{hint}</div>')


def predict_rows(rows: list) -> list:
    df = pd.DataFrame(rows, columns=FEATURES)
    return [float(v) for v in model.predict(df)]


def whatif_chart(xs, ys, key: str, current_x, current_y, xtitle: str):
    """Grafik garis estimasi G3 saat satu fitur divariasikan."""
    df = pd.DataFrame({key: xs, "G3": ys})
    base = alt.Chart(df).encode(
        x=alt.X(f"{key}:Q", title=xtitle, axis=alt.Axis(tickMinStep=1)),
        y=alt.Y("G3:Q", title="Estimasi G3", scale=alt.Scale(zero=False)),
        tooltip=[alt.Tooltip(f"{key}:Q", title=xtitle), alt.Tooltip("G3:Q", format=".2f")],
    )
    line = base.mark_line(color="#2f6fd0", strokeWidth=3, point=alt.OverlayMarkDef(color="#2f6fd0", size=70))
    now = (
        alt.Chart(pd.DataFrame({key: [current_x], "G3": [current_y]}))
        .mark_point(color="#ffd23f", size=260, filled=True, stroke="#14213d", strokeWidth=2.5)
        .encode(x=f"{key}:Q", y="G3:Q")
    )
    return (line + now).properties(height=260)


def grade_band(score: float):
    """Pita kategori berdasarkan skala nilai 0–20."""
    if score >= 16:
        return "Sangat baik", "#1f9d6b"
    if score >= 14:
        return "Baik", "#1f9d6b"
    if score >= 10:
        return "Cukup (di atas batas lulus)", "#e08a00"
    return "Di bawah batas lulus", "#d6403a"


def render_result(prediction: float, row: dict):
    shown = max(0.0, min(20.0, prediction))
    band, color = grade_band(shown)
    pct = shown / 20 * 100
    study_short = studytime_labels[row["studytime"]].split(" — ")[1]

    html(
        f"""
<div class="report">
<div class="label">Estimasi nilai akhir (G3) <span class="live">langsung</span></div>
<div class="gauge-wrap">
<svg viewBox="0 0 200 122" role="img" aria-label="Estimasi nilai {prediction:.2f} dari 20">
<path class="track" pathLength="100" d="M 20 100 A 80 80 0 0 1 180 100"/>
<path class="bar" pathLength="100" d="M 20 100 A 80 80 0 0 1 180 100" style="stroke:{color}; stroke-dasharray:{pct:.2f} 100"/>
<line class="tick" x1="100" y1="10" x2="100" y2="30"/>
<text x="100" y="90" text-anchor="middle" font-size="40" font-weight="800">{prediction:.2f}</text>
<text class="sub" x="100" y="108" text-anchor="middle">dari 20</text>
<text class="sub" x="20" y="118" text-anchor="middle">0</text>
<text class="sub" x="180" y="118" text-anchor="middle">20</text>
</svg>
</div>
<div class="badge-row"><span class="badge" style="background:{color}">{band}</span></div>
<div class="pills">
<span>Belajar <b>{study_short}</b></span>
<span>Absen <b>{row['absences']} hari</b></span>
<span>Gagal <b>{row['failures']}x</b></span>
<span>Ibu <b>{row['Medu']}</b></span>
<span>Ayah <b>{row['Fedu']}</b></span>
<span>Keluarga <b>{row['famsup']}</b></span>
<span>Sekolah <b>{row['schoolsup']}</b></span>
</div>
<div class="note">Estimasi dari model regresi berdasarkan pola pada dataset. Bukan nilai resmi,
bukan kepastian, dan tidak boleh menjadi satu-satunya dasar keputusan akademik.</div>
</div>
"""
    )


# ============================================================
# 7. PREDIKSI (INPUT KIRI + HASIL KANAN YANG MENEMPEL)
# ============================================================
head(
    "prediksi",
    "Prediksi",
    "Hitung estimasi nilai akhir",
    "Ubah input di kiri, hasil di kanan berubah otomatis. Coba skenario contoh untuk melihat gambaran cepat.",
)

form_col, result_col = st.columns([1.55, 1], gap="large")

with result_col:
    result_slot = st.empty()

with form_col:
    # ---- Skenario contoh ----
    html('<div class="preset-label">Coba skenario contoh (bukan data siswa nyata)</div>')
    b1, b2, b3 = st.columns(3)
    b1.markdown(f'<div class="preset-visual"><img src="{asset_data_uri("preset-average.svg")}" alt="Ilustrasi skenario rata-rata"></div>', unsafe_allow_html=True)
    b1.button("Rata-rata", on_click=apply_preset, args=("rata",), key="p_rata", use_container_width=True)
    b2.markdown(f'<div class="preset-visual"><img src="{asset_data_uri("preset-strong.svg")}" alt="Ilustrasi skenario rajin"></div>', unsafe_allow_html=True)
    b2.button("Rajin & terdukung", on_click=apply_preset, args=("rajin",), key="p_rajin", use_container_width=True)
    b3.markdown(f'<div class="preset-visual"><img src="{asset_data_uri("preset-risk.svg")}" alt="Ilustrasi skenario berisiko"></div>', unsafe_allow_html=True)
    b3.button("Berisiko", on_click=apply_preset, args=("berisiko",), key="p_risiko", use_container_width=True)

    # ---- 1. Kebiasaan belajar ----
    with st.container(border=True):
        section(
            1,
            "Kebiasaan belajar dan kehadiran",
            "Pilih kategori yang paling mendekati kebiasaan belajar siswa dalam "
            "satu minggu, bukan per hari.",
        )
        c1, c2 = st.columns(2, gap="large")
        with c1:
            studytime = st.selectbox(
                "Waktu belajar per minggu (studytime)",
                options=[1, 2, 3, 4],
                format_func=lambda v: studytime_labels[v],
                key="studytime",
            )
        with c2:
            absences = st.number_input(
                "Jumlah ketidakhadiran (absences)",
                min_value=0,
                max_value=32,
                step=1,
                key="absences",
                help="Jumlah hari siswa tidak hadir. Contoh: tidak masuk 5 hari → isi 5. "
                "Rentang 0–32 mengikuti dataset student-por.",
            )

    # ---- 2. Riwayat akademik ----
    with st.container(border=True):
        section(
            2,
            "Riwayat akademik",
            "Jumlah mata pelajaran/kelas yang pernah gagal. Angka 0 berarti tidak "
            "pernah gagal; angka 3 adalah kategori tertinggi pada dataset.",
        )
        failures = st.selectbox(
            "Jumlah kegagalan akademik sebelumnya (failures)",
            options=[0, 1, 2, 3],
            format_func=lambda v: failure_labels[v],
            key="failures",
        )

    # ---- 3. Pendidikan orang tua ----
    with st.container(border=True):
        section(
            3,
            "Tingkat pendidikan orang tua",
            "Pilih jenjang pendidikan tertinggi yang pernah dicapai. Kode 0–4 mengikuti "
            "atribut dataset UCI Student Performance.",
        )
        c1, c2 = st.columns(2, gap="large")
        with c1:
            medu = st.selectbox(
                "Pendidikan ibu (Medu)",
                options=[0, 1, 2, 3, 4],
                format_func=lambda v: education_labels[v],
                key="medu",
            )
        with c2:
            fedu = st.selectbox(
                "Pendidikan ayah (Fedu)",
                options=[0, 1, 2, 3, 4],
                format_func=lambda v: education_labels[v],
                key="fedu",
            )

    # ---- 4. Dukungan pendidikan ----
    with st.container(border=True):
        section(
            4,
            "Dukungan pendidikan",
            "Dua dukungan ini berbeda: famsup berasal dari keluarga, schoolsup berasal "
            "dari sekolah. Memilih Ya berarti dukungan ada, bukan berarti lebih baik.",
        )
        c1, c2 = st.columns(2, gap="large")
        with c1:
            famsup = st.radio(
                "Dukungan keluarga (famsup)",
                options=["yes", "no"],
                format_func=lambda v: support_labels[v],
                key="famsup",
                help="Ya: ada bantuan, perhatian, atau dorongan dari keluarga untuk belajar. "
                "Tidak: dukungan keluarga tidak tercatat/diterima dalam data.",
            )
        with c2:
            schoolsup = st.radio(
                "Dukungan sekolah (schoolsup)",
                options=["yes", "no"],
                format_func=lambda v: support_labels[v],
                key="schoolsup",
                help="Ya: siswa memperoleh dukungan tambahan dari sekolah. "
                "Tidak: tidak memperoleh atau tidak tercatat memperoleh dukungan tersebut.",
            )

    # ---- Prediksi (dihitung setiap input berubah) ----
    current = {
        "studytime": int(studytime),
        "absences": int(absences),
        "failures": int(failures),
        "Medu": int(medu),
        "Fedu": int(fedu),
        "famsup": famsup,
        "schoolsup": schoolsup,
    }
    input_data = pd.DataFrame([current], columns=FEATURES)

    prediction = None
    error_msg = None
    try:
        prediction = float(model.predict(input_data)[0])
    except Exception as exc:
        error_msg = str(exc)

    # ---- 5. Simulasi "bagaimana jika" ----
    if prediction is not None:
        with st.container(border=True):
            section(
                5,
                'Simulasi "bagaimana jika"',
                "Satu faktor diubah, faktor lain tetap seperti input di atas. Titik kuning "
                "adalah kondisi siswa saat ini. Ini menunjukkan pola yang dipelajari model, "
                "bukan bukti sebab-akibat.",
            )
            tab1, tab2, tab3 = st.tabs(["Waktu belajar", "Ketidakhadiran", "Kegagalan"])
            try:
                with tab1:
                    xs = [1, 2, 3, 4]
                    ys = predict_rows([{**current, "studytime": x} for x in xs])
                    st.altair_chart(
                        whatif_chart(xs, ys, "studytime", current["studytime"], prediction, "Kategori waktu belajar (1–4)"),
                        use_container_width=True,
                    )
                    st.caption("1: <2 jam · 2: 2–5 jam · 3: 5–10 jam · 4: >10 jam per minggu.")
                with tab2:
                    xs = list(range(0, 33))
                    ys = predict_rows([{**current, "absences": x} for x in xs])
                    st.altair_chart(
                        whatif_chart(xs, ys, "absences", current["absences"], prediction, "Jumlah ketidakhadiran (hari)"),
                        use_container_width=True,
                    )
                with tab3:
                    xs = [0, 1, 2, 3]
                    ys = predict_rows([{**current, "failures": x} for x in xs])
                    st.altair_chart(
                        whatif_chart(xs, ys, "failures", current["failures"], prediction, "Jumlah kegagalan sebelumnya"),
                        use_container_width=True,
                    )
            except Exception as exc:
                st.warning(f"Simulasi tidak dapat ditampilkan. Detail: {exc}")

        with st.expander("Lihat data yang dikirim ke model"):
            st.dataframe(input_data, use_container_width=True)
            st.caption(
                "Nilai yes/no dan kode kategori dikirim sesuai format fitur "
                "yang digunakan ketika model dilatih."
            )

# ---- Panel hasil (kanan) ----
with result_slot.container():
    if prediction is not None:
        render_result(prediction, current)
        csv_bytes = input_data.assign(G3_prediksi=round(prediction, 2)).to_csv(index=False).encode("utf-8")
        st.download_button(
            "⬇️ Unduh hasil (CSV)",
            data=csv_bytes,
            file_name="hasil_prediksi_g3.csv",
            mime="text/csv",
            use_container_width=True,
        )
    else:
        st.error(f"Prediksi gagal dilakukan. Detail kesalahan: {error_msg}")


# ============================================================
# 8. FAKTOR YANG DIGUNAKAN
# ============================================================
head(
    "faktor",
    "Faktor",
    "Tujuh variabel yang dipakai model",
    "Ringkasan arti setiap variabel dan rentang nilainya, mengikuti atribut dataset UCI Student Performance.",
)

FEATURE_INFO = [
    ("studytime.svg", "Waktu belajar", "studytime", "Perkiraan total waktu belajar siswa dalam satu minggu, bukan per hari.", "kode 1–4"),
    ("absences.svg", "Ketidakhadiran", "absences", "Jumlah hari siswa tidak hadir di sekolah.", "0–32 hari"),
    ("failures.svg", "Kegagalan akademik", "failures", "Jumlah mata pelajaran/kelas yang pernah gagal pada riwayat sebelumnya.", "kode 0–3"),
    ("mother-education.svg", "Pendidikan ibu", "Medu", "Jenjang pendidikan formal tertinggi yang dicapai ibu.", "kode 0–4"),
    ("father-education.svg", "Pendidikan ayah", "Fedu", "Jenjang pendidikan formal tertinggi yang dicapai ayah.", "kode 0–4"),
    ("family-support.svg", "Dukungan keluarga", "famsup", "Ada atau tidaknya dukungan pendidikan dari keluarga.", "yes / no"),
    ("school-support.svg", "Dukungan sekolah", "schoolsup", "Ada atau tidaknya dukungan pendidikan tambahan dari sekolah.", "yes / no"),
]
cards = "".join(
    f'<div class="card"><div class="ico"><img src="{asset_data_uri(icon_file)}" alt="Ilustrasi {name}"></div><div class="ct">{name}</div>'
    f'<p class="cd">{desc}</p><span class="tag">{code}</span><span class="tag">{rng}</span></div>'
    for icon_file, name, code, desc, rng in FEATURE_INFO
)
html(f'<div class="grid">{cards}</div>')


# ============================================================
# 9. TENTANG DATA DAN MODEL
# ============================================================
head(
    "tentang",
    "Tentang",
    "Data, model, dan batasannya",
    "Supaya hasil prediksi dibaca dengan tepat, berikut gambaran singkat dari mana angka ini berasal.",
)

metric_pills = ""
if metrics:
    metric_pills = '<div style="margin-top:.7rem">' + "".join(
        f'<span class="tag">{k.upper()} {v:.3f}</span>' for k, v in metrics.items()
    ) + "</div>"

html(
    f"""
<div class="grid">
<div class="card"><div class="ico"><img src="{asset_data_uri("dataset.svg")}" alt="Ilustrasi dataset"></div><div class="ct">Dataset</div>
<p class="cd">UCI Student Performance (berkas student-por): data siswa sekolah menengah di Portugal yang memuat kebiasaan belajar, latar keluarga, dan nilai G3 (skala 0–20).</p></div>
<div class="card"><div class="ico"><img src="{asset_data_uri("model.svg")}" alt="Ilustrasi model"></div><div class="ct">Model</div>
<p class="cd">{nama_model}. Model mempelajari hubungan antara tujuh variabel input dan nilai akhir G3, lalu menghasilkan satu angka estimasi.</p>{metric_pills}</div>
<div class="card"><div class="ico"><img src="{asset_data_uri("limitations.svg")}" alt="Ilustrasi batasan"></div><div class="ct">Batasan</div>
<ul>
<li>Hasil berupa estimasi, bukan nilai resmi.</li>
<li>Hanya memakai tujuh variabel, banyak faktor lain tidak ikut dihitung.</li>
<li>Data berasal dari Portugal, belum tentu berlaku untuk siswa di Indonesia.</li>
</ul></div>
</div>
"""
)


# ============================================================
# 10. FAQ
# ============================================================
head("faq", "FAQ", "Pertanyaan yang sering muncul")

with st.expander("Apa itu G3?"):
    st.write(
        "G3 adalah nilai akhir siswa pada dataset Student Performance, dengan skala 0 sampai 20. "
        "Aplikasi ini memperkirakan nilai tersebut dari tujuh variabel input."
    )
with st.expander("Seberapa akurat hasil prediksinya?"):
    st.write(
        "Hasilnya adalah estimasi dari pola pada data, jadi selalu ada selisih dengan nilai sebenarnya. "
        "Gunakan sebagai gambaran awal, bukan sebagai kepastian atau dasar tunggal keputusan akademik."
    )
with st.expander("Kenapa memilih “Ya” pada dukungan tidak otomatis menaikkan prediksi?"):
    st.write(
        "Model mempelajari pola dari data, bukan menilai baik atau buruknya suatu dukungan. "
        "Pilihan yes/no hanya menunjukkan ada atau tidaknya dukungan tersebut pada data siswa."
    )
with st.expander("Apakah bisa dipakai untuk siswa di Indonesia?"):
    st.write(
        "Dataset berasal dari siswa sekolah menengah di Portugal, sehingga hasilnya tidak otomatis "
        "dapat digeneralisasikan ke seluruh siswa di Indonesia."
    )
with st.expander("Apakah data yang saya masukkan disimpan?"):
    st.write(
        "Aplikasi ini tidak menyimpan input ke database. Data hanya diproses selama sesi berjalan "
        "untuk menghitung estimasi."
    )
with st.expander("Apa arti grafik pada simulasi “bagaimana jika”?"):
    st.write(
        "Grafik memperlihatkan estimasi G3 ketika satu variabel diubah dan variabel lain dibiarkan sama. "
        "Ini menggambarkan perilaku model, bukan bukti bahwa mengubah satu faktor pasti mengubah nilai siswa."
    )


# ============================================================
# 11. FOOTER
# ============================================================
html(
    f"""
<div class="footer">
<div class="cols">
<div>
<div class="fb"><img class="footer-logo" src="{BRAND_IMAGE}" alt="Logo PrediksiG3">Prediksi<span>G3</span></div>
<p>Aplikasi estimasi nilai akhir siswa berbasis model regresi, dibuat dengan Streamlit.</p>
</div>
<div>
<div class="fh">Navigasi</div>
<a href="#beranda" target="_self">Beranda</a>
<a href="#cara-kerja" target="_self">Cara kerja</a>
<a href="#prediksi" target="_self">Prediksi</a>
<a href="#faktor" target="_self">Faktor</a>
<a href="#faq" target="_self">FAQ</a>
</div>
<div>
<div class="fh">Sumber data</div>
<a href="https://doi.org/10.24432/C5TG7T" target="_blank">UCI Machine Learning Repository: Student Performance</a>
</div>
</div>
<div class="copy">Catatan: dataset berasal dari siswa sekolah menengah di Portugal. Hasil prediksi tidak otomatis dapat digeneralisasikan ke seluruh siswa di Indonesia.</div>
</div>
"""
)
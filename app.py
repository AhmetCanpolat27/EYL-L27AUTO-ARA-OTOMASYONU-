import streamlit as st
import pandas as pd
from urllib.parse import quote

st.set_page_config(
    page_title="EYLÜL 27 AUTO",
    page_icon="🚘",
    layout="wide"
)

# -----------------------------
# TEMA
# -----------------------------
if "theme_mode" not in st.session_state:
    st.session_state.theme_mode = "Koyu"

theme = st.sidebar.radio("Tema", ["Koyu", "Açık"], index=0 if st.session_state.theme_mode == "Koyu" else 1)
st.session_state.theme_mode = theme
dark_mode = theme == "Koyu"

BG = "#0a0a0a" if dark_mode else "#f5f5f5"
CARD = "#111111" if dark_mode else "#ffffff"
TEXT = "#f4f4f4" if dark_mode else "#111111"
MUTED = "#b7b7b7" if dark_mode else "#555555"
BORDER = "#2d2d2d" if dark_mode else "#dddddd"
SIDEBAR = "#0f0f0f" if dark_mode else "#ffffff"
GOLD_1 = "#d4af37"
GOLD_2 = "#f7e7a1"

st.markdown(
    f"""
    <style>
    .stApp {{
        background: {BG};
        color: {TEXT};
    }}

    section[data-testid="stSidebar"] {{
        background: {SIDEBAR};
        border-right: 1px solid {BORDER};
    }}

    .logo-wrap {{
        background: linear-gradient(135deg, #000000 0%, #111111 35%, #1b1b1b 60%, #000000 100%);
        border: 1px solid #2a2a2a;
        border-radius: 18px;
        padding: 22px 26px;
        margin-bottom: 16px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.35);
    }}

    .logo-text {{
        font-size: 34px;
        font-weight: 900;
        letter-spacing: 2px;
        text-transform: uppercase;
        line-height: 1.1;
        background: linear-gradient(180deg, {GOLD_2} 0%, {GOLD_1} 45%, #9c7724 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-shadow:
            0 1px 0 rgba(255,255,255,0.08),
            0 2px 0 rgba(0,0,0,0.25),
            0 3px 8px rgba(212,175,55,0.15);
        filter: drop-shadow(0 2px 3px rgba(0,0,0,0.55));
    }}

    .logo-sub {{
        color: #bfa25a;
        font-size: 12px;
        letter-spacing: 4px;
        margin-top: 8px;
        text-transform: uppercase;
    }}

    .section-title {{
        font-size: 22px;
        font-weight: 800;
        margin: 8px 0 14px 0;
        color: {TEXT};
    }}

    .hero-box {{
        background: linear-gradient(135deg, #050505 0%, #131313 45%, #1d1d1d 100%);
        border: 1px solid #2b2b2b;
        border-radius: 20px;
        padding: 22px;
        margin-bottom: 18px;
    }}

    .hero-title {{
        font-size: 34px;
        font-weight: 900;
        color: white;
        margin-bottom: 8px;
    }}

    .hero-desc {{
        color: #cfcfcf;
        font-size: 15px;
    }}

    .metric-box {{
        background: {CARD};
        border: 1px solid {BORDER};
        border-radius: 18px;
        padding: 14px 16px;
        text-align: center;
        box-shadow: 0 4px 14px rgba(0,0,0,0.08);
    }}

    .metric-number {{
        font-size: 24px;
        font-weight: 900;
        color: {GOLD_1};
    }}

    .metric-label {{
        font-size: 13px;
        color: {MUTED};
    }}

    .car-card {{
        background: {CARD};
        border: 1px solid {BORDER};
        border-radius: 20px;
        padding: 14px;
        box-shadow: 0 10px 22px rgba(0,0,0,0.10);
        margin-bottom: 18px;
        min-height: 100%;
    }}

    .car-image {{
        width: 100%;
        height: 180px;
        object-fit: cover;
        border-radius: 14px;
        border: 1px solid {BORDER};
        margin-bottom: 12px;
    }}

    .car-title {{
        font-size: 20px;
        font-weight: 800;
        color: {TEXT};
        margin-bottom: 6px;
    }}

    .car-price {{
        font-size: 24px;
        font-weight: 900;
        color: {GOLD_1};
        margin-bottom: 10px;
    }}

    .car-meta {{
        color: {MUTED};
        font-size: 14px;
        line-height: 1.7;
        margin-bottom: 10px;
    }}

    .badge {{
        display: inline-block;
        padding: 6px 10px;
        border-radius: 999px;
        font-size: 12px;
        font-weight: 700;
        margin-right: 6px;
        margin-bottom: 6px;
        border: 1px solid {BORDER};
        background: rgba(212,175,55,0.08);
        color: {GOLD_1};
    }}

    .contact-box {{
        background: {CARD};
        border: 1px solid {BORDER};
        border-radius: 20px;
        padding: 20px;
        margin-top: 28px;
    }}

    .contact-title {{
        font-size: 22px;
        font-weight: 800;
        margin-bottom: 12px;
    }}

    .contact-item {{
        font-size: 15px;
        color: {TEXT};
        margin-bottom: 8px;
    }}

    .small-note {{
        color: {MUTED};
        font-size: 13px;
        margin-top: 8px;
    }}

    .stSelectbox label, .stSlider label, .stTextInput label, .stRadio label {{
        font-weight: 700 !important;
    }}

    .block-container {{
        padding-top: 1.5rem;
        padding-bottom: 2rem;
    }}
    </style>
    """,
    unsafe_allow_html=True
)

# -----------------------------
# YARDIMCI FONKSİYONLAR
# -----------------------------
def svg_data_uri(title: str, subtitle: str, accent: str = "#d4af37") -> str:
    safe_title = title[:28]
    safe_subtitle = subtitle[:36]
    svg = f"""
    <svg xmlns="http://www.w3.org/2000/svg" width="800" height="420" viewBox="0 0 800 420">
      <defs>
        <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0%" stop-color="#050505"/>
          <stop offset="50%" stop-color="#1a1a1a"/>
          <stop offset="100%" stop-color="#090909"/>
        </linearGradient>
        <linearGradient id="gold" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0%" stop-color="#f7e7a1"/>
          <stop offset="50%" stop-color="{accent}"/>
          <stop offset="100%" stop-color="#8d6b1f"/>
        </linearGradient>
      </defs>
      <rect width="800" height="420" rx="28" fill="url(#bg)"/>
      <rect x="20" y="20" width="760" height="380" rx="22" fill="none" stroke="#2f2f2f" stroke-width="2"/>
      <path d="M150 270 C210 215, 300 190, 420 190 C515 190, 600 210, 660 255 L650 286 C620 286, 592 287, 560 287 C535 287, 505 287, 468 287 L330 287 C290 287, 250 287, 215 287 C192 287, 172 287, 148 286 Z" fill="#202020"/>
      <circle cx="250" cy="298" r="32" fill="#111111" stroke="url(#gold)" stroke-width="5"/>
      <circle cx="550" cy="298" r="32" fill="#111111" stroke="url(#gold)" stroke-width="5"/>
      <text x="55" y="78" font-size="40" font-weight="800" fill="url(#gold)" font-family="Arial">EYLÜL 27 AUTO</text>
      <text x="55" y="122" font-size="30" font-weight="700" fill="#f0f0f0" font-family="Arial">{safe_title}</text>
      <text x="55" y="158" font-size="20" font-weight="400" fill="#bbbbbb" font-family="Arial">{safe_subtitle}</text>
    </svg>
    """
    return "data:image/svg+xml;utf8," + quote(svg)

def format_price(value):
    return f"{int(value):,} ₺".replace(",", ".")

# -----------------------------
# ÖRNEK VERİLER
# -----------------------------
cars = [
    {
        "id": 1,
        "category": "Otomobil",
        "brand": "Volkswagen",
        "model": "Passat 1.6 TDI Impression",
        "year": 2020,
        "price": 1450000,
        "km": 92000,
        "engine": 1600,
        "fuel": "Dizel",
        "transmission": "Otomatik",
        "color": "Siyah",
        "location": "İstanbul",
        "status": "Satılık",
        "image": svg_data_uri("Volkswagen Passat", "1.6 TDI • Otomatik • Siyah"),
        "description": "Bakımlı, aile kullanımı, ekspertiz raporu hazır."
    },
    {
        "id": 2,
        "category": "SUV",
        "brand": "BMW",
        "model": "X5 xDrive30d M Sport",
        "year": 2022,
        "price": 4980000,
        "km": 38000,
        "engine": 3000,
        "fuel": "Dizel",
        "transmission": "Otomatik",
        "color": "Beyaz",
        "location": "Ankara",
        "status": "Satılık",
        "image": svg_data_uri("BMW X5", "xDrive30d M Sport • Beyaz"),
        "description": "Premium donanım, sunroof, adaptif far, deri koltuk."
    },
    {
        "id": 3,
        "category": "Arazi",
        "brand": "Mercedes-Benz",
        "model": "G 400d AMG",
        "year": 2023,
        "price": 13250000,
        "km": 12000,
        "engine": 3000,
        "fuel": "Dizel",
        "transmission": "Otomatik",
        "color": "Gri",
        "location": "İzmir",
        "status": "Satılık",
        "image": svg_data_uri("Mercedes G 400d", "AMG • Arazi • Gri"),
        "description": "Hatasız, boyasız, yüksek donanım, premium segment."
    },
    {
        "id": 4,
        "category": "Pickup",
        "brand": "Ford",
        "model": "Ranger 2.0 EcoBlue Wildtrak",
        "year": 2021,
        "price": 2140000,
        "km": 61000,
        "engine": 2000,
        "fuel": "Dizel",
        "transmission": "Otomatik",
        "color": "Turuncu",
        "location": "Bursa",
        "status": "Satılık",
        "image": svg_data_uri("Ford Ranger", "Wildtrak • Pickup • Turuncu"),
        "description": "Araziye uygun, güçlü motor, temiz kullanım."
    },
    {
        "id": 5,
        "category": "Motosiklet",
        "brand": "Yamaha",
        "model": "MT-07 ABS",
        "year": 2022,
        "price": 520000,
        "km": 9000,
        "engine": 689,
        "fuel": "Benzin",
        "transmission": "Manuel",
        "color": "Mavi",
        "location": "Antalya",
        "status": "Satılık",
        "image": svg_data_uri("Yamaha MT-07", "ABS • Mavi • 2022"),
        "description": "Düşük kilometre, çok temiz, şehir içi kullanıma uygun."
    },
    {
        "id": 6,
        "category": "Ticari Araç",
        "brand": "Fiat",
        "model": "Doblo Cargo 1.6 Multijet",
        "year": 2019,
        "price": 780000,
        "km": 144000,
        "engine": 1600,
        "fuel": "Dizel",
        "transmission": "Manuel",
        "color": "Beyaz",
        "location": "Konya",
        "status": "Satılık",
        "image": svg_data_uri("Fiat Doblo Cargo", "1.6 Multijet • Beyaz"),
        "description": "Ticari kullanıma uygun, motor yürüyen iyi durumda."
    },
    {
        "id": 7,
        "category": "Otomobil",
        "brand": "Audi",
        "model": "A4 2.0 TDI S Line",
        "year": 2021,
        "price": 2390000,
        "km": 54000,
        "engine": 2000,
        "fuel": "Dizel",
        "transmission": "Otomatik",
        "color": "Siyah",
        "location": "İstanbul",
        "status": "Satılık",
        "image": svg_data_uri("Audi A4", "S Line • Siyah • 2021"),
        "description": "Sportif görünüm, premium iç mekan, bakımları tam."
    },
    {
        "id": 8,
        "category": "SUV",
        "brand": "Toyota",
        "model": "RAV4 Hybrid Flame",
        "year": 2023,
        "price": 2875000,
        "km": 21000,
        "engine": 2500,
        "fuel": "Hybrid",
        "transmission": "Otomatik",
        "color": "Kırmızı",
        "location": "Adana",
        "status": "Satılık",
        "image": svg_data_uri("Toyota RAV4", "Hybrid • Kırmızı • 2023"),
        "description": "Ekonomik tüketim, yüksek güvenlik paketi."
    },
    {
        "id": 9,
        "category": "Otomobil",
        "brand": "Mercedes-Benz",
        "model": "C 200 AMG",
        "year": 2020,
        "price": 2680000,
        "km": 67000,
        "engine": 1500,
        "fuel": "Benzin",
        "transmission": "Otomatik",
        "color": "Gri",
        "location": "Gaziantep",
        "status": "Satıldı",
        "image": svg_data_uri("Mercedes C 200", "AMG • Gri • 2020"),
        "description": "Geniş ekran, konfor paketi, premium sürüş deneyimi."
    },
    {
        "id": 10,
        "category": "SUV",
        "brand": "Land Rover",
        "model": "Range Rover Velar",
        "year": 2022,
        "price": 7350000,
        "km": 29000,
        "engine": 2000,
        "fuel": "Benzin",
        "transmission": "Otomatik",
        "color": "Siyah",
        "location": "Muğla",
        "status": "Satılık",
        "image": svg_data_uri("Range Rover Velar", "Velar • Siyah • 2022"),
        "description": "Şık tasarım, üst segment, sorunsuz kullanım."
    }
]

df = pd.DataFrame(cars)

# -----------------------------
# LOGO
# -----------------------------
st.markdown(
    """
    <div class="logo-wrap">
        <div class="logo-text">EYLÜL 27 AUTO</div>
        <div class="logo-sub">Premium Araç Galerisi</div>
    </div>
    """,
    unsafe_allow_html=True
)

# -----------------------------
# SIDEBAR
# -----------------------------
st.sidebar.markdown("## Kategori")
category_options = ["Tümü", "Otomobil", "Arazi", "SUV", "Pickup", "Motosiklet", "Ticari Araç"]
selected_category = st.sidebar.selectbox("Kategori Seç", category_options)

filtered_brand_source = df.copy()
if selected_category != "Tümü":
    filtered_brand_source = filtered_brand_source[filtered_brand_source["category"] == selected_category]

brand_options = ["Tümü"] + sorted(filtered_brand_source["brand"].unique().tolist())

st.sidebar.markdown("## Markalar")
selected_brand = st.sidebar.selectbox("Marka Seç", brand_options)

st.sidebar.markdown("## Filtreler")
search_text = st.sidebar.text_input("Model / Başlık Ara", placeholder="Örn: Passat, X5, AMG")
km_range = st.sidebar.slider("Kilometre", 0, 300000, (0, 300000), step=5000)
engine_range = st.sidebar.slider("Motor Hacmi (cc)", 0, 5000, (0, 5000), step=100)

color_options = ["Tümü"] + sorted(df["color"].unique().tolist())
selected_color = st.sidebar.selectbox("Renk", color_options)

transmission_options = ["Tümü"] + sorted(df["transmission"].unique().tolist())
selected_transmission = st.sidebar.selectbox("Vites Türü", transmission_options)

fuel_options = ["Tümü"] + sorted(df["fuel"].unique().tolist())
selected_fuel = st.sidebar.selectbox("Yakıt Türü", fuel_options)

status_options = ["Tümü", "Satılık", "Satıldı"]
selected_status = st.sidebar.selectbox("İlan Durumu", status_options)

price_range = st.sidebar.slider(
    "Fiyat Aralığı (₺)",
    int(df["price"].min()),
    int(df["price"].max()),
    (int(df["price"].min()), int(df["price"].max())),
    step=50000
)

# -----------------------------
# FİLTRELEME
# -----------------------------
result = df.copy()

if selected_category != "Tümü":
    result = result[result["category"] == selected_category]

if selected_brand != "Tümü":
    result = result[result["brand"] == selected_brand]

if search_text.strip():
    q = search_text.strip().lower()
    result = result[
        result["model"].str.lower().str.contains(q) |
        result["brand"].str.lower().str.contains(q) |
        result["category"].str.lower().str.contains(q)
    ]

result = result[(result["km"] >= km_range[0]) & (result["km"] <= km_range[1])]
result = result[(result["engine"] >= engine_range[0]) & (result["engine"] <= engine_range[1])]
result = result[(result["price"] >= price_range[0]) & (result["price"] <= price_range[1])]

if selected_color != "Tümü":
    result = result[result["color"] == selected_color]

if selected_transmission != "Tümü":
    result = result[result["transmission"] == selected_transmission]

if selected_fuel != "Tümü":
    result = result[result["fuel"] == selected_fuel]

if selected_status != "Tümü":
    result = result[result["status"] == selected_status]

# -----------------------------
# HERO / ÜST ALAN
# -----------------------------
st.markdown(
    """
    <div class="hero-box">
        <div class="hero-title">Premium Araç Deneyimi</div>
        <div class="hero-desc">
            Otomobil, SUV, arazi, pickup, motosiklet ve ticari araç ilanlarını modern arayüzle keşfet.
            Kategori, marka, kilometre, motor hacmi, renk, vites ve fiyat filtreleriyle aradığın aracı kolayca bul.
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

m1, m2, m3, m4 = st.columns(4)
with m1:
    st.markdown(
        f"""
        <div class="metric-box">
            <div class="metric-number">{len(df)}</div>
            <div class="metric-label">Toplam İlan</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with m2:
    st.markdown(
        f"""
        <div class="metric-box">
            <div class="metric-number">{len(df[df["status"] == "Satılık"])}</div>
            <div class="metric-label">Satılık Araç</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with m3:
    st.markdown(
        f"""
        <div class="metric-box">
            <div class="metric-number">{len(df["brand"].unique())}</div>
            <div class="metric-label">Marka</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with m4:
    st.markdown(
        f"""
        <div class="metric-box">
            <div class="metric-number">{len(result)}</div>
            <div class="metric-label">Filtre Sonucu</div>
        </div>
        """,
        unsafe_allow_html=True
    )

st.markdown('<div class="section-title">Araç İlanları</div>', unsafe_allow_html=True)

# -----------------------------
# KARTLAR
# -----------------------------
if result.empty:
    st.warning("Bu filtrelere uygun araç bulunamadı.")
else:
    cols = st.columns(3)
    for i, (_, car) in enumerate(result.iterrows()):
        with cols[i % 3]:
            st.markdown('<div class="car-card">', unsafe_allow_html=True)
            st.image(car["image"], use_container_width=True)

            st.markdown(f'<div class="car-title">{car["brand"]} {car["model"]}</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="car-price">{format_price(car["price"])}</div>', unsafe_allow_html=True)

            badges = f"""
            <span class="badge">{car["category"]}</span>
            <span class="badge">{car["fuel"]}</span>
            <span class="badge">{car["transmission"]}</span>
            <span class="badge">{car["status"]}</span>
            """
            st.markdown(badges, unsafe_allow_html=True)

            st.markdown(
                f"""
                <div class="car-meta">
                    <b>Yıl:</b> {car["year"]}<br>
                    <b>KM:</b> {int(car["km"]):,} km<br>
                    <b>Motor:</b> {car["engine"]} cc<br>
                    <b>Renk:</b> {car["color"]}<br>
                    <b>Konum:</b> {car["location"]}
                </div>
                """.replace(",", "."),
                unsafe_allow_html=True
            )

            with st.expander("Detayları Gör"):
                st.write(car["description"])
                st.write(f"**Kategori:** {car['category']}")
                st.write(f"**Marka:** {car['brand']}")
                st.write(f"**Model:** {car['model']}")
                st.write(f"**Yıl:** {car['year']}")
                st.write(f"**Fiyat:** {format_price(car['price'])}")
                st.write(f"**Kilometre:** {int(car['km']):,} km".replace(",", "."))
                st.write(f"**Motor Hacmi:** {car['engine']} cc")
                st.write(f"**Yakıt:** {car['fuel']}")
                st.write(f"**Vites:** {car['transmission']}")
                st.write(f"**Renk:** {car['color']}")
                st.write(f"**Durum:** {car['status']}")
                st.write(f"**Konum:** {car['location']}")

            st.markdown('</div>', unsafe_allow_html=True)

# -----------------------------
# İLETİŞİM
# -----------------------------
st.markdown(
    """
    <div class="contact-box">
        <div class="contact-title">İletişim Bilgileri</div>
        <div class="contact-item"><b>Galeri Adı:</b> EYLÜL 27 AUTO</div>
        <div class="contact-item"><b>Telefon:</b> +90 5XX XXX XX XX</div>
        <div class="contact-item"><b>E-posta:</b> info@eylul27auto.com</div>
        <div class="contact-item"><b>Adres:</b> İstanbul / Türkiye</div>
        <div class="contact-item"><b>Çalışma Saatleri:</b> Pazartesi - Cumartesi | 09:00 - 19:00</div>
        <div class="small-note">
            Bu sürüm, tanıtım ve portföy amaçlı hazırlanmış örnek ilan arayüzüdür.
            Gerçek veritabanı, admin paneli ve ilan ekleme sistemi daha sonra eklenebilir.
        </div>
    </div>
    """,
    unsafe_allow_html=True
)
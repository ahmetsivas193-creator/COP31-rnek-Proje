import pandas as pd
import streamlit as st

from veri_katmani import (
    FOSIL_SUTUNLAR,
    KITA_ADAYLARI,
    YENILENEBILIR_SUTUNLAR,
    canli_hava_verisi_cek,
    il_ilcelerini_getir,
    kita_ulkelerini_getir,
    konum_koordinat_coz,
    ulke_illerini_getir,
    yerel_veri_yukle,
)

st.set_page_config(
    page_title="COP31 Ulusal Temiz Enerji & Dönüşüm Platformu",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }

    .stApp {
        background:
            radial-gradient(circle at 12% 8%, rgba(16, 185, 129, 0.14), transparent 36%),
            radial-gradient(circle at 88% 12%, rgba(14, 165, 233, 0.12), transparent 38%),
            linear-gradient(180deg, #071117 0%, #0b1922 52%, #081218 100%);
        color: #eef6f4;
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, rgba(11, 25, 34, 0.96) 0%, rgba(8, 18, 25, 0.98) 100%);
        border-right: 1px solid rgba(52, 211, 153, 0.18);
    }

    .hero-kart {
        position: relative;
        padding: 1.45rem 1.7rem;
        border-radius: 18px;
        background: linear-gradient(125deg, rgba(13, 47, 42, 0.92) 0%, rgba(14, 68, 62, 0.86) 52%, rgba(12, 49, 74, 0.90) 100%);
        border: 1px solid rgba(52, 211, 153, 0.30);
        box-shadow: 0 18px 40px rgba(0, 0, 0, 0.35), inset 0 1px 0 rgba(255, 255, 255, 0.12);
        margin-bottom: 1.15rem;
    }

    .hero-rozet {
        display: inline-block;
        padding: 0.25rem 0.7rem;
        border-radius: 999px;
        font-size: 0.74rem;
        font-weight: 700;
        letter-spacing: 0.06em;
        text-transform: uppercase;
        color: #6ee7b7;
        background: rgba(16, 185, 129, 0.16);
        border: 1px solid rgba(110, 231, 183, 0.32);
        margin-bottom: 0.55rem;
    }

    .hero-kart h1 {
        margin: 0;
        font-size: 1.85rem;
        font-weight: 800;
        letter-spacing: -0.02em;
        color: #ffffff;
    }

    .hero-kart p {
        margin: 0.4rem 0 0 0;
        font-size: 0.95rem;
        color: #cce7e0;
    }

    [data-testid="stMetric"] {
        background: rgba(15, 31, 41, 0.78);
        border: 1px solid rgba(148, 163, 184, 0.18);
        border-radius: 14px;
        padding: 0.85rem 1rem;
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.22);
        transition: transform 0.18s ease, border-color 0.18s ease;
    }

    [data-testid="stMetric"]:hover {
        transform: translateY(-2px);
        border-color: rgba(52, 211, 153, 0.45);
    }

    [data-testid="stMetricValue"] {
        color: #ffffff !important;
        font-weight: 700 !important;
    }

    [data-testid="stMetricLabel"] {
        color: #9fb8c4 !important;
        font-weight: 600 !important;
    }

    div[role="radiogroup"] {
        background: rgba(13, 27, 36, 0.75);
        padding: 0.55rem 0.75rem;
        border-radius: 14px;
        border: 1px solid rgba(52, 211, 153, 0.16);
        margin-bottom: 0.7rem;
    }

    button[data-baseweb="tab"] {
        border-radius: 10px 10px 0 0 !important;
        font-weight: 600 !important;
        padding: 0.55rem 0.95rem !important;
    }

    button[data-baseweb="tab"][aria-selected="true"] {
        background: rgba(16, 185, 129, 0.16) !important;
        color: #6ee7b7 !important;
    }

    .konum-karti {
        background: rgba(16, 185, 129, 0.09);
        border: 1px solid rgba(52, 211, 153, 0.25);
        border-radius: 12px;
        padding: 0.65rem 0.8rem;
        font-size: 0.83rem;
        color: #d1fae5;
        margin: 0.5rem 0 0.85rem 0;
    }

    .stDownloadButton button {
        width: 100%;
        border-radius: 11px !important;
        background: linear-gradient(90deg, #059669 0%, #0d9488 100%) !important;
        color: #ffffff !important;
        font-weight: 700 !important;
        border: none !important;
        padding: 0.55rem 1rem !important;
    }

    .stDownloadButton button:hover {
        filter: brightness(1.08);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero-kart">
        <div class="hero-rozet">COP31 İklim & Temiz Enerji Komuta Paneli</div>
        <h1>⚡ Ulusal & Küresel Temiz Enerji Dönüşüm Platformu</h1>
        <p>Gerçek Zamanlı Meteorolojik Akış • Hiyerarşik Dünya-Kıta-Ülke-İl-İlçe Seçimi • 36 Etkileşimli Simülasyon Sekmesi</p>
    </div>
    """,
    unsafe_allow_html=True,
)

try:
    df = yerel_veri_yukle()
except Exception as exc:
    st.error(f"Yerel veri yüklenirken sorun oluştu: {exc}")
    st.stop()

with st.sidebar:
    st.markdown("### 🌐 Konum & Veri Kontrolü")
    canli_mod = st.toggle("Canlı Hava/Güneş/Rüzgâr Akışı", value=True)

    st.radio("Temel Kapsam", ["Dünya"], index=0, horizontal=True)

    kita_secenekleri = ["İsteğe Bağlı (Seçilmedi)"] + KITA_ADAYLARI
    secili_kita_raw = st.selectbox("1. Kıta (İsteğe Bağlı)", kita_secenekleri, index=1)
    secili_kita = None if secili_kita_raw == "İsteğe Bağlı (Seçilmedi)" else secili_kita_raw

    secili_ulke = None
    secili_il = None
    secili_ilce = None

    if secili_kita:
        ulkeler = kita_ulkelerini_getir(secili_kita)
        ulke_secenekleri = ["İsteğe Bağlı (Seçilmedi)"] + ulkeler
        varsayilan_ulke_idx = ulke_secenekleri.index("Türkiye") if "Türkiye" in ulke_secenekleri else 0
        secili_ulke_raw = st.selectbox("2. Ülke (İsteğe Bağlı)", ulke_secenekleri, index=varsayilan_ulke_idx)
        secili_ulke = None if secili_ulke_raw == "İsteğe Bağlı (Seçilmedi)" else secili_ulke_raw

    if secili_kita and secili_ulke:
        iller = ulke_illerini_getir(secili_kita, secili_ulke)
        il_secenekleri = ["İsteğe Bağlı (Seçilmedi)"] + iller
        varsayilan_il_idx = il_secenekleri.index("İstanbul") if "İstanbul" in il_secenekleri else 0
        secili_il_raw = st.selectbox("3. İl / Eyalet (İsteğe Bağlı)", il_secenekleri, index=varsayilan_il_idx)
        secili_il = None if secili_il_raw == "İsteğe Bağlı (Seçilmedi)" else secili_il_raw

    if secili_kita and secili_ulke and secili_il:
        ilceler = il_ilcelerini_getir(secili_kita, secili_ulke, secili_il)
        ilce_secenekleri = ["İsteğe Bağlı (Seçilmedi)"] + ilceler
        secili_ilce_raw = st.selectbox("4. İlçe / Alt Bölge (İsteğe Bağlı)", ilce_secenekleri, index=0)
        secili_ilce = None if secili_ilce_raw == "İsteğe Bağlı (Seçilmedi)" else secili_ilce_raw

    enlem, boylam, konum_etiketi, konum_kaynagi = konum_koordinat_coz(
        secili_kita, secili_ulke, secili_il, secili_ilce
    )
    st.markdown(
        f"""
        <div class="konum-karti">
            <strong>Aktif Konum:</strong> {konum_etiketi}<br>
            <strong>Koordinat:</strong> {enlem:.2f}°, {boylam:.2f}°<br>
            <strong>Kaynak:</strong> {konum_kaynagi}
        </div>
        """,
        unsafe_allow_html=True,
    )

    yillar = sorted(df["yil"].unique().tolist())
    secili_yillar = st.multiselect("Analiz Yılları", options=yillar, default=yillar)
    if not secili_yillar:
        secili_yillar = yillar

    fdf_indirme = df[df["yil"].isin(secili_yillar)]
    st.download_button(
        label="⬇️ Seçili Veriyi CSV İndir",
        data=fdf_indirme.head(5000).to_csv(index=False).encode("utf-8"),
        file_name="cop31_secili_enerji_verisi.csv",
        mime="text/csv",
    )

fdf = df[df["yil"].isin(secili_yillar)].copy()
saat_df = fdf.groupby("saat")[
    YENILENEBILIR_SUTUNLAR
    + FOSIL_SUTUNLAR
    + [
        "consumption_MWh",
        "total_generation_MWh",
        "yenilenebilir_MWh",
        "fosil_MWh",
        "yenilenebilir_pay_pct",
        "net_denge_MWh",
        "karbon_indeksi",
        "waste_heat",
        "TRY/MWh",
        "USD/MWh",
        "EUR/MWh",
    ]
].mean()
ay_df = fdf.groupby("ay")[["yenilenebilir_MWh", "fosil_MWh", "solar", "wind", "consumption_MWh"]].mean()
yil_df = fdf.groupby("yil")[["yenilenebilir_MWh", "fosil_MWh", "yenilenebilir_pay_pct", "consumption_MWh"]].mean()

canli_df, canli_durum = (None, "Yerel şebeke verisi modu seçili.")
if canli_mod:
    canli_df, canli_durum = canli_hava_verisi_cek(enlem, boylam, konum_etiketi)

ort_yen_pay = float(fdf["yenilenebilir_pay_pct"].mean())
k1, k2, k3, k4 = st.columns(4)
k1.metric("🌱 Ortalama Yenilenebilir Pay", f"%{ort_yen_pay:.2f}", "COP31 Hedef: %35.00")
k2.metric("⚡ Ortalama Saatlik Tüketim", f"{fdf['consumption_MWh'].mean():,.1f} MWh")
k3.metric("🏭 Karbon Yoğunluğu İndeksi", f"{fdf['karbon_indeksi'].mean():.1f} puan")
k4.metric("🕒 İncelenen Saat Kaydı", f"{len(fdf):,}")

st.progress(
    min(1.0, max(0.0, ort_yen_pay / 35.0)),
    text=f"COP31 %35 Temiz Pay İlerleme Göstergesi • Mevcut Ortalama: %{ort_yen_pay:.2f}",
)
st.caption(f"📡 {canli_durum}")


def metrik_ucusu(items):
    cols = st.columns(len(items))
    for col, (baslik, deger) in zip(cols, items):
        col.metric(baslik, deger)


KATEGORILER = {
    "1. Genel Bakış & COP31": [
        "COP31 %35 Hedef Takibi",
        "Saatlik Enerji Profili",
        "Aylık Mevsimsel Eğilim",
        "Yıllık Dönüşüm Trendi",
        "Karbon Yoğunluğu Seyri",
        "Üretim-Tüketim Dengesi",
    ],
    "2. Güneş Enerjisi (Solar)": [
        "Saatlik Güneş Üretimi",
        "Okul Çatısı Güneş Hesabı",
        "Panel Verimi Senaryosu",
        "Güneş-Batarya Depolama",
        "Aylık Güneş Performansı",
        "Canlı Güneş Radyasyonu",
    ],
    "3. Rüzgâr Enerjisi (Wind)": [
        "Saatlik Rüzgâr Üretimi",
        "Gündüz vs Gece Rüzgârı",
        "Rüzgâr Kapasite Simülasyonu",
        "Güneş + Rüzgâr Hibrit",
        "Aylık Rüzgâr Profili",
        "Canlı Rüzgâr Hızı",
    ],
    "4. Diğer Temiz Kaynaklar": [
        "Hidroelektrik (Baraj/Akarsu)",
        "Jeotermal Baz Yük",
        "Biyokütle ve Atık Isı",
        "Yenilenebilir Kaynak Karması",
        "Fosil vs Yenilenebilir",
        "Fosil Yakıt Azaltım Etkisi",
    ],
    "5. Tüketim, En Temiz Saat & Maliyet": [
        "En Temiz Saatler Uyarısı",
        "Pik Saat Yük Kaydırma",
        "Tüketim-Yenilenebilir Farkı",
        "Elektrik Fiyatı (TRY/MWh)",
        "Döviz Bazlı Fiyat (USD/EUR)",
        "Okul Karbon Ayak İzi",
    ],
    "6. Senaryo Lab & Veri Gezgini": [
        "Yenilenebilir Pay Simülatörü",
        "2030/2035 Projeksiyonu",
        "Haftanın Günleri Analizi",
        "Veri Kalitesi & Eksik Denetim",
        "Canlı Bulut & Sıcaklık",
        "Ham Veri Önizleme",
    ],
}

secili_kategori = st.radio(
    "Ana Modül Grubu (6 Grup × 6 Sekme = 36 Sekme)",
    list(KATEGORILER.keys()),
    horizontal=True,
)
sekme_adlari = KATEGORILER[secili_kategori]
sekmeler = st.tabs(sekme_adlari)


def sekme_render(sekme_adi, idx):
    sol, sag = st.columns([1.15, 2.25])

    with sol:
        st.markdown("#### 🎛️ Değişken Ayarları")

        if sekme_adi == "COP31 %35 Hedef Takibi":
            hedef_pct = st.slider("Hedef Temiz Pay (%)", 20, 80, 35, 1, key=f"h_{idx}")
            ek_artis = st.slider("Yıllık Ek Artış Puanı (%)", -10, 30, 0, 1, key=f"ea_{idx}")
            seri = (yil_df["yenilenebilir_pay_pct"] + ek_artis).clip(0, 100)
            metrik_ucusu([("Ort. Pay", f"%{seri.mean():.2f}"), ("Hedef", f"%{hedef_pct}"), ("Hedef Üstü Yıl", f"{int((seri >= hedef_pct).sum())}/{len(seri)}")])
            with sag:
                st.line_chart(pd.DataFrame({"Yenilenebilir Pay (%)": seri, "Hedef (%)": hedef_pct}))

        elif sekme_adi == "Saatlik Enerji Profili":
            bas_saat, bit_saat = st.slider("Saat Aralığı", 0, 23, (0, 23), key=f"sa_{idx}")
            carpan_yen = st.slider("Yenilenebilir Çarpanı", 0.5, 2.5, 1.0, 0.1, key=f"cy_{idx}")
            dilim = saat_df.loc[bas_saat:bit_saat].copy()
            dilim["Yenilenebilir (MWh)"] = dilim["yenilenebilir_MWh"] * carpan_yen
            dilim["Fosil (MWh)"] = dilim["fosil_MWh"]
            metrik_ucusu([("Ort. Yenilenebilir", f"{dilim['Yenilenebilir (MWh)'].mean():,.1f}"), ("Ort. Fosil", f"{dilim['Fosil (MWh)'].mean():,.1f}"), ("Pik Saat", f"{int(dilim['Yenilenebilir (MWh)'].idxmax()):02d}:00")])
            with sag:
                st.line_chart(dilim[["Yenilenebilir (MWh)", "Fosil (MWh)"]])

        elif sekme_adi == "Aylık Mevsimsel Eğilim":
            ay_sayisi = st.slider("Gösterilecek Ay Sayısı (1-12)", 1, 12, 12, key=f"as_{idx}")
            fos_oran = st.slider("Fosil Azaltım Oranı (%)", 0, 70, 0, 5, key=f"fa_{idx}") / 100.0
            d = ay_df.iloc[:ay_sayisi][["yenilenebilir_MWh", "fosil_MWh"]].copy()
            d["fosil_MWh"] = d["fosil_MWh"] * (1.0 - fos_oran)
            d.columns = ["Yenilenebilir (MWh)", "Fosil (MWh)"]
            metrik_ucusu([("En Yüksek Ay", f"{int(d['Yenilenebilir (MWh)'].idxmax())}. Ay"), ("Ort. Yenilenebilir", f"{d['Yenilenebilir (MWh)'].mean():,.1f}"), ("Ort. Fosil", f"{d['Fosil (MWh)'].mean():,.1f}")])
            with sag:
                st.bar_chart(d)

        elif sekme_adi == "Yıllık Dönüşüm Trendi":
            buyume = st.slider("Yıllık Temiz Büyüme Çarpanı", 0.5, 2.0, 1.0, 0.1, key=f"yb_{idx}")
            d = pd.DataFrame({"Yenilenebilir (MWh)": yil_df["yenilenebilir_MWh"] * buyume})
            metrik_ucusu([("Toplam Ort.", f"{d['Yenilenebilir (MWh)'].sum():,.1f}"), ("En Yüksek Yıl", f"{int(d['Yenilenebilir (MWh)'].idxmax())}"), ("Maks. Ort.", f"{d['Yenilenebilir (MWh)'].max():,.1f}")])
            with sag:
                st.bar_chart(d)

        elif sekme_adi == "Karbon Yoğunluğu Seyri":
            fosil_em = st.slider("Fosil Emisyon Katsayısı", 300, 1000, 680, 20, key=f"fe_{idx}")
            yen_em = st.slider("Yenilenebilir Emisyon Katsayısı", 5, 120, 35, 5, key=f"ye_{idx}")
            indeks = ((saat_df["fosil_MWh"] * fosil_em + saat_df["yenilenebilir_MWh"] * yen_em) / (saat_df["fosil_MWh"] + saat_df["yenilenebilir_MWh"]).replace(0, 1))
            metrik_ucusu([("Ort. İndeks", f"{indeks.mean():.1f}"), ("En Temiz Saat", f"{int(indeks.idxmin()):02d}:00"), ("En Yüksek Saat", f"{int(indeks.idxmax()):02d}:00")])
            with sag:
                st.line_chart(pd.DataFrame({"Karbon İndeksi": indeks}))

        elif sekme_adi == "Üretim-Tüketim Dengesi":
            talep_deg = st.slider("Talep Değişimi (%)", -30, 40, 0, 5, key=f"td_{idx}") / 100.0
            d = pd.DataFrame({"Toplam Üretim (MWh)": saat_df["total_generation_MWh"], "Tüketim (MWh)": saat_df["consumption_MWh"] * (1.0 + talep_deg)})
            fark = d["Toplam Üretim (MWh)"] - d["Tüketim (MWh)"]
            metrik_ucusu([("Ort. Üretim", f"{d['Toplam Üretim (MWh)'].mean():,.1f}"), ("Ort. Tüketim", f"{d['Tüketim (MWh)'].mean():,.1f}"), ("Ort. Fark", f"{fark.mean():+,.1f}")])
            with sag:
                st.line_chart(d)

        elif sekme_adi == "Saatlik Güneş Üretimi":
            kap_carpan = st.slider("Güneş Kapasite Çarpanı", 0.2, 3.0, 1.0, 0.1, key=f"gc_{idx}")
            d = pd.DataFrame({"Güneş (MWh)": saat_df["solar"] * kap_carpan})
            metrik_ucusu([("Pik Saat", f"{int(d['Güneş (MWh)'].idxmax()):02d}:00"), ("Pik Üretim", f"{d['Güneş (MWh)'].max():,.1f}"), ("24s Toplam", f"{d['Güneş (MWh)'].sum():,.1f}")])
            with sag:
                st.bar_chart(d)

        elif sekme_adi == "Okul Çatısı Güneş Hesabı":
            m2 = st.slider("Çatı Alanı (m²)", 10, 5000, 250, 10, key=f"cm_{idx}")
            verim = st.slider("Panel Verimi (%)", 10, 28, 19, 1, key=f"pv_{idx}") / 100.0
            gunes_saat_etkisi = st.slider("Güneşlenme Verim Katsayısı", 0.5, 1.5, 1.0, 0.05, key=f"gs_{idx}")
            kwh = saat_df["solar"] * m2 * verim * gunes_saat_etkisi * 1000
            en3 = list(kwh.sort_values(ascending=False).head(3).index)
            metrik_ucusu([("Günlük kWh", f"{kwh.sum():,.1f}"), ("En İyi 3 Saat", ", ".join(f"{s:02d}" for s in en3)), ("Saatlik Pik", f"{kwh.max():,.2f} kWh")])
            with sag:
                st.bar_chart(pd.DataFrame({"Saatlik Üretim (kWh)": kwh}))

        elif sekme_adi == "Panel Verimi Senaryosu":
            m2_s = st.slider("Çatı Alanı (m²)", 50, 3000, 300, 50, key=f"pvs_{idx}")
            v_dusuk = st.slider("Düşük Verim (%)", 10, 20, 15, 1, key=f"vd_{idx}") / 100.0
            v_yuksek = st.slider("Yüksek Verim (%)", 18, 30, 23, 1, key=f"vy_{idx}") / 100.0
            d = pd.DataFrame({f"%{int(v_dusuk*100)} Verim (kWh)": saat_df["solar"] * m2_s * v_dusuk * 1000, f"%{int(v_yuksek*100)} Verim (kWh)": saat_df["solar"] * m2_s * v_yuksek * 1000})
            metrik_ucusu([("Düşük Günlük", f"{d.iloc[:,0].sum():,.1f} kWh"), ("Yüksek Günlük", f"{d.iloc[:,1].sum():,.1f} kWh"), ("Günlük Fark", f"{(d.iloc[:,1].sum()-d.iloc[:,0].sum()):+,.1f} kWh")])
            with sag:
                st.line_chart(d)

        elif sekme_adi == "Güneş-Batarya Depolama":
            m2_b = st.slider("Çatı Alanı (m²)", 50, 3000, 250, 50, key=f"m2b_{idx}")
            bat_kwh = st.slider("Batarya Kapasitesi (kWh)", 0, 2000, 200, 25, key=f"bk_{idx}")
            uretim = saat_df["solar"] * m2_b * 0.19 * 1000
            depolanan = uretim.clip(upper=bat_kwh / 4.0 if bat_kwh > 0 else 0.0)
            metrik_ucusu([("Günlük Güneş", f"{uretim.sum():,.1f} kWh"), ("Depolanan", f"{depolanan.sum():,.1f} kWh"), ("Depolama %", f"%{(depolanan.sum()/max(uretim.sum(),1e-6)*100):.1f}")])
            with sag:
                st.line_chart(pd.DataFrame({"Güneş Üretimi (kWh)": uretim, "Depolanan (kWh)": depolanan}))

        elif sekme_adi == "Aylık Güneş Performansı":
            g_carpan = st.slider("Güneş Çarpanı", 0.5, 2.5, 1.0, 0.1, key=f"ag_{idx}")
            d = pd.DataFrame({"Aylık Güneş (MWh)": ay_df["solar"] * g_carpan})
            metrik_ucusu([("En Güneşli Ay", f"{int(d['Aylık Güneş (MWh)'].idxmax())}. Ay"), ("En Düşük Ay", f"{int(d['Aylık Güneş (MWh)'].idxmin())}. Ay"), ("Aylık Ort.", f"{d['Aylık Güneş (MWh)'].mean():,.1f}")])
            with sag:
                st.bar_chart(d)

        elif sekme_adi == "Canlı Güneş Radyasyonu":
            r_carpan = st.slider("Radyasyon Verim Faktörü", 0.3, 1.5, 1.0, 0.05, key=f"rc_{idx}")
            if canli_df is not None:
                c = canli_df.groupby("saat")["gunes_radyasyonu_Wm2"].mean() * r_carpan
                metrik_ucusu([("Konum", konum_etiketi), ("Ort. W/m²", f"{c.mean():.1f}"), ("Pik W/m²", f"{c.max():.1f}")])
                with sag:
                    st.line_chart(pd.DataFrame({f"{konum_etiketi} Radyasyon (W/m²)": c}))
            else:
                c = saat_df["solar"] * r_carpan
                metrik_ucusu([("Mod", "Yerel Yedek"), ("Ort. MWh", f"{c.mean():,.1f}"), ("Pik MWh", f"{c.max():,.1f}")])
                with sag:
                    st.line_chart(pd.DataFrame({"Yerel Güneş (MWh)": c}))

        elif sekme_adi == "Saatlik Rüzgâr Üretimi":
            r_kats = st.slider("Rüzgâr Çarpanı", 0.5, 2.5, 1.0, 0.1, key=f"rk_{idx}")
            d = pd.DataFrame({"Rüzgâr (MWh)": saat_df["wind"] * r_kats})
            metrik_ucusu([("Pik Saat", f"{int(d['Rüzgâr (MWh)'].idxmax()):02d}:00"), ("Saatlik Ort.", f"{d['Rüzgâr (MWh)'].mean():,.1f}"), ("Pik Üretim", f"{d['Rüzgâr (MWh)'].max():,.1f}")])
            with sag:
                st.line_chart(d)

        elif sekme_adi == "Gündüz vs Gece Rüzgârı":
            gece_ek = st.slider("Gece Rüzgâr Artışı (%)", -20, 60, 0, 5, key=f"ge_{idx}") / 100.0
            gece_mi = fdf["saat"].isin([20, 21, 22, 23, 0, 1, 2, 3, 4, 5])
            g_val = float(fdf.loc[~gece_mi, "wind"].mean())
            n_val = float(fdf.loc[gece_mi, "wind"].mean()) * (1.0 + gece_ek)
            d = pd.DataFrame({"Ortalama Rüzgâr (MWh)": [g_val, n_val]}, index=["Gündüz (06-19)", "Gece (20-05)"])
            metrik_ucusu([("Gündüz", f"{g_val:,.1f}"), ("Gece", f"{n_val:,.1f}"), ("Fark", f"{n_val-g_val:+,.1f}")])
            with sag:
                st.bar_chart(d)

        elif sekme_adi == "Rüzgâr Kapasite Simülasyonu":
            turbin_sayisi = st.slider("Ek Türbin Kapasite Çarpanı", 0.5, 3.0, 1.2, 0.1, key=f"ts_{idx}")
            d = pd.DataFrame({"Mevcut Rüzgâr": saat_df["wind"], "Simüle Rüzgâr": saat_df["wind"] * turbin_sayisi})
            metrik_ucusu([("Mevcut Ort.", f"{d['Mevcut Rüzgâr'].mean():,.1f}"), ("Simüle Ort.", f"{d['Simüle Rüzgâr'].mean():,.1f}"), ("Net Kazanç", f"{(d['Simüle Rüzgâr'].mean()-d['Mevcut Rüzgâr'].mean()):+,.1f}")])
            with sag:
                st.line_chart(d)

        elif sekme_adi == "Güneş + Rüzgâr Hibrit":
            g_ag = st.slider("Güneş Ağırlığı", 0.2, 2.5, 1.0, 0.1, key=f"ga_{idx}")
            r_ag = st.slider("Rüzgâr Ağırlığı", 0.2, 2.5, 1.0, 0.1, key=f"ra_{idx}")
            hibrit = saat_df["solar"] * g_ag + saat_df["wind"] * r_ag
            metrik_ucusu([("Hibrit Ort.", f"{hibrit.mean():,.1f}"), ("Hibrit Pik", f"{hibrit.max():,.1f}"), ("Pik Saat", f"{int(hibrit.idxmax()):02d}:00")])
            with sag:
                st.area_chart(pd.DataFrame({"Hibrit Temiz Üretim (MWh)": hibrit}))

        elif sekme_adi == "Aylık Rüzgâr Profili":
            ar_carpan = st.slider("Aylık Rüzgâr Çarpanı", 0.5, 2.5, 1.0, 0.1, key=f"arc_{idx}")
            d = pd.DataFrame({"Aylık Rüzgâr (MWh)": ay_df["wind"] * ar_carpan})
            metrik_ucusu([("En Rüzgârlı Ay", f"{int(d['Aylık Rüzgâr (MWh)'].idxmax())}. Ay"), ("En Düşük Ay", f"{int(d['Aylık Rüzgâr (MWh)'].idxmin())}. Ay"), ("Aylık Ort.", f"{d['Aylık Rüzgâr (MWh)'].mean():,.1f}")])
            with sag:
                st.bar_chart(d)

        elif sekme_adi == "Canlı Rüzgâr Hızı":
            hiz_carpan = st.slider("Rüzgâr Hızı Ölçeği", 0.5, 1.8, 1.0, 0.05, key=f"hc_{idx}")
            if canli_df is not None:
                c = canli_df.groupby("saat")["ruzgar_hizi_kmh"].mean() * hiz_carpan
                metrik_ucusu([("Konum", konum_etiketi), ("Ort. km/s", f"{c.mean():.1f}"), ("Maks. km/s", f"{c.max():.1f}")])
                with sag:
                    st.line_chart(pd.DataFrame({f"{konum_etiketi} Rüzgâr (km/s)": c}))
            else:
                c = saat_df["wind"] * hiz_carpan
                metrik_ucusu([("Mod", "Yerel Yedek"), ("Ort. MWh", f"{c.mean():,.1f}"), ("Maks. MWh", f"{c.max():,.1f}")])
                with sag:
                    st.line_chart(pd.DataFrame({"Yerel Rüzgâr (MWh)": c}))

        elif sekme_adi == "Hidroelektrik (Baraj/Akarsu)":
            baraj_k = st.slider("Barajlı Hidro Çarpanı", 0.3, 2.0, 1.0, 0.1, key=f"bkd_{idx}")
            akarsu_k = st.slider("Akarsu Hidro Çarpanı", 0.3, 2.0, 1.0, 0.1, key=f"akd_{idx}")
            d = pd.DataFrame({"Barajlı Hidro": saat_df["hydro_dam"] * baraj_k, "Akarsu Hidro": saat_df["hydro_river"] * akarsu_k})
            metrik_ucusu([("Baraj Ort.", f"{d['Barajlı Hidro'].mean():,.1f}"), ("Akarsu Ort.", f"{d['Akarsu Hidro'].mean():,.1f}"), ("Toplam Ort.", f"{(d['Barajlı Hidro']+d['Akarsu Hidro']).mean():,.1f}")])
            with sag:
                st.line_chart(d)

        elif sekme_adi == "Jeotermal Baz Yük":
            jeo_k = st.slider("Jeotermal Kapasite Çarpanı", 0.5, 2.5, 1.0, 0.1, key=f"jk_{idx}")
            d = pd.DataFrame({"Jeotermal (MWh)": saat_df["geothermal"] * jeo_k})
            metrik_ucusu([("Saatlik Ort.", f"{d['Jeotermal (MWh)'].mean():,.1f}"), ("Min", f"{d['Jeotermal (MWh)'].min():,.1f}"), ("Maks", f"{d['Jeotermal (MWh)'].max():,.1f}")])
            with sag:
                st.line_chart(d)

        elif sekme_adi == "Biyokütle ve Atık Isı":
            bio_k = st.slider("Biyokütle Çarpanı", 0.5, 2.5, 1.0, 0.1, key=f"bik_{idx}")
            ati_k = st.slider("Atık Isı Çarpanı", 0.5, 2.5, 1.0, 0.1, key=f"atk_{idx}")
            atik_seri = saat_df["waste_heat"] if "waste_heat" in saat_df.columns else 0.0
            d = pd.DataFrame({
                "Biyokütle": saat_df["biomass"] * bio_k,
                "Atık Isı": atik_seri * ati_k,
            })
            metrik_ucusu([
                ("Biyokütle Ort.", f"{d['Biyokütle'].mean():,.1f}"),
                ("Atık Isı Ort.", f"{d['Atık Isı'].mean():,.1f}"),
                ("Toplam Ort.", f"{(d['Biyokütle']+d['Atık Isı']).mean():,.1f}"),
            ])
            with sag:
                st.bar_chart(d)

        elif sekme_adi == "Yenilenebilir Kaynak Karması":
            kaynak_carpan = st.slider("Tüm Temiz Kaynak Çarpanı", 0.5, 2.5, 1.0, 0.1, key=f"kc_{idx}")
            d = pd.DataFrame({"Ortalama Üretim (MWh)": fdf[YENILENEBILIR_SUTUNLAR].mean() * kaynak_carpan})
            metrik_ucusu([("Lider Kaynak", str(d["Ortalama Üretim (MWh)"].idxmax())), ("Lider Ort.", f"{d['Ortalama Üretim (MWh)'].max():,.1f}"), ("Toplam Temiz", f"{d['Ortalama Üretim (MWh)'].sum():,.1f}")])
            with sag:
                st.bar_chart(d)

        elif sekme_adi == "Fosil vs Yenilenebilir":
            fosil_kesinti = st.slider("Fosil Azaltım (%)", 0, 80, 20, 5, key=f"fk_{idx}") / 100.0
            yen_toplam = float(fdf["yenilenebilir_MWh"].mean())
            fos_toplam = float(fdf["fosil_MWh"].mean()) * (1.0 - fosil_kesinti)
            d = pd.DataFrame({"Ortalama MWh": [yen_toplam, fos_toplam]}, index=["Yenilenebilir", "Fosil (Simüle)"])
            metrik_ucusu([("Yenilenebilir", f"{yen_toplam:,.1f}"), ("Fosil (Simüle)", f"{fos_toplam:,.1f}"), ("Temiz Oran", f"%{(yen_toplam/max(yen_toplam+fos_toplam,1e-6)*100):.1f}")])
            with sag:
                st.bar_chart(d)

        elif sekme_adi == "Fosil Yakıt Azaltım Etkisi":
            ek_temiz = st.slider("Ek Temiz Üretim (MWh)", 0, 10000, 2000, 500, key=f"et_{idx}")
            pay = ((saat_df["yenilenebilir_MWh"] + ek_temiz) / (saat_df["yenilenebilir_MWh"] + ek_temiz + saat_df["fosil_MWh"]).replace(0, 1)) * 100.0
            metrik_ucusu([("Ort. Temiz Pay", f"%{pay.mean():.2f}"), ("Pik Saat", f"{int(pay.idxmax()):02d}:00"), ("Pik Pay", f"%{pay.max():.2f}")])
            with sag:
                st.bar_chart(pd.DataFrame({"Temiz Pay (%)": pay}))

        elif sekme_adi == "En Temiz Saatler Uyarısı":
            w_gunes = st.slider("Güneş Ağırlığı", 0.0, 2.0, 1.0, 0.1, key=f"wg_{idx}")
            w_ruzgar = st.slider("Rüzgâr Ağırlığı", 0.0, 2.0, 1.0, 0.1, key=f"wr_{idx}")
            skor = saat_df["solar"] * w_gunes + saat_df["wind"] * w_ruzgar
            en3 = list(skor.sort_values(ascending=False).head(3).index)
            metrik_ucusu([("En Temiz 3 Saat", ", ".join(f"{s:02d}:00" for s in en3)), ("En Yüksek Skor", f"{skor.max():,.1f}"), ("En Düşük Skor", f"{skor.min():,.1f}")])
            with sag:
                st.bar_chart(pd.DataFrame({"Temiz Enerji Skoru": skor}))

        elif sekme_adi == "Pik Saat Yük Kaydırma":
            kaydirma_pct = st.slider("Pik Saat Yük Kaydırma (%)", 0, 40, 15, 5, key=f"kp_{idx}") / 100.0
            tuk = saat_df["consumption_MWh"].copy()
            pik_saat = int(tuk.idxmax())
            en_temiz_saat = int((saat_df["solar"] + saat_df["wind"]).idxmax())
            aktarilan = float(tuk.loc[pik_saat] * kaydirma_pct)
            tuk.loc[pik_saat] -= aktarilan
            tuk.loc[en_temiz_saat] += aktarilan
            metrik_ucusu([("Pik Saat", f"{pik_saat:02d}:00"), ("Aktarılan Yük", f"{aktarilan:,.1f} MWh"), ("Hedef Saat", f"{en_temiz_saat:02d}:00")])
            with sag:
                st.line_chart(pd.DataFrame({"Önceki Tüketim": saat_df["consumption_MWh"], "Kaydırma Sonrası": tuk}))

        elif sekme_adi == "Tüketim-Yenilenebilir Farkı":
            yen_k = st.slider("Yenilenebilir Ölçeği", 0.5, 3.0, 1.0, 0.1, key=f"yk_{idx}")
            fark = saat_df["consumption_MWh"] - (saat_df["yenilenebilir_MWh"] * yen_k)
            metrik_ucusu([("Ort. Fark", f"{fark.mean():,.1f} MWh"), ("En Yüksek Fark", f"{fark.max():,.1f}"), ("En Düşük Fark", f"{fark.min():,.1f}")])
            with sag:
                st.bar_chart(pd.DataFrame({"Tüketim - Yenilenebilir (MWh)": fark}))

        elif sekme_adi == "Elektrik Fiyatı (TRY/MWh)":
            fiyat_k = st.slider("Fiyat Simülasyon Çarpanı", 0.5, 2.0, 1.0, 0.05, key=f"fkf_{idx}")
            fiyat = saat_df["TRY/MWh"] * fiyat_k
            metrik_ucusu([("Ort. TRY/MWh", f"{fiyat.mean():,.2f}"), ("En Pahalı Saat", f"{int(fiyat.idxmax()):02d}:00"), ("En Ucuz Saat", f"{int(fiyat.idxmin()):02d}:00")])
            with sag:
                st.line_chart(pd.DataFrame({"Elektrik Fiyatı (TRY/MWh)": fiyat}))

        elif sekme_adi == "Döviz Bazlı Fiyat (USD/EUR)":
            kur_k = st.slider("Kur Ölçek Katsayısı", 0.7, 1.5, 1.0, 0.05, key=f"kk_{idx}")
            d = pd.DataFrame({"USD/MWh": saat_df["USD/MWh"] * kur_k, "EUR/MWh": saat_df["EUR/MWh"] * kur_k})
            metrik_ucusu([("Ort. USD", f"${d['USD/MWh'].mean():,.2f}"), ("Ort. EUR", f"€{d['EUR/MWh'].mean():,.2f}"), ("Maks. USD", f"${d['USD/MWh'].max():,.2f}")])
            with sag:
                st.line_chart(d)

        elif sekme_adi == "Okul Karbon Ayak İzi":
            m2_o = st.slider("Okul Çatısı (m²)", 20, 4000, 300, 20, key=f"m2o_{idx}")
            em_fak = st.slider("CO2 Tasarruf Faktörü (kg/kWh)", 0.2, 0.9, 0.45, 0.05, key=f"ef_{idx}")
            gunluk_kwh = float(saat_df["solar"].sum() * m2_o * 0.19 * 1000)
            gunluk_co2 = gunluk_kwh * em_fak
            metrik_ucusu([("Günlük Güneş", f"{gunluk_kwh:,.1f} kWh"), ("Günlük CO2", f"{gunluk_co2:,.1f} kg"), ("Yıllık CO2", f"{gunluk_co2*365/1000:,.2f} ton")])
            with sag:
                st.bar_chart(pd.DataFrame({"Değer": [gunluk_kwh, gunluk_co2]}, index=["Günlük Güneş (kWh)", "Günlük CO2 (kg)"]))

        elif sekme_adi == "Yenilenebilir Pay Simülatörü":
            ek_pay = st.slider("Ek Yenilenebilir Pay (%)", 0, 50, 15, 5, key=f"ep_{idx}")
            yeni = (saat_df["yenilenebilir_pay_pct"] + ek_pay).clip(0, 100)
            metrik_ucusu([("Mevcut Ort.", f"%{saat_df['yenilenebilir_pay_pct'].mean():.2f}"), ("Simüle Ort.", f"%{yeni.mean():.2f}"), ("Hedef %35 Üstü", f"{int((yeni >= 35).sum())}/24 saat")])
            with sag:
                st.line_chart(pd.DataFrame({"Mevcut (%)": saat_df["yenilenebilir_pay_pct"], "Simüle (%)": yeni}))

        elif sekme_adi == "2030/2035 Projeksiyonu":
            yillik_puan = st.slider("Yıllık Temiz Pay Artışı (puan/yıl)", 0.5, 5.0, 2.0, 0.5, key=f"yp_{idx}")
            baz = float(yil_df["yenilenebilir_pay_pct"].mean())
            p2026 = min(100.0, baz)
            p2030 = min(100.0, baz + yillik_puan * 4)
            p2035 = min(100.0, baz + yillik_puan * 9)
            d = pd.DataFrame({"Tahmini Pay (%)": [p2026, p2030, p2035]}, index=["2026", "2030", "2035"])
            metrik_ucusu([("2026 Baz", f"%{p2026:.1f}"), ("2030", f"%{p2030:.1f}"), ("2035", f"%{p2035:.1f}")])
            with sag:
                st.line_chart(d)

        elif sekme_adi == "Haftanın Günleri Analizi":
            hafta_k = st.slider("Haftalık Üretim Çarpanı", 0.5, 2.0, 1.0, 0.1, key=f"hk_{idx}")
            sira = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
            etiket = ["Pzt", "Sal", "Çar", "Per", "Cum", "Cmt", "Paz"]
            g = fdf.groupby("gun_adi")["yenilenebilir_MWh"].mean().reindex(sira) * hafta_k
            g.index = etiket
            metrik_ucusu([("En Yüksek Gün", str(g.idxmax())), ("En Düşük Gün", str(g.idxmin())), ("Günlük Ort.", f"{g.mean():,.1f}")])
            with sag:
                st.bar_chart(pd.DataFrame({"Yenilenebilir (MWh)": g}))

        elif sekme_adi == "Veri Kalitesi & Eksik Denetim":
            top_n = st.slider("Gösterilecek Sütun Sayısı", 3, 15, 8, 1, key=f"tn_{idx}")
            eksik = fdf.isna().sum().sort_values(ascending=False).head(top_n)
            metrik_ucusu([("Toplam Hücre", f"{fdf.size:,}"), ("Toplam Eksik", f"{int(fdf.isna().sum().sum()):,}"), ("En Çok Eksik", f"{eksik.index[0]} ({int(eksik.iloc[0])})")])
            with sag:
                st.bar_chart(pd.DataFrame({"Eksik Kayıt": eksik}))

        elif sekme_adi == "Canlı Bulut & Sıcaklık":
            bulut_k = st.slider("Bulutluluk Gölge Katsayısı", 0.2, 1.5, 1.0, 0.05, key=f"bkc_{idx}")
            if canli_df is not None:
                c = canli_df.groupby("saat")[["bulut_pct", "sicaklik_C"]].mean()
                c["Bulutluluk (%)"] = (c["bulut_pct"] * bulut_k).clip(0, 100)
                c["Sıcaklık (°C)"] = c["sicaklik_C"]
                metrik_ucusu([("Konum", konum_etiketi), ("Ort. Bulut", f"%{c['Bulutluluk (%)'].mean():.1f}"), ("Ort. Sıcaklık", f"{c['Sıcaklık (°C)'].mean():.1f}°C")])
                with sag:
                    st.line_chart(c[["Bulutluluk (%)", "Sıcaklık (°C)"]])
            else:
                metrik_ucusu([("Mod", "Yerel Yedek"), ("Ort. Güneş", f"{saat_df['solar'].mean():,.1f}"), ("Ort. Rüzgâr", f"{saat_df['wind'].mean():,.1f}")])
                with sag:
                    st.line_chart(saat_df[["solar", "wind"]])

        elif sekme_adi == "Ham Veri Önizleme":
            satir_sayisi = st.slider("Önizleme Satır Sayısı", 5, 100, 20, 5, key=f"ss_{idx}")
            metrik_ucusu([("Satır", f"{len(fdf):,}"), ("Sütun", f"{len(fdf.columns)}"), ("Yıl Aralığı", f"{fdf['yil'].min()}-{fdf['yil'].max()}")])
            with sag:
                st.dataframe(fdf.head(satir_sayisi), use_container_width=True)
                st.line_chart(pd.DataFrame({"Tüketim (MWh)": saat_df["consumption_MWh"]}))


for idx, (sekme, ad) in enumerate(zip(sekmeler, sekme_adlari)):
    with sekme:
        sekme_render(ad, idx)
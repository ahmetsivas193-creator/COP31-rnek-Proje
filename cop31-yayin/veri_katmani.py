import glob
import os
import pandas as pd
import requests
import streamlit as st

KLASOR = os.path.dirname(os.path.abspath(__file__))
DUNYA_KOORDINAT = (39.0, 22.0)

KITA_ADAYLARI = [
    "Avrupa",
    "Asya",
    "Kuzey Amerika",
    "Güney Amerika",
    "Afrika",
    "Okyanusya",
]

# Kıta eşleştirme ipuçları (Open-Meteo timezone / ülke eşleştirmesi için)
KITA_ZAMAN_DILIMI_ONEKI = {
    "Avrupa": ("Europe/",),
    "Asya": ("Asia/",),
    "Kuzey Amerika": ("America/New_York", "America/Chicago", "America/Denver", "America/Los_Angeles", "America/Toronto", "America/Mexico_City", "America/Vancouver"),
    "Güney Amerika": ("America/Sao_Paulo", "America/Argentina", "America/Bogota", "America/Lima", "America/Santiago"),
    "Afrika": ("Africa/",),
    "Okyanusya": ("Australia/", "Pacific/Auckland"),
}

YEDEK_KONUMLAR = {
    "Avrupa": {
        "Türkiye": {
            "Adana": ["Seyhan", "Çukurova", "Yüreğir"],
            "Adıyaman": ["Merkez", "Kahta"],
            "Afyonkarahisar": ["Merkez", "Sandıklı"],
            "Ağrı": ["Merkez", "Doğubayazıt"],
            "Amasya": ["Merkez", "Merzifon"],
            "Ankara": ["Çankaya", "Yenimahalle", "Keçiören", "Etimesgut"],
            "Antalya": ["Muratpaşa", "Alanya", "Manavgat", "Kepez"],
            "Artvin": ["Merkez", "Hopa"],
            "Aydın": ["Efeler", "Kuşadası", "Didim"],
            "Balıkesir": ["Karesi", "Altıeylül", "Bandırma", "Edremit"],
            "Bilecik": ["Merkez", "Bozüyük"],
            "Bingöl": ["Merkez", "Genç"],
            "Bitlis": ["Merkez", "Tatvan"],
            "Bolu": ["Merkez", "Gerede"],
            "Burdur": ["Merkez", "Bucak"],
            "Bursa": ["Osmangazi", "Nilüfer", "Yıldırım", "İnegöl"],
            "Çanakkale": ["Merkez", "Biga", "Gelibolu"],
            "Çankırı": ["Merkez", "Ilgaz"],
            "Çorum": ["Merkez", "Sungurlu"],
            "Denizli": ["Pamukkale", "Merkezefendi"],
            "Diyarbakır": ["Bağlar", "Kayapınar", "Yenişehir"],
            "Edirne": ["Merkez", "Keşan"],
            "Elazığ": ["Merkez", "Keban"],
            "Erzincan": ["Merkez", "Üzümlü"],
            "Erzurum": ["Yakutiye", "Palandöken", "Aziziye"],
            "Eskişehir": ["Odunpazarı", "Tepebaşı"],
            "Gaziantep": ["Şahinbey", "Şehitkamil", "İslahiye"],
            "Giresun": ["Merkez", "Bulancak"],
            "Gümüşhane": ["Merkez", "Kelkit"],
            "Hakkari": ["Merkez", "Yüksekova"],
            "Hatay": ["Antakya", "İskenderun", "Defne"],
            "Isparta": ["Merkez", "Eğirdir"],
            "Mersin": ["Yenişehir", "Mezitli", "Tarsus"],
            "İstanbul": ["Fatih", "Kadıköy", "Beşiktaş", "Ümraniye", "Başakşehir", "Şişli"],
            "İzmir": ["Konak", "Karşıyaka", "Bornova", "Çeşme", "Urla"],
            "Kars": ["Merkez", "Sarıkamış"],
            "Kastamonu": ["Merkez", "Tosya"],
            "Kayseri": ["Melikgazi", "Kocasinan", "Talas"],
            "Kırklareli": ["Merkez", "Lüleburgaz"],
            "Kırşehir": ["Merkez", "Kaman"],
            "Kocaeli": ["İzmit", "Gebze", "Gölcük"],
            "Konya": ["Selçuklu", "Meram", "Karatay", "Karapınar"],
            "Kütahya": ["Merkez", "Tavşanlı"],
            "Malatya": ["Battalgazi", "Yeşilyurt"],
            "Manisa": ["Yunusemre", "Şehzadeler", "Akhisar"],
            "Kahramanmaraş": ["Onikişubat", "Dulkadiroğlu"],
            "Mardin": ["Artuklu", "Midyat"],
            "Muğla": ["Menteşe", "Bodrum", "Fethiye", "Marmaris"],
            "Muş": ["Merkez", "Bulanık"],
            "Nevşehir": ["Merkez", "Ürgüp"],
            "Niğde": ["Merkez", "Bor"],
            "Ordu": ["Altınordu", "Ünye", "Fatsa"],
            "Rize": ["Merkez", "Çayeli"],
            "Sakarya": ["Adapazarı", "Serdivan"],
            "Samsun": ["İlkadım", "Atakum", "Bafra"],
            "Siirt": ["Merkez", "Kurtalan"],
            "Sinop": ["Merkez", "Boyabat"],
            "Sivas": ["Merkez", "Şarkışla"],
            "Tekirdağ": ["Süleymanpaşa", "Çorlu", "Çerkezköy"],
            "Tokat": ["Merkez", "Turhal"],
            "Trabzon": ["Ortahisar", "Akçaabat", "Of"],
            "Tunceli": ["Merkez", "Pertek"],
            "Şanlıurfa": ["Haliliye", "Eyyübiye", "Siverek"],
            "Uşak": ["Merkez", "Banaz"],
            "Van": ["İpekyolu", "Tuşba", "Edremit"],
            "Yozgat": ["Merkez", "Sorgun"],
            "Zonguldak": ["Merkez", "Ereğli"],
            "Aksaray": ["Merkez", "Ortaköy"],
            "Bayburt": ["Merkez", "Demirözü"],
            "Karaman": ["Merkez", "Ermenek"],
            "Kırıkkale": ["Merkez", "Yahşihan"],
            "Batman": ["Merkez", "Kozluk"],
            "Şırnak": ["Merkez", "Cizre"],
            "Bartın": ["Merkez", "Amasra"],
            "Ardahan": ["Merkez", "Göle"],
            "Iğdır": ["Merkez", "Tuzluca"],
            "Yalova": ["Merkez", "Çınarcık"],
            "Karabük": ["Merkez", "Safranbolu"],
            "Kilis": ["Merkez", "Elbeyli"],
            "Osmaniye": ["Merkez", "Kadirli"],
            "Düzce": ["Merkez", "Akçakoca"],
        },
        "Almanya": {
            "Berlin": ["Mitte", "Charlottenburg"],
            "Bavyera": ["Münih", "Nürnberg"],
            "Kuzey Ren-Vestfalya": ["Köln", "Düsseldorf"],
        },
        "Fransa": {
            "Île-de-France": ["Paris", "Versailles"],
            "Provence-Alpes-Côte d'Azur": ["Marsilya", "Nice"],
        },
        "İspanya": {
            "Madrid": ["Madrid Merkez"],
            "Endülüs": ["Sevilla", "Málaga"],
            "Katalonya": ["Barselona"],
        },
        "İtalya": {
            "Lombardiya": ["Milano", "Bergamo"],
            "Lazio": ["Roma"],
        },
        "Birleşik Krallık": {
            "İngiltere": ["Londra", "Manchester"],
            "İskoçya": ["Edinburgh", "Glasgow"],
        },
        "Hollanda": {
            "Kuzey Hollanda": ["Amsterdam", "Haarlem"],
            "Güney Hollanda": ["Rotterdam", "Lahey"],
        },
    },
    "Asya": {
        "Japonya": {
            "Tokyo": ["Chiyoda", "Shinjuku"],
            "Osaka": ["Kita-ku"],
        },
        "Çin": {
            "Pekin": ["Chaoyang"],
            "Şanghay": ["Pudong"],
        },
        "Güney Kore": {
            "Seul": ["Jongno-gu", "Gangnam-gu"],
        },
        "Hindistan": {
            "Maharaştra": ["Mumbai", "Pune"],
            "Delhi": ["New Delhi"],
        },
        "Birleşik Arap Emirlikleri": {
            "Dubai": ["Downtown Dubai", "Jebel Ali"],
            "Abu Dabi": ["Abu Dabi Merkez"],
        },
        "Suudi Arabistan": {
            "Riyad": ["Riyad Merkez"],
            "Mekke": ["Cidde", "Mekke Merkez"],
        },
    },
    "Kuzey Amerika": {
        "ABD": {
            "Kaliforniya": ["Los Angeles", "San Francisco", "San Diego"],
            "Teksas": ["Austin", "Houston", "Dallas"],
            "New York": ["New York City", "Buffalo"],
            "Florida": ["Miami", "Orlando"],
        },
        "Kanada": {
            "Ontario": ["Toronto", "Ottawa"],
            "Britanya Kolumbiyası": ["Vancouver"],
        },
        "Meksika": {
            "Meksiko": ["Cuauhtémoc"],
            "Nuevo León": ["Monterrey"],
        },
    },
    "Güney Amerika": {
        "Brezilya": {
            "São Paulo": ["São Paulo Merkez", "Campinas"],
            "Rio de Janeiro": ["Rio de Janeiro Merkez"],
        },
        "Arjantin": {
            "Buenos Aires": ["Buenos Aires Merkez", "La Plata"],
        },
        "Şili": {
            "Santiago Metropolitan": ["Santiago"],
        },
    },
    "Afrika": {
        "Mısır": {
            "Kahire": ["Kahire Merkez"],
            "İskenderiye": ["İskenderiye Merkez"],
        },
        "Fas": {
            "Kazablanka-Settat": ["Kazablanka", "Rabat"],
        },
        "Güney Afrika": {
            "Batı Kap": ["Cape Town"],
            "Gauteng": ["Johannesburg", "Pretoria"],
        },
        "Kenya": {
            "Nairobi": ["Nairobi Merkez"],
        },
    },
    "Okyanusya": {
        "Avustralya": {
            "Yeni Güney Galler": ["Sidney", "Newcastle"],
            "Victoria": ["Melbourne"],
        },
        "Yeni Zelanda": {
            "Auckland": ["Auckland Merkez"],
        },
    },
}

YENILENEBILIR_SUTUNLAR = [
    "solar",
    "wind",
    "geothermal",
    "hydro_dam",
    "hydro_river",
    "biomass",
]
FOSIL_SUTUNLAR = [
    "natural_gas",
    "lignite",
    "coal_imported",
    "fuel_oil",
    "asphaltite_coal",
    "hard_coal",
    "naphtha",
    "LNG",
]


@st.cache_data(ttl=900)
def yerel_veri_yukle():
    csv_dosyalar = glob.glob(os.path.join(KLASOR, "*.csv"))
    if not csv_dosyalar:
        raise FileNotFoundError("Klasörde .csv dosyası bulunamadı.")

    df = pd.read_csv(csv_dosyalar[0], low_memory=False)
    df["tarih"] = pd.to_datetime(df["time"], format="%d:%m:%Y:%H:%M", errors="coerce")
    df = df.dropna(subset=["tarih"]).copy()

    df["saat"] = df["tarih"].dt.hour
    df["ay"] = df["tarih"].dt.month
    df["yil"] = df["tarih"].dt.year
    df["gun_adi"] = df["tarih"].dt.day_name()

    gerekli_sayisal = YENILENEBILIR_SUTUNLAR + FOSIL_SUTUNLAR + [
        "consumption_MWh",
        "total_generation_MWh",
        "waste_heat",
        "TRY/MWh",
        "USD/MWh",
        "EUR/MWh",
    ]
    for col in gerekli_sayisal:
        if col not in df.columns:
            df[col] = 0.0
        df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0.0)

    df["yenilenebilir_MWh"] = df[YENILENEBILIR_SUTUNLAR].sum(axis=1)
    df["fosil_MWh"] = df[FOSIL_SUTUNLAR].sum(axis=1)
    toplam_kaynak = (df["yenilenebilir_MWh"] + df["fosil_MWh"]).replace(0, pd.NA)
    df["yenilenebilir_pay_pct"] = (df["yenilenebilir_MWh"] / toplam_kaynak * 100).fillna(0.0)
    df["net_denge_MWh"] = df["total_generation_MWh"] - df["consumption_MWh"]
    df["karbon_indeksi"] = (
        (df["fosil_MWh"] * 680 + df["yenilenebilir_MWh"] * 35)
        / (df["fosil_MWh"] + df["yenilenebilir_MWh"]).replace(0, 1)
    )
    return df.sort_values("tarih").reset_index(drop=True)


@st.cache_data(ttl=86400)
def _geo_sorgu(sorgu, dil="tr", adet=50):
    url = (
        "https://geocoding-api.open-meteo.com/v1/search"
        f"?name={requests.utils.quote(sorgu)}&count={adet}&language={dil}&format=json"
    )
    try:
        resp = requests.get(url, timeout=8)
        resp.raise_for_status()
        return resp.json().get("results", []) or []
    except Exception:
        return []


def _kita_uyumlu_mu(item, kita):
    tz = item.get("timezone") or ""
    if kita == "Avrupa":
        return tz.startswith("Europe/")
    if kita == "Asya":
        return tz.startswith("Asia/")
    if kita == "Afrika":
        return tz.startswith("Africa/")
    if kita == "Okyanusya":
        return tz.startswith("Australia/") or tz.startswith("Pacific/")
    if kita == "Kuzey Amerika":
        return tz.startswith("America/") and not any(
            tz.startswith(p)
            for p in (
                "America/Sao_Paulo",
                "America/Argentina",
                "America/Bogota",
                "America/Lima",
                "America/Santiago",
                "America/Montevideo",
                "America/Caracas",
            )
        )
    if kita == "Güney Amerika":
        return any(
            tz.startswith(p)
            for p in (
                "America/Sao_Paulo",
                "America/Argentina",
                "America/Bogota",
                "America/Lima",
                "America/Santiago",
                "America/Montevideo",
                "America/Caracas",
            )
        )
    return True


@st.cache_data(ttl=86400)
def kita_ulkelerini_getir(kita):
    """Seçilen kıtadaki ülkeleri API + yedek listeden birleştirip döndürür."""
    yedek_ulkeler = list(YEDEK_KONUMLAR.get(kita, {}).keys())
    bulunan = list(yedek_ulkeler)

    # Kıta genelindeki yaygın şehir/başkent aramalarıyla API'den ülke listesi topla
    tohum_sorgular = {
        "Avrupa": ["London", "Paris", "Berlin", "Madrid", "Rome", "Amsterdam", "Vienna", "Warsaw", "Athens", "Lisbon", "Stockholm", "Oslo", "Prague", "Budapest", "Bucharest", "Sofia", "Zurich", "Brussels", "Dublin", "Helsinki"],
        "Asya": ["Tokyo", "Seoul", "Beijing", "Mumbai", "Bangkok", "Jakarta", "Riyadh", "Dubai", "Doha", "Singapore", "Manila", "Kuala Lumpur", "Tashkent", "Baku", "Tbilisi", "Tehran", "Amman", "Hanoi"],
        "Kuzey Amerika": ["New York", "Los Angeles", "Chicago", "Toronto", "Vancouver", "Mexico City", "Houston", "Miami", "Montreal", "Havana"],
        "Güney Amerika": ["Sao Paulo", "Buenos Aires", "Rio de Janeiro", "Bogota", "Lima", "Santiago", "Caracas", "Montevideo"],
        "Afrika": ["Cairo", "Lagos", "Johannesburg", "Nairobi", "Casablanca", "Tunis", "Algiers", "Addis Ababa", "Accra", "Dakar"],
        "Okyanusya": ["Sydney", "Melbourne", "Brisbane", "Perth", "Auckland", "Wellington"],
    }
    for s in tohum_sorgular.get(kita, []):
        for item in _geo_sorgu(s, dil="tr", adet=10):
            if _kita_uyumlu_mu(item, kita):
                c_ad = item.get("country")
                if c_ad and c_ad not in bulunan:
                    bulunan.append(c_ad)

    return sorted(set(bulunan), key=lambda x: (0 if x == "Türkiye" else 1, x))


@st.cache_data(ttl=86400)
def ulke_illerini_getir(kita, ulke):
    """Seçilen ülkenin tüm il/eyalet/bölge kayıtlarını API + yedek listeden getirir."""
    yedek_iller = list(YEDEK_KONUMLAR.get(kita, {}).get(ulke, {}).keys())
    bulunan = set(yedek_iller)

    if ulke == "Türkiye":
        for item in _geo_sorgu("Türkiye", dil="tr", adet=50):
            if (item.get("country") or "").lower() in ("turkey", "türkiye"):
                adm1 = item.get("admin1") or item.get("name")
                if adm1:
                    bulunan.add(adm1)
    else:
        for item in _geo_sorgu(ulke, dil="tr", adet=50):
            c_ad = (item.get("country") or "").lower()
            if ulke.lower() in c_ad or c_ad in ulke.lower():
                adm1 = item.get("admin1")
                if adm1:
                    bulunan.add(adm1)
        if not bulunan:
            for item in _geo_sorgu(ulke, dil="en", adet=50):
                c_ad = (item.get("country") or "").lower()
                if ulke.lower() in c_ad or c_ad in ulke.lower():
                    adm1 = item.get("admin1")
                    if adm1:
                        bulunan.add(adm1)

    return sorted(bulunan, key=lambda x: (0 if x == "İstanbul" else 1, x))


@st.cache_data(ttl=86400)
def il_ilcelerini_getir(kita, ulke, il):
    """Seçilen il/eyaletin alt bölge/ilçe kayıtlarını getirir."""
    yedek_ilceler = list(YEDEK_KONUMLAR.get(kita, {}).get(ulke, {}).get(il, []))
    bulunan = list(yedek_ilceler)

    for item in _geo_sorgu(il, dil="tr", adet=30):
        adm1 = (item.get("admin1") or "").lower()
        yer = item.get("name")
        if yer and yer not in bulunan and (il.lower() in adm1 or il.lower() in yer.lower()):
            bulunan.append(yer)

    return bulunan


def konum_koordinat_coz(kita=None, ulke=None, il=None, ilce=None):
    """Seçilen en alt seviyeye göre (enlem, boylam, etiket, kaynak_notu) döndürür."""
    if not kita:
        return DUNYA_KOORDINAT[0], DUNYA_KOORDINAT[1], "Dünya (Genel)", "Küresel varsayılan koordinat"

    if not ulke:
        return DUNYA_KOORDINAT[0], DUNYA_KOORDINAT[1], f"Dünya → {kita}", "Kıta kapsamı"

    hedef_ad = ilce or il or ulke
    sonuclar = _geo_sorgu(hedef_ad, dil="tr", adet=20)
    if not sonuclar and hedef_ad != ulke:
        sonuclar = _geo_sorgu(ulke, dil="tr", adet=20)

    if sonuclar:
        secilen = sonuclar[0]
        for item in sonuclar:
            adm1 = (item.get("admin1") or "").lower()
            c_ad = (item.get("country") or "").lower()
            if il and il.lower() in adm1:
                secilen = item
                break
            if ulke.lower() in c_ad:
                secilen = item
                break

        enlem = float(secilen.get("latitude", DUNYA_KOORDINAT[0]))
        boylam = float(secilen.get("longitude", DUNYA_KOORDINAT[1]))
        parcalar = ["Dünya", kita, ulke]
        if il:
            parcalar.append(il)
        if ilce:
            parcalar.append(ilce)
        return enlem, boylam, " → ".join(parcalar), "Open-Meteo Geocoding koordinatı"

    return DUNYA_KOORDINAT[0], DUNYA_KOORDINAT[1], f"Dünya → {kita} → {ulke}", "Genel koordinat"


@st.cache_data(ttl=900)
def canli_hava_verisi_cek(enlem, boylam, konum_etiketi="Dünya (Genel)"):
    url = (
        f"https://api.open-meteo.com/v1/forecast?latitude={enlem}&longitude={boylam}"
        "&hourly=temperature_2m,cloud_cover,wind_speed_10m,shortwave_radiation"
        "&timezone=auto&forecast_days=3"
    )
    try:
        resp = requests.get(url, timeout=8)
        resp.raise_for_status()
        data = resp.json().get("hourly", {})
        if not data or "time" not in data:
            return None, f"{konum_etiketi} canlı API boş yanıt döndü; yerel şebeke verisi devrede."
        canli_df = pd.DataFrame(
            {
                "tarih": pd.to_datetime(data["time"]),
                "sicaklik_C": data.get("temperature_2m", 0.0),
                "bulut_pct": data.get("cloud_cover", 0.0),
                "ruzgar_hizi_kmh": data.get("wind_speed_10m", 0.0),
                "gunes_radyasyonu_Wm2": data.get("shortwave_radiation", 0.0),
            }
        )
        canli_df["saat"] = canli_df["tarih"].dt.hour
        return canli_df, f"Canlı meteorolojik akış aktif ({konum_etiketi} • Open-Meteo)."
    except Exception:
        return None, f"{konum_etiketi} canlı bağlantısına ulaşılamadı; yerel şebeke verisi devrede."
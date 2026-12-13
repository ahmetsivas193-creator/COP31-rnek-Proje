import glob
import os
import pandas as pd

klasor = os.path.dirname(os.path.abspath(__file__))
csv_dosyalar = glob.glob(os.path.join(klasor, "*.csv"))

if not csv_dosyalar:
    print("Klasörde .csv dosyası bulunamadı!")
else:
    dosya_yolu = csv_dosyalar[0]
    print("Okunan dosya:", os.path.basename(dosya_yolu))
    df = pd.read_csv(dosya_yolu)
    print("Sütunlar:", list(df.columns))
    print("Satır sayısı:", len(df))
    print(df.head(3))
    
    df["tarih"] = pd.to_datetime(df["time"], format="%d:%m:%Y:%H:%M", errors="coerce")
df["saat"] = df["tarih"].dt.hour

temiz_df = df.dropna(subset=["tarih", "saat", "solar", "wind", "consumption_MWh"]).copy()
print("Temiz satır sayısı:", len(temiz_df))
print("Saatlik ortalama güneş (solar) ve rüzgâr (wind):")
print(temiz_df.groupby("saat")[["solar", "wind"]].mean().round(1).head(6))

import matplotlib.pyplot as plt

saatlik = temiz_df.groupby("saat")[["solar", "wind"]].mean()

plt.figure(figsize=(10, 5))
plt.plot(saatlik.index, saatlik["solar"], marker="o", label="Güneş (solar)")
plt.plot(saatlik.index, saatlik["wind"], marker="s", label="Rüzgâr (wind)")
plt.title("Saatlik Ortalama Güneş ve Rüzgâr Üretimi")
plt.xlabel("Saat (0-23)")
plt.ylabel("Ortalama Üretim")
plt.xticks(range(0, 24))
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("grafik1_gunes_ruzgar.png")
plt.show()

saatlik["yenilenebilir"] = saatlik["solar"] + saatlik["wind"]
saatlik["tuketim"] = temiz_df.groupby("saat")["consumption_MWh"].mean()

en_temiz_saat = saatlik["yenilenebilir"].idxmax()
print(f"Güneş+Rüzgâr ortalamasının en yüksek olduğu saat: {en_temiz_saat}:00")

plt.figure(figsize=(10, 5))
plt.bar(saatlik.index, saatlik["yenilenebilir"], alpha=0.75, label="Güneş + Rüzgâr Ortalaması")
plt.plot(saatlik.index, saatlik["tuketim"], marker="o", linewidth=2, label="Ortalama Tüketim (MWh)")
plt.title("Saatlik Yenilenebilir Üretim ve Tüketim Karşılaştırması")
plt.xlabel("Saat (0-23)")
plt.ylabel("Değer")
plt.xticks(range(0, 24))
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("grafik2_yenilenebilir_tuketim.png")
plt.show()

def okul_gunes_hesapla(cati_alani_m2, panel_verimi=0.18):
    # solar sütunu MWh ise 1000 ile çarparak kWh'a çevirir, basit verim katsayısı uygular
    saatlik_kwh = saatlik["solar"] * cati_alani_m2 * panel_verimi * 1000
    gunluk_toplam_kwh = saatlik_kwh.sum()
    en_iyi_3_saat = list(saatlik_kwh.sort_values(ascending=False).head(3).index)
    return round(gunluk_toplam_kwh, 2), en_iyi_3_saat

tahmini_kwh, onerilen_saatler = okul_gunes_hesapla(100)
print(f"100 m2 okul çatısı tahmini günlük güneş üretimi: {tahmini_kwh} kWh")
print(f"Temiz enerji için önerilen en iyi 3 saat: {onerilen_saatler}")

import tkinter as tk

pencere = tk.Tk()
pencere.title("COP31 Temiz Enerji Prototipi")
pencere.geometry("420x250")

tk.Label(pencere, text="Okul Çatısı Alanı (m²):", font=("Arial", 11)).pack(pady=(18, 4))
alan_giris = tk.Entry(pencere, font=("Arial", 11), justify="center")
alan_giris.insert(0, "100")
alan_giris.pack()

sonuc_etiket = tk.Label(pencere, text="", font=("Arial", 10), pady=14)
sonuc_etiket.pack()


def hesapla_ve_goster():
    try:
        m2 = float(alan_giris.get())
        kwh, saatler = okul_gunes_hesapla(m2)
        saat_metni = ", ".join(f"{s}:00" for s in saatler)
        sonuc_etiket.config(
            text=f"Tahmini Günlük Üretim: {kwh} kWh\nEn Temiz Saatler: {saat_metni}"
        )
    except ValueError:
        sonuc_etiket.config(text="Lütfen geçerli bir sayı girin.")


tk.Button(pencere, text="Hesapla", font=("Arial", 11), command=hesapla_ve_goster).pack()
hesapla_ve_goster()
pencere.mainloop()
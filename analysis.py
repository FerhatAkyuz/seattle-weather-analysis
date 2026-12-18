"""
Seattle Hava Durumu Analizi
Soru: Seattle gerçekten o kadar yağmurlu bir şehir mi?

Çalıştırmak için:  python analysis.py
"""

import pandas as pd
import matplotlib.pyplot as plt

AY_ADLARI = ["Oca", "Şub", "Mar", "Nis", "May", "Haz",
             "Tem", "Ağu", "Eyl", "Eki", "Kas", "Ara"]

# ---------------------------------------------------------------
# 1. Veriyi yükle ve tanı
# ---------------------------------------------------------------
df = pd.read_csv("data/seattle_weather.csv", parse_dates=["date"])

print("=== İlk 5 satır ===")
print(df.head())

print("\n=== Veri boyutu ===")
print(f"{df.shape[0]} gün, {df.shape[1]} sütun")

print("\n=== Eksik değer var mı? ===")
print(df.isnull().sum())

print("\n=== Temel istatistikler ===")
print(df.describe().round(1))

# ---------------------------------------------------------------
# 2. Yeni sütunlar ekle
# ---------------------------------------------------------------
df["yil"] = df["date"].dt.year
df["ay"] = df["date"].dt.month
df["ort_sicaklik"] = (df["temp_max"] + df["temp_min"]) / 2
df["yagisli_mi"] = df["precipitation"] > 0

# ---------------------------------------------------------------
# 3. Sorular ve cevaplar
# ---------------------------------------------------------------
print("\n=== Soru 1: Günlerin yüzde kaçı yağışlı? ===")
yagisli_oran = df["yagisli_mi"].mean() * 100
print(f"Yağışlı gün oranı: %{yagisli_oran:.1f}")

print("\n=== Soru 2: Hava tiplerinin dağılımı ===")
print(df["weather"].value_counts())

print("\n=== Soru 3: En sıcak ve en soğuk gün ===")
en_sicak = df.loc[df["temp_max"].idxmax()]
en_soguk = df.loc[df["temp_min"].idxmin()]
print(f"En sıcak gün:  {en_sicak['date'].date()}  ({en_sicak['temp_max']} °C)")
print(f"En soğuk gün:  {en_soguk['date'].date()}  ({en_soguk['temp_min']} °C)")

print("\n=== Soru 4: En çok yağmur yağan gün ===")
en_yagisli = df.loc[df["precipitation"].idxmax()]
print(f"{en_yagisli['date'].date()}  ({en_yagisli['precipitation']} mm)")

print("\n=== Soru 5: Aylara göre ortalamalar ===")
aylik = df.groupby("ay").agg(
    ort_sicaklik=("ort_sicaklik", "mean"),
    toplam_yagis=("precipitation", "sum"),
    yagisli_gun_orani=("yagisli_mi", "mean"),
)
aylik["toplam_yagis"] = aylik["toplam_yagis"] / df["yil"].nunique()  # yıllık ortalama
aylik["yagisli_gun_orani"] = aylik["yagisli_gun_orani"] * 100
aylik.index = AY_ADLARI
print(aylik.round(1))
print(f"\nEn yağışlı ay: {aylik['toplam_yagis'].idxmax()}")
print(f"En kurak ay:   {aylik['toplam_yagis'].idxmin()}")

print("\n=== Soru 6: Yıllara göre toplam yağış (mm) ===")
print(df.groupby("yil")["precipitation"].sum().round(0))

print("\n=== Veride fark ettiğim tuhaflık ===")
tuhaf = df[(df["weather"] == "sun") & (df["precipitation"] > 0)]
print(f"'sun' (güneşli) etiketli ama yağış ölçülmüş gün sayısı: {len(tuhaf)}")

# ---------------------------------------------------------------
# 4. Grafikler
# ---------------------------------------------------------------
plt.figure(figsize=(9, 4.5))
plt.plot(AY_ADLARI, aylik["ort_sicaklik"], marker="o", color="tomato")
plt.title("Aylara Göre Ortalama Sıcaklık")
plt.ylabel("°C")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("figures/01_aylik_sicaklik.png", dpi=120)
plt.close()

plt.figure(figsize=(9, 4.5))
plt.bar(AY_ADLARI, aylik["toplam_yagis"], color="steelblue")
plt.title("Aylara Göre Ortalama Toplam Yağış")
plt.ylabel("mm")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig("figures/02_aylik_yagis.png", dpi=120)
plt.close()

plt.figure(figsize=(7, 4.5))
df["weather"].value_counts().plot(kind="bar", color="seagreen")
plt.title("Hava Tiplerine Göre Gün Sayısı")
plt.xlabel("")
plt.ylabel("Gün sayısı")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("figures/03_hava_tipleri.png", dpi=120)
plt.close()

plt.figure(figsize=(7, 4.5))
plt.hist(df["temp_max"], bins=25, color="orange", edgecolor="white")
plt.title("Günlük En Yüksek Sıcaklık Dağılımı")
plt.xlabel("°C")
plt.ylabel("Gün sayısı")
plt.tight_layout()
plt.savefig("figures/04_sicaklik_dagilimi.png", dpi=120)
plt.close()

print("\nGrafikler 'figures/' klasörüne kaydedildi.")

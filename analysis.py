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

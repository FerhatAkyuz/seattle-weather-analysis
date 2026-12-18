# ☔ Seattle Hava Durumu Analizi

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2.x-150458?logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.x-11557C)

Seattle'ın "hep yağmur yağan şehir" diye bir ünü var. Bu projede **2012–2015 yılları arasındaki
1.461 günlük gerçek hava durumu verisine** bakarak bunun doğru olup olmadığını merak ettim.

Python ve Pandas ile yaptığım başlangıç seviyesinde bir veri analizi projesi.

## Aradığım sorular

1. Günlerin yüzde kaçında yağış var?
2. Hangi hava tipi en sık görülüyor?
3. En sıcak, en soğuk ve en yağışlı gün hangisi?
4. Hangi aylar yağışlı, hangileri kurak?
5. Yıllar arasında fark var mı?

## Bulgular

- **Günlerin %42,6'sında yağış var.** Yani "hep yağmur yağıyor" abartı, ama günlerin neredeyse yarısı yağışlı.
- **Yağmur mevsimlik:** Ekim–Mart arası çok yağışlı, yaz ayları ise oldukça kurak.
  Temmuz ayında ortalama sadece **12 mm** yağış düşerken Kasım'da bu **160 mm**'yi buluyor.
- **En sıcak gün:** 11 Ağustos 2014 (35,6 °C) · **En soğuk gün:** 7 Aralık 2013 (−7,1 °C)
- **En yağışlı gün:** 15 Mart 2015 (55,9 mm)
- **2013 yılı** diğer yıllara göre belirgin şekilde daha kurak geçmiş (~828 mm, diğer yıllar 1.100–1.200 mm).

![Aylık yağış](figures/02_aylik_yagis.png)

![Aylık sıcaklık](figures/01_aylik_sicaklik.png)

| Hava tipleri | Sıcaklık dağılımı |
|---|---|
| ![Hava tipleri](figures/03_hava_tipleri.png) | ![Sıcaklık dağılımı](figures/04_sicaklik_dagilimi.png) |

## Veride fark ettiğim bir tuhaflık 🤔

Veride "sun" (güneşli) olarak etiketlenmiş ama yağış ölçülmüş **77 gün** var. Bu yüzden
"weather" sütununa tam güvenmek yerine yağmur sorusunu `precipitation` (yağış miktarı)
sütunuyla cevapladım. Etiketlerin her zaman doğru olmayabileceğini bu projede öğrendim.

## Veri seti

| Sütun | Açıklama |
|---|---|
| `date` | Tarih |
| `precipitation` | Günlük yağış (mm) |
| `temp_max` / `temp_min` | En yüksek / en düşük sıcaklık (°C) |
| `wind` | Rüzgar hızı (m/s) |
| `weather` | Hava tipi: sun, fog, rain, drizzle, snow |

Kaynak: [vega-datasets](https://github.com/vega/vega-datasets) içindeki `seattle-weather` veri seti (NOAA verisi).

## Çalıştırma

```bash
pip install -r requirements.txt
python analysis.py
```

Script sonuçları ekrana yazdırır ve grafikleri `figures/` klasörüne kaydeder.

## Proje yapısı

```
seattle-weather-analysis/
├── data/seattle_weather.csv
├── figures/            # oluşturulan grafikler
├── analysis.py         # tüm analiz
├── requirements.txt
└── README.md
```

## Bu projede öğrendiklerim

- CSV okuma, eksik değer kontrolü ve `describe()` ile veriyi tanıma
- Tarih sütunundan yıl ve ay çıkarma
- `groupby` ile aylık ve yıllık özetler
- Matplotlib ile çizgi, sütun ve histogram grafikleri
- Veri etiketlerini sorgulamak gerektiği

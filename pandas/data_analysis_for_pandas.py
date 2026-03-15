import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Seaborn içindeki hazır veri setlerini yüklüyoruz
# 'tips': Bahşişler (restoran verileri), 'flights': Uçuş verileri
tips = sns.load_dataset('tips')
flights = sns.load_dataset('flights')

# print(tips.head()) # Veri setinin ilk 5 satırını görmek için kullanılır

# --- 1. DAĞILIM GRAFİKLERİ (Distribution Plots) ---
# displot: Tek bir değişkenin (total_bill) dağılımını gösterir. 
# kde=True: Verinin yoğunluk eğrisini üzerine çizer.
# sns.displot(tips['total_bill'], kde=True)

# jointplot: İki değişken arasındaki ilişkiyi gösterir (toplam hesap vs bahşiş).
# sns.jointplot(x='total_bill', y='tip', data=tips, kind='scatter')

# pairplot: Veri setindeki tüm sayısal sütunların birbirleriyle olan ilişkisini çizer.
# hue='sex': Veriyi cinsiyete göre renklendirir.
# sns.pairplot(tips, hue='sex', palette='coolwarm')

# --- 2. KATEGORİK GRAFİKLER (Categorical Plots) ---
# barplot: Kategorik bir sütuna (sex) göre sayısal bir değerin (total_bill) ortalamasını gösterir.
# sns.barplot(x='sex', y='total_bill', data=tips)

# boxplot: Verinin çeyreklik değerlerini ve uç değerlerini (outliers) gösterir.
# sns.boxplot(x='day', y='total_bill', data=tips)

# --- 3. MATRİS GRAFİKLERİ (Matrix Plots) ---
# heatmap: Verilerin yoğunluğunu renk skalasıyla gösteren ısı haritasıdır.
# Genelde korelasyon (ilişki) matrislerini görselleştirmek için kullanılır.
# Not: tips bir matris formatında değilse (corr() kullanılmamışsa) direkt heatmap hata verebilir veya karışık görünebilir.
# Örn: sns.heatmap(tips.corr(numeric_only=True), annot=True)

sns.heatmap(tips.corr(numeric_only=True))

plt.show()
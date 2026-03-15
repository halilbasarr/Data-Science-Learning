import matplotlib.pyplot as plt
import numpy as np

# 0 ile 5 arasında eşit aralıklı 11 tane sayı üretir
x = np.linspace(0, 5, 11)
y = x**2

# --- 1. FONKSİYONEL YÖNTEM (Hızlı ve Basit Çizimler) ---
# plt.plot(x, y, 'r') # x ve y'yi kırmızı (r) çizgiyle çizer
# plt.xlabel('X Ekseni Başlığı')
# plt.ylabel('Y Ekseni Başlığı')
# plt.title('Grafik Başlığı')

# --- 2. SUBPLOT (Yan Yana Birden Fazla Grafik) ---
# plt.subplot(1,2,1) # 1 satır, 2 sütunluk düzende 1. grafik
# plt.plot(x, y, 'r--') # Kırmızı kesikli çizgi
# plt.subplot(1,2,2) # 1 satır, 2 sütunluk düzende 2. grafik
# plt.plot(y, x, 'g*-') # Yeşil yıldızlı çizgi

# --- 3. NESNE YÖNELİMLİ (Object-Oriented) YÖNTEM ---
# Daha karmaşık ve özelleştirilebilir grafikler için tercih edilir.

# Boş bir figür (tuval) oluşturur
# fig = plt.figure()

# Figüre eksen ekler: [sol, alt, genişlik, yükseklik] (0 ile 1 arası oranlar)
# axes = fig.add_axes([0.1, 0.1, 0.8, 0.8]) 

# Eksen üzerine çizim yapar
# axes.plot(x, y, 'b')
# axes.set_xlabel('X Etiketi') # OO yöntemde 'set_' ön eki gelir
# axes.set_ylabel('Y Etiketi')
# axes.set_title('Başlık')

# --- 4. İÇ İÇE GRAFİKLER (Nested Axes) ---
# fig = plt.figure()

# axes1 = fig.add_axes([0.1, 0.1, 0.8, 0.8]) # Ana büyük eksen
# axes2 = fig.add_axes([0.2, 0.5, 0.4, 0.3]) # Sol üstte küçük iç eksen

# Ana grafiğe çizim
# axes1.plot(x, y, 'b')
# axes1.set_title('Ana Grafik')

# İçteki küçük grafiğe çizim
# axes2.plot(y, x, 'r')
# axes2.set_title('İç Grafik')

# --- 5. SUBPLOTS VE BOYUTLANDIRMA ---
# fig, axes = plt.subplots(figsize=(12,3)) # 12 inç genişlik, 3 inç yükseklik

# axes.plot(x, y, 'r')
# axes.set_title('Boyutlandırılmış Grafik')

# --- 6. LEJANT (Legend) EKLEME ---
# Hangi çizginin neyi temsil ettiğini göstermek için kullanılır.
# fig = plt.figure()
# ax = fig.add_axes([0.1,0.1,0.8,0.8])

# ax.plot(x, x**2, label="x'in karesi") # Etiket (label) tanımlanır
# ax.plot(x, x**3, label="x'in küpü")
# ax.legend() # Etiketleri grafikte gösterir (loc parametresiyle konumu değişebilir)

# plt.show() # Tüm grafikleri ekrana basar
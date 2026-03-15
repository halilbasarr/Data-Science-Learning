import numpy as np

# --- Liste ve Dizi Dönüşümleri ---
# my_list = [1,2,3]
# arr = np.array(my_list) # Standart Python listesini NumPy dizisine (vektör) dönüştürür

# --- Matris Oluşturma ---
# my_matrix = [[1,2,3],[4,5,6],[7,8,9]] # İç içe listeler
# matrix = np.array([[1,2,3],[4,5,6],[7,8,9]]) # 3x3'lük bir matris oluşturur

# --- Hazır Fonksiyonlarla Dizi Oluşturma ---
# linspace = np.linspace(0, 10, 3) # 0 ile 10 arasını 3 eşit parçaya böler ([0, 5, 10])
# eye = np.eye(4) # 4x4'lük Birim Matris oluşturur (diyagonali 1, diğerleri 0)

# --- Rastgele Sayı Üretimi ---
# random = np.random.rand(2) # 0-1 arasında rastgele 2 sayı üretir
# random2 = np.random.randint(1, 100) # 1 ile 100 arasında tek bir tam sayı üretir
# random2 = np.random.randint(1, 100, 15) # 1-100 arasında 15 tane rastgele tam sayı üretir

# --- 2 Boyutlu Dizilerde İndeksleme ---
# arr_2d = np.array(([5,10,15],[20,25,30],[35,40,45]))
# print(arr_2d[1]) # Matrisin 1. indeksindeki (yani 2. satır) tüm elemanları getirir: [20,25,30]

# --- Matris Manipülasyonu ve Döngü İle Doldurma ---

# 10 satır ve 10 sütundan oluşan, içi tamamen 0 (sıfır) dolu bir matris oluşturur
arr2d = np.zeros((10, 10))

# Matrisin sütun sayısını (boyutunu) alır (burada 10 döner)
arr_lenght = arr2d.shape[1]

# Her bir satırı, kendi indeks numarasıyla doldurur
# Örneğin 0. satırın tamamı 0, 1. satırın tamamı 1 olur
for i in range(arr_lenght):
    arr2d[i] = i

print(arr2d)
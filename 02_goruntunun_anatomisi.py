"""
02 - Görüntünün Anatomisi
Bir görüntü aslında sayılardan oluşan bir matristir (NumPy dizisi).
Boyut, kanal sayısı, veri tipi ve piksel değerlerini inceleriz.
"""
import os
import cv2
import numpy as np

DOSYA = os.path.join("veri", "resim", "ornek.jpg")


def ornek_goruntu_olustur():
    """veri/resim/ornek.jpg yoksa renkli bir deneme görüntüsü üretir."""
    img = np.zeros((300, 400, 3), dtype=np.uint8)
    img[:, :133] = (255, 0, 0)     # Mavi şerit  (BGR)
    img[:, 133:266] = (0, 255, 0)  # Yeşil şerit
    img[:, 266:] = (0, 0, 255)     # Kırmızı şerit
    return img


img = cv2.imread(DOSYA)
if img is None:
    print(f"'{DOSYA}' bulunamadı, deneme görüntüsü kullanılıyor.")
    img = ornek_goruntu_olustur()

yukseklik, genislik, kanal = img.shape
print("Şekil (shape)   :", img.shape)
print("Yükseklik       :", yukseklik, "piksel")
print("Genişlik        :", genislik, "piksel")
print("Kanal sayısı    :", kanal)
print("Veri tipi       :", img.dtype)        # uint8 -> 0..255
print("Toplam piksel   :", yukseklik * genislik)
print("Toplam değer    :", img.size)

# Tek bir pikselin değeri (satır=y, sütun=x) -> [B, G, R]
y, x = 50, 50
print(f"({x},{y}) pikseli [B,G,R]:", img[y, x])

# Pikseli değiştirme: sol üstte 50x50 beyaz kare
img[0:50, 0:50] = (255, 255, 255)

# Bölge kesme (ROI - Region of Interest)
roi = img[100:200, 150:250]

cv2.imshow("Goruntu", img)
cv2.imshow("ROI", roi)
cv2.waitKey(0)
cv2.destroyAllWindows()

"""
03 - Renk Uzayları
OpenCV görüntüleri varsayılan olarak BGR sırasında okur.
BGR -> RGB, GRAY ve HSV dönüşümlerini ve kanal ayırmayı gösterir.
"""
import os
import cv2
import numpy as np
import matplotlib.pyplot as plt

DOSYA = os.path.join("veri", "resim", "ornek.jpg")

img = cv2.imread(DOSYA)
if img is None:
    print(f"'{DOSYA}' bulunamadı, deneme görüntüsü kullanılıyor.")
    img = np.zeros((300, 400, 3), dtype=np.uint8)
    img[:, :133] = (255, 0, 0)
    img[:, 133:266] = (0, 255, 0)
    img[:, 266:] = (0, 0, 255)

rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)    # Matplotlib RGB bekler
gri = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)   # Tek kanal
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)    # Ton, Doygunluk, Parlaklık

print("BGR şekli :", img.shape)
print("Gri şekli :", gri.shape)   # Kanal yok -> (yükseklik, genişlik)

# Kanalları ayır
b, g, r = cv2.split(img)

fig, ax = plt.subplots(2, 3, figsize=(12, 7))
ax[0, 0].imshow(img);            ax[0, 0].set_title("BGR (yanlis renkler)")
ax[0, 1].imshow(rgb);            ax[0, 1].set_title("RGB (dogru renkler)")
ax[0, 2].imshow(gri, cmap="gray"); ax[0, 2].set_title("GRAY")
ax[1, 0].imshow(b, cmap="gray"); ax[1, 0].set_title("B kanali")
ax[1, 1].imshow(g, cmap="gray"); ax[1, 1].set_title("G kanali")
ax[1, 2].imshow(r, cmap="gray"); ax[1, 2].set_title("R kanali")
for a in ax.ravel():
    a.axis("off")
plt.tight_layout()
plt.show()

cv2.imshow("HSV", hsv)
cv2.waitKey(0)
cv2.destroyAllWindows()

# OpenCV ile Bilgisayarlı Görü Uygulamaları

**İYC Tech Workshop Series – OpenCV ile Bilgisayarlı Görü | Uygulamalı Görüntü İşleme** kapsamında yaptığım çalışmalar.
Eğitmen: [Ali Çetinkaya](https://github.com/acetinkaya) — ana repo: [OpenCV-ile-Bilgisayarli-Goru-Uygulamalari](https://github.com/acetinkaya/OpenCV-ile-Bilgisayarli-Goru-Uygulamalari-Veriyi-isle-Gelecegi-Kodla)

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-4.x-5C3EE8?logo=opencv&logoColor=white)
![VS Code](https://img.shields.io/badge/VS%20Code-007ACC?logo=visualstudiocode&logoColor=white)

---

## 📂 İçerik

| # | Dosya | Konu | Öğrendiklerim |
|---|-------|------|---------------|
| 1 | [`01_kurulum_testi.py`](01_kurulum_testi.py) | Ortam kurulumu | Kütüphane sürümleri, tuval oluşturma, `cv2.circle`, `cv2.putText`, `cv2.imshow` |
| 2 | [`02_goruntunun_anatomisi.py`](02_goruntunun_anatomisi.py) | Görüntünün anatomisi | `shape`, kanal, `dtype`, piksel okuma/yazma |
| 3 | [`03_renk_uzaylari.py`](03_renk_uzaylari.py) | Renk uzayları | BGR ↔ RGB, GRAY, HSV, `cv2.split` |
| 4 | [`04_roi_dondurme_zoom.py`](04_roi_dondurme_zoom.py) | ROI, döndürme, zoom | ROI seçimi, sadece ROI'yi bulanıklaştırma, `getRotationMatrix2D` + `warpAffine`, dijital zoom |
| 5 | [`05_aritmetik_canli_filigran.py`](05_aritmetik_canli_filigran.py) | Görüntü aritmetiği | NumPy taşması vs. `cv2.add` doyması, `addWeighted` ile canlı filigran, parlaklık kontrolü |
| 6 | [`06_kenar_tespiti_video_kayit.py`](06_kenar_tespiti_video_kayit.py) | Kenar tespiti + video kaydı | `GaussianBlur`, `Canny`, `VideoWriter` ile işlenmiş videoyu `.mp4` kaydetme |

## ⚙️ Kurulum

```bash
# Sanal ortam (uv ile)
uv venv
.venv\Scripts\activate

# Kütüphaneler
uv pip install -r requirements.txt
```

## ▶️ Çalıştırma

```bash
python 01_kurulum_testi.py
```

> Kendi görüntünüzü denemek için `veri/resim/ornek.jpg` dosyasını ekleyin. Dosya yoksa kodlar otomatik bir deneme görüntüsü oluşturur.
> Kamera yoksa 5. ve 6. örnekler `veri/video/ornek.mp4` dosyasını dener. Çıktılar `ciktilar/` klasörüne kaydedilir.

## 🗺️ Yol Haritası

- [x] Kurulum ve ilk kod
- [x] Görüntünün anatomisi ve renk uzayları
- [x] ROI, döndürme, zoom
- [x] Görüntü aritmetiği ve canlı filigran
- [x] Kenar tespiti (Canny) ve video kaydı
- [ ] Filtreleme, eşikleme, morfoloji
- [ ] Nesne tespiti ve takibi (YOLOv8)
- [ ] ROI ile şerit yoğunluk analizi

## 📄 Lisans

MIT

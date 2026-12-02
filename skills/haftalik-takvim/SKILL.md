---
name: haftalik-takvim
description: Haftalık kısa video içerik takvimi hazırlarken kullan. İçerik sütunlarını dengeleme, gün/saat planlama ve takvim dosyası formatını tanımlar.
---

# Haftalık İçerik Takvimi

## İçerik sütunları

Bir haftayı tek tip içerikle doldurma. Marka profilindeki sütunları kullan; profil yoksa şu dört sütunu dengele:

| Sütun | Amaç | Haftalık oran |
|---|---|---|
| Öğret | Bilgi, ipucu, nasıl yapılır | ~%40 |
| Eğlendir | Trend, mizah, akım uyarlaması | ~%25 |
| Bağ kur | Kişisel hikâye, kamera arkası | ~%20 |
| Sat / Yönlendir | Ürün, link, iş birliği | ~%15 |

## Planlama kuralları

- Aynı sütunu art arda iki gün koyma.
- Her fikir için tek cümlelik **hook taslağı** yaz; fikir hook'suz kabul edilmez.
- Paylaşım saati verirken bunun genel bir tahmin olduğunu belirt ve kullanıcının kendi analiz verisine bakmasını öner.
- Bir fikri seri yapmaya uygunsa ("Bölüm 1/3") işaretle.

## Dosya formatı

`icerik/takvim-YYYY-Www.md` (örnek: `takvim-2026-W49.md`):

```markdown
---
tur: takvim
hafta: 2026-W49
---

| Gün | Sütun | Konu | Hook taslağı | Platform | Durum |
|---|---|---|---|---|---|
| Pzt | Öğret | ... | ... | tiktok | fikir |
```

`Durum` değerleri: `fikir` → `senaryo` → `çekildi` → `yayında`.

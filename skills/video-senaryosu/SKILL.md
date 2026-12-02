---
name: video-senaryosu
description: Türkçe kısa video (TikTok, Reels, Shorts) senaryosu yazarken kullan. İlk 3 saniyelik hook, gövde ve kapanış (CTA) yapısını, konuşma hızına göre süre hesabını ve içerik dosyasının standart formatını tanımlar.
---

# Kısa Video Senaryosu

## Yapı

Her senaryo üç bölümden oluşur:

1. **Hook (0–3 sn):** İzleyiciyi kaydırmaktan alıkoyan tek cümle. En fazla 15 kelime.
   - İşe yarayan kalıplar: merak boşluğu ("Bunu kimse söylemiyor ama…"), karşı çıkış ("X yapma. Şunu yap."),
     somut sonuç ("3 günde şunu öğrendim"), doğrudan soru ("Sen de … yapıyor musun?").
   - "Merhaba arkadaşlar, bugün size…" ile **başlama**. Selamlama hook değildir.
2. **Gövde:** Tek bir fikir, en fazla 3 adım veya madde. Her cümle bir öncekini ileri taşımalı.
3. **Kapanış (CTA):** Tek bir net eylem: kaydet, yorum yaz, takip et, ikinci bölümü bekle. Aynı anda iki CTA verme.

## Süre hesabı

Türkçe konuşmada ortalama hız saniyede **~2,5 kelime**dir.

| Hedef süre | Konuşulan kelime |
|---|---|
| 15 sn | ~35 |
| 30 sn | ~75 |
| 60 sn | ~150 |

Görsel yönergeler `[GÖRSEL: ...]` şeklinde köşeli parantezle yazılır ve kelime sayısına dahil edilmez.

## Dil

- Konuşma dili kullan: kısa cümleler, "sen" hitabı, devrik cümleye izin var.
- Çeviri kokan kalıplardan kaçın ("Bu noktada belirtmek gerekir ki", "oldukça önemli bir husus").
- Ekranda yazı olarak çıkacak anahtar kelimeleri **kalın** yaz.

## Dosya formatı (zorunlu)

İçerik dosyaları `icerik/` klasörüne `YYYY-AA-GG-konu-slug.md` adıyla kaydedilir ve tam olarak şu yapıda olur.
Kalite kontrol hook'u bu formatı denetler.

```markdown
---
tur: video
konu: <kısa konu>
platform: tiktok        # tiktok | reels | shorts
sure: 30                # hedef süre (saniye)
tarih: 2026-12-02
---

## Senaryo

### Hook
<tek cümle>

### Gövde
[GÖRSEL: ...]
<konuşma metni>

### Kapanış
<tek CTA>

## Açıklama
<gönderi açıklaması>

## Hashtagler
#etiket1 #etiket2 #etiket3
```

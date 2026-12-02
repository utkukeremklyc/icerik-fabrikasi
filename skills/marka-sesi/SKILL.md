---
name: marka-sesi
description: Kullanıcının marka/hesap profiline göre içerik üretirken veya profil oluştururken kullan. Profil dosyasının yerini ve formatını tanımlar; tüm ajanlar içerik üretmeden önce bu profili okur.
---

# Marka Sesi

Profil dosyası projede `.icerik-fabrikasi/marka.md` yolundadır. İçerik üreten her ajan **işe başlamadan önce** bu dosyayı okur.
Dosya yoksa genel, samimi bir Türkçe ton kullanılır ve kullanıcıya `/marka-kur` komutu önerilir.

## Profil formatı

```markdown
# Marka Profili

- **Hesap / marka adı:**
- **Niş:** (ör. öğrenci verimliliği, evde yemek, teknoloji incelemesi)
- **Hedef kitle:** (yaş, ilgi alanı, sorun)
- **Ton:** (ör. samimi ve esprili / sakin ve öğretici)
- **Hitap:** sen / siz
- **Platformlar:** tiktok, reels, shorts
- **Varsayılan süre:** 30
- **İçerik sütunları:** Öğret, Eğlendir, Bağ kur, Sat
- **Asla:** (kullanılmayacak kelimeler, konular, rakip adları)
- **Örnek cümleler:** (hesabın sesini yansıtan 2–3 cümle)
```

## Uygulama

- Ton ve hitap tüm metinde tutarlı olmalı.
- "Asla" listesindeki hiçbir öğe çıktıda yer almamalı.
- Örnek cümlelerin ritmini taklit et, kelimesi kelimesine kopyalama.

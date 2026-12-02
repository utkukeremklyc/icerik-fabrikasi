---
description: Bir konudan uçtan uca kısa video içeriği üret (araştırma → senaryo → düzenleme → dosya)
argument-hint: <konu> [süre-sn] [platform]
---

Şu konu için kısa video içeriği üret: **$ARGUMENTS**

Argümanlarda süre (sayı) veya platform (tiktok/reels/shorts) yoksa marka profilindeki varsayılanları,
o da yoksa **30 sn** ve **tiktok** kullan.

Hattı sırayla çalıştır:

1. **Araştırma:** `icerik-fabrikasi:trend-arastirmaci` ajanını konu ile çağır.
2. **Seçim:** Ajanın önerdiği en güçlü açıyı al. Kullanıcı başka bir açı istemişse onu kullan.
3. **Senaryo:** `icerik-fabrikasi:senarist` ajanını seçilen açı, hook taslağı, süre ve platform ile çağır.
4. **Düzenleme ve kayıt:** `icerik-fabrikasi:editor` ajanına senarist çıktısının tamamını, süreyi, platformu ve bugünün tarihini ver.
5. **Özet:** Kullanıcıya kaydedilen dosya yolunu, final hook'u ve diğer 4 açının başlıklarını
   ("sonraki videolar için fikirler") göster.

---
description: Önümüzdeki hafta için dengeli bir kısa video içerik takvimi hazırla
argument-hint: [video-sayısı] [odak-konu]
---

`haftalik-takvim` ve `marka-sesi` skill'lerini kullanarak haftalık içerik takvimi hazırla.

Argümanlar: **$ARGUMENTS** (video sayısı verilmemişse 5; odak konu verilmemişse marka profilindeki nişi kullan).

1. Varsa `.icerik-fabrikasi/marka.md` dosyasını oku.
2. `icerik/` klasöründeki mevcut içerikleri ve önceki takvimleri tara; tekrar eden konu önerme.
3. Fikir havuzu için `icerik-fabrikasi:trend-arastirmaci` ajanını odak konu ile çağır.
4. Takvimi oluştur ve `icerik/takvim-<YIL>-W<HAFTA>.md` olarak kaydet (ISO hafta numarası).
5. Kullanıcıya tabloyu göster ve "Hangisinin senaryosunu yazalım? `/icerik-uret <konu>`" diye sor.

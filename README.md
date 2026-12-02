# 🎬 İçerik Fabrikası

**Claude Code için Türkçe kısa video içerik fabrikası.** Bir konu yazarsın; üç ajan araştırır, senaryoyu yazar,
düzenler, açıklama ve hashtag ekler. Bir hook da çıktıyı otomatik olarak kalite kontrolünden geçirir.

TikTok · Instagram Reels · YouTube Shorts

```
/icerik-uret sınav haftasında odaklanma 30 tiktok
```

```
🔎 trend-arastirmaci  →  5 video açısı + hook taslakları
✍️  senarist           →  3 senaryo varyasyonu (farklı hook tarzları)
✂️  editor             →  en iyisini seçer, sıkılaştırır, açıklama + hashtag ekler
✅ kalite hook'u      →  format, süre, hook uzunluğu, hashtag sayısını denetler
📄 icerik/2026-12-02-sinav-haftasi-odaklanma.md
```

Örnek çıktı: [`ornekler/icerik/2026-12-02-sinav-haftasi-odaklanma.md`](ornekler/icerik/2026-12-02-sinav-haftasi-odaklanma.md)

## Kurulum

Claude Code içinde:

```
/plugin marketplace add utkukeremklyc/icerik-fabrikasi
/plugin install icerik-fabrikasi@icerik-fabrikasi
```

Hook'un çalışması için sistemde `python3` olmalı.

## Kullanım

| Komut | Ne yapar |
|---|---|
| `/marka-kur` | Hesabının nişini, kitlesini, tonunu ve yasaklı ifadelerini soru-cevapla kaydeder |
| `/icerik-uret <konu> [süre] [platform]` | Konudan uçtan uca video içeriği üretir |
| `/haftalik-plan [adet] [odak]` | Dengeli bir haftalık içerik takvimi hazırlar |

Önerilen akış: önce `/marka-kur`, sonra `/haftalik-plan`, ardından takvimdeki her fikir için `/icerik-uret`.

Çıktılar projendeki `icerik/` klasörüne, marka profili `.icerik-fabrikasi/marka.md` dosyasına kaydedilir.

## İçindekiler

| Tür | Ad | Görev |
|---|---|---|
| 🤖 Ajan | `trend-arastirmaci` | Konu için açılar, sık sorulan sorular, hook taslakları |
| 🤖 Ajan | `senarist` | Hedef süreye uygun 3 senaryo varyasyonu |
| 🤖 Ajan | `editor` | Puanlama, seçim, sıkılaştırma, dosyaya kayıt |
| 📘 Skill | `video-senaryosu` | Hook/gövde/kapanış yapısı, süre hesabı, dosya formatı |
| 📘 Skill | `aciklama-hashtag` | İlk satır kuralı, geniş/orta/niş hashtag karışımı |
| 📘 Skill | `haftalik-takvim` | İçerik sütunları ve takvim formatı |
| 📘 Skill | `marka-sesi` | Marka profili formatı ve uygulanması |
| 🪝 Hook | `icerik_kontrol.py` | `icerik/` altına yazılan videoları denetler |

### Kalite kontrol hook'u neyi denetler?

| Kural | Sonuç |
|---|---|
| Frontmatter alanları (`konu`, `platform`, `sure`, `tarih`) | Hata |
| `## Senaryo` (`### Hook`, `### Gövde`, `### Kapanış`), `## Açıklama`, `## Hashtagler` | Hata |
| Hook en fazla 15 kelime ve selamlama ile başlamıyor | Hata |
| Açıklama en fazla 2200 karakter | Hata |
| 3–8 hashtag | Hata |
| Konuşma süresi hedefin ±%25'i içinde (~2,5 kelime/sn, `[GÖRSEL: ...]` notları hariç) | Uyarı |
| Açıklamada hashtag veya tekrarlanan hashtag | Uyarı |

Hata olursa Claude dosyayı otomatik olarak düzeltir. Uyarılar akışı durdurmaz, yalnızca Claude'a bildirilir.

## Geliştirme

```bash
bash tests/hook_test.sh                                   # hook testleri
claude plugin validate .                                  # manifest doğrulama
claude --plugin-dir . "/icerik-uret evde kahve 30 reels"  # yerelde dene
```

Ayarlanabilir eşikler `hooks/scripts/icerik_kontrol.py` dosyasının başında bulunuyor.

## Yol haritası

- [ ] Senaryodan altyazı (`.srt`) üretimi
- [ ] Takvimi CSV / Google Sheets'e aktarma
- [ ] Yayınlanan videoların istatistiklerinden öğrenen "performans analisti" ajanı
- [ ] İngilizce dil desteği

## Lisans

MIT

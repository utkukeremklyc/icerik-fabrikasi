#!/usr/bin/env python3
"""icerik-fabrikasi kalite kontrol hook'u (PostToolUse).

icerik/ altındaki `tur: video` dosyalarını denetler.
- Hata  -> çıkış kodu 2, mesaj stderr'e: Claude görür ve dosyayı düzeltir.
- Uyarı -> çıkış kodu 0, JSON additionalContext: Claude'a bilgi verilir, akış durmaz.
Diğer tüm dosyalar sessizce atlanır.
"""
import json
import re
import sys
from pathlib import Path

KELIME_PER_SN = 2.5
SURE_TOLERANS = 0.25          # hedef sürenin ±%25'i
HOOK_MAX_KELIME = 15
ACIKLAMA_MAX_KARAKTER = 2200
HASHTAG_MIN, HASHTAG_MAX = 3, 8
PLATFORMLAR = {"tiktok", "reels", "shorts"}
SELAMLAMA = re.compile(r"^\s*(merhaba|selam|herkese selam|hey arkadaşlar|arkadaşlar)\b", re.I)


def frontmatter_ayir(metin):
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", metin, re.S)
    if not m:
        return None, metin
    alanlar = {}
    for satir in m.group(1).splitlines():
        satir = satir.split("#", 1)[0].strip()
        if ":" in satir:
            k, v = satir.split(":", 1)
            alanlar[k.strip()] = v.strip()
    return alanlar, m.group(2)


def bolum(govde, baslik, seviye=2):
    """`## baslik` ile bir sonraki aynı/üst seviye başlık arasındaki metni döndürür."""
    isaret = "#" * seviye
    desen = rf"^{isaret}\s+{re.escape(baslik)}\s*$(.*?)(?=^#{{1,{seviye}}}\s|\Z)"
    m = re.search(desen, govde, re.M | re.S | re.I)
    return m.group(1).strip() if m else None


def konusma_kelimeleri(metin):
    metin = re.sub(r"\[[^\]]*\]", " ", metin)          # [GÖRSEL: ...] notları
    metin = re.sub(r"^#+.*$", " ", metin, flags=re.M)  # alt başlıklar
    metin = re.sub(r"[*_>`]", " ", metin)              # markdown işaretleri
    return re.findall(r"\w+", metin)


def denetle(metin):
    hatalar, uyarilar = [], []
    alanlar, govde = frontmatter_ayir(metin)
    if alanlar is None:
        return ["Dosyanın başında --- ile çevrili frontmatter yok."], []

    for alan in ("konu", "platform", "sure", "tarih"):
        if not alanlar.get(alan):
            hatalar.append(f"Frontmatter'da `{alan}` alanı eksik.")
    platform = alanlar.get("platform", "").lower()
    if platform and platform not in PLATFORMLAR:
        hatalar.append(f"`platform` şunlardan biri olmalı: {', '.join(sorted(PLATFORMLAR))} (şu an: {platform}).")

    senaryo = bolum(govde, "Senaryo")
    aciklama = bolum(govde, "Açıklama")
    hashtagler = bolum(govde, "Hashtagler")
    for ad, icerik in (("Senaryo", senaryo), ("Açıklama", aciklama), ("Hashtagler", hashtagler)):
        if icerik is None:
            hatalar.append(f"`## {ad}` bölümü eksik.")

    if senaryo is not None:
        hook = bolum(senaryo, "Hook", 3)
        for alt in ("Hook", "Gövde", "Kapanış"):
            if bolum(senaryo, alt, 3) is None:
                hatalar.append(f"Senaryoda `### {alt}` alt bölümü eksik.")
        if hook:
            hook_kelime = len(konusma_kelimeleri(hook))
            if hook_kelime > HOOK_MAX_KELIME:
                hatalar.append(f"Hook {hook_kelime} kelime; en fazla {HOOK_MAX_KELIME} olmalı.")
            if SELAMLAMA.match(re.sub(r"\[[^\]]*\]", "", hook)):
                hatalar.append("Hook selamlama ile başlıyor; doğrudan merak uyandıran cümleyle başla.")

        try:
            hedef = float(alanlar.get("sure", ""))
        except ValueError:
            hedef = None
            if alanlar.get("sure"):
                hatalar.append("`sure` alanı saniye cinsinden bir sayı olmalı.")
        if hedef:
            kelime = len(konusma_kelimeleri(senaryo))
            tahmini = kelime / KELIME_PER_SN
            if abs(tahmini - hedef) > hedef * SURE_TOLERANS:
                hedef_kelime = round(hedef * KELIME_PER_SN)
                uyarilar.append(
                    f"Senaryo {kelime} kelime ≈ {tahmini:.0f} sn; hedef {hedef:.0f} sn "
                    f"(≈ {hedef_kelime} kelime). Metni ona göre kısalt veya uzat."
                )

    if aciklama is not None:
        if len(aciklama) > ACIKLAMA_MAX_KARAKTER:
            hatalar.append(f"Açıklama {len(aciklama)} karakter; en fazla {ACIKLAMA_MAX_KARAKTER} olmalı.")
        if re.search(r"#\w", aciklama):
            uyarilar.append("Açıklamanın içinde hashtag var; hashtag'leri `## Hashtagler` bölümüne taşı.")

    if hashtagler is not None:
        etiketler = re.findall(r"#\w+", hashtagler)
        if not (HASHTAG_MIN <= len(etiketler) <= HASHTAG_MAX):
            hatalar.append(f"{len(etiketler)} hashtag var; {HASHTAG_MIN}–{HASHTAG_MAX} arası olmalı.")
        tekrar = {e for e in etiketler if etiketler.count(e) > 1}
        if tekrar:
            uyarilar.append(f"Tekrarlanan hashtag: {', '.join(sorted(tekrar))}")

    return hatalar, uyarilar


def main():
    try:
        girdi = json.load(sys.stdin)
    except (json.JSONDecodeError, ValueError):
        return 0
    yol = (girdi.get("tool_input") or {}).get("file_path", "")
    p = Path(yol)
    if p.suffix != ".md" or "icerik" not in p.parts or not p.is_file():
        return 0

    metin = p.read_text(encoding="utf-8")
    alanlar, _ = frontmatter_ayir(metin)
    if not alanlar or alanlar.get("tur") != "video":
        return 0

    hatalar, uyarilar = denetle(metin)
    if hatalar:
        print(f"İçerik kalite kontrolü başarısız ({p.name}):", file=sys.stderr)
        for h in hatalar + uyarilar:
            print(f"- {h}", file=sys.stderr)
        print("Dosyayı düzeltip tekrar kaydet.", file=sys.stderr)
        return 2
    if uyarilar:
        mesaj = f"İçerik kalite kontrolü uyarıları ({p.name}):\n" + "\n".join(f"- {u}" for u in uyarilar)
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PostToolUse", "additionalContext": mesaj}},
                         ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())

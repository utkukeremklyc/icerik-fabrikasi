#!/usr/bin/env bash
# Kalite kontrol hook'unu örnek dosyalarla test eder.
set -u
KOK="$(cd "$(dirname "$0")/.." && pwd)"
HOOK="$KOK/hooks/scripts/icerik_kontrol.py"
basarisiz=0

calistir() { # $1=dosya  -> çıktı ve çıkış kodu
  printf '{"tool_name":"Write","tool_input":{"file_path":"%s"}}' "$1" | python3 "$HOOK" 2>&1
}

kontrol() { # $1=ad $2=dosya $3=beklenen_kod $4=beklenen_metin(opsiyonel)
  cikti="$(calistir "$2")"; kod=$?
  if [[ $kod -ne $3 ]] || { [[ -n "${4:-}" ]] && ! grep -q "$4" <<<"$cikti"; }; then
    echo "✗ $1 (kod=$kod, beklenen=$3)"; echo "$cikti" | sed 's/^/    /'; basarisiz=1
  else
    echo "✓ $1"
  fi
}

kontrol "geçerli örnek geçer"             "$KOK/ornekler/icerik/2026-12-02-sinav-haftasi-odaklanma.md" 0
kontrol "hatalı dosya engellenir"         "$KOK/tests/ornekler/icerik/hatali.md" 2 "selamlama"
kontrol "eksik bölüm yakalanır"           "$KOK/tests/ornekler/icerik/hatali.md" 2 "Kapanış"
kontrol "yanlış platform yakalanır"       "$KOK/tests/ornekler/icerik/hatali.md" 2 "platform"
kontrol "hashtag sayısı yakalanır"        "$KOK/tests/ornekler/icerik/hatali.md" 2 "1 hashtag"
kontrol "uzun senaryo uyarı verir"        "$KOK/tests/ornekler/icerik/uzun.md" 0 "additionalContext"
kontrol "icerik/ dışı dosya atlanır"      "$KOK/README.md" 0
kontrol "bozuk girdi atlanır"             "/yok/icerik/x.md" 0

exit $basarisiz

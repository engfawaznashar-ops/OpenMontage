#!/usr/bin/env bash
# Prepares a machine to produce «صالون أبو نومة» episodes.
# usage (from the OpenMontage repo root):  bash series/abu-nouma/setup.sh
# macOS or Linux. On Windows, run it inside WSL.
set -u
KIT="$(cd "$(dirname "$0")" && pwd)"
ok(){ printf '  \033[32m✓\033[0m %s\n' "$1"; }
bad(){ printf '  \033[31m✗\033[0m %s\n' "$1"; MISSING=1; }
MISSING=0

echo "== أدوات النظام =="
command -v ffmpeg  >/dev/null && ok "ffmpeg"  || bad "ffmpeg غير موجود (macOS: brew install ffmpeg · Ubuntu: sudo apt install ffmpeg)"
command -v ffprobe >/dev/null && ok "ffprobe" || bad "ffprobe غير موجود (يجي مع ffmpeg)"
command -v python3 >/dev/null && ok "python3" || bad "python3 غير موجود"
command -v node    >/dev/null && ok "node $(node -v 2>/dev/null)" || bad "node غير موجود (https://nodejs.org، نسخة 18 أو أحدث)"
command -v curl    >/dev/null && ok "curl"    || bad "curl غير موجود"

echo "== مكتبات بايثون =="
if command -v python3 >/dev/null; then
  python3 -m pip install -q -r "$KIT/requirements.txt" && ok "faster-whisper · numpy · librosa · Pillow" || bad "فشل تثبيت مكتبات بايثون"
fi

echo "== Playwright (للغلاف) و HyperFrames (للتركيب) =="
if command -v node >/dev/null; then
  # installed at the repo root so shot.js finds it from any projects/abu-nouma-epNN/assets/thumbs folder
  cd "$KIT/../.."
  { node -e "require('playwright')" >/dev/null 2>&1 || npm i --no-save -s playwright >/dev/null 2>&1; } \
    && npx -y playwright install chromium >/dev/null 2>&1 && ok "playwright + chromium" || bad "فشل تثبيت playwright"
  cd - >/dev/null
  npx -y hyperframes --version >/dev/null 2>&1 && ok "hyperframes (npx)" || bad "npx hyperframes ما اشتغل"
fi

echo "== مجلد المشاريع =="
ROOT="$(cd "$KIT/../.." && pwd)"
mkdir -p "$ROOT/projects" && ok "projects/ جاهز في $ROOT/projects (مستثنى من git)"

echo
if [ "$MISSING" = 0 ]; then echo "كل شي جاهز ✅"; else echo "في أشياء ناقصة ❌، ثبّتها وأعد التشغيل."; fi

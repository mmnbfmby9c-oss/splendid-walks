#!/usr/bin/env bash
# Runs every check against the app. Usage:
#   GUIDE_TEXT=/path/to/walk1-text.txt [GUIDE_TEXT2=/path/to/walk2-text.txt] [GUIDE_PHOTOS=/folder/of/photo-page-screenshots] tests/run_all.sh
# The guide's text and photos are not in this repo (they're from the book); point at your own copies.
cd "$(dirname "$0")/.." || exit 1
APP="$PWD/index.html"; OUT="$(mktemp -d)"; TEXT="${GUIDE_TEXT:?Set GUIDE_TEXT to a text file of the chapter}"
fail=0
for t in run2 coffee2 search2 openlist gest3 voice4 audio2b shots jump parts banner repeat maptest backup photopanel resilience; do
  res=$(timeout 240 python3 "tests/$t.py" "$APP" "$OUT" "$TEXT" 2>&1)
  if echo "$res" | grep -qiE "Traceback|errors \[[^]]"; then echo "FAIL  $t"; echo "$res" | tail -5; fail=1; else echo "ok    $t"; fi
done
res=$(cd "$OUT" && timeout 240 python3 "$OLDPWD/tests/walk2.py" "$APP" "${GUIDE_TEXT2:-none}" 2>&1)
if echo "$res" | grep -qiE "Traceback|errors \[[^]]"; then echo "FAIL  walk2"; echo "$res" | tail -5; fail=1; else echo "ok    walk2"; fi
res=$(cd "$OUT" && timeout 200 python3 "$OLDPWD/tests/setup.py" "$APP" 2 "${GUIDE_TEXT2:-none}" 2>&1)
if echo "$res" | grep -qiE "Traceback|errors \[[^]]"; then echo "FAIL  setup"; echo "$res" | tail -5; fail=1; else echo "ok    setup"; fi
echo "Screenshots: $OUT"; exit $fail

#!/bin/sh
# Rebuild memo_draft.pdf from memo_draft.md (pandoc -> typst).
cd "$(dirname "$0")"
TMP=$(mktemp)
python3 - "$TMP" <<'PY'
import sys
s=open('memo_draft.md').read().replace('**MEMORANDUM**\n\n','',1)
for k in ['**TO:**','**FROM:**','**DATE:**']:
    i=s.index(k); j=s.index('\n',i); s=s[:j]+'\\'+s[j:]
open(sys.argv[1],'w').write(s)
PY
pandoc "$TMP" -f markdown -t typst -o memo_body.typ
sed -i '' 's/^#divider()$/#line(length: 100%, stroke: 1.5pt + rgb("#fb7120"))/; s/^#horizontalrule$/#line(length: 100%, stroke: 1.5pt + rgb("#fb7120"))/' memo_body.typ
printf '#import "button.typ": dashbtn\n' | cat - memo_body.typ > memo_body.tmp && mv memo_body.tmp memo_body.typ
rm -f "$TMP"
typst compile --font-path /System/Library/AssetsV2/com_apple_MobileAsset_Font8/f176934755dc63066ca27be1d95f5a88979424d1.asset/AssetData memo.typ memo_draft.pdf

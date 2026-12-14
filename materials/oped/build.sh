#!/bin/sh
# Rebuild ../submission/oped_winton_hills.pdf from oped_draft_winton_hills.docx (pandoc -> typst).
cd "$(dirname "$0")"
pandoc oped_draft_winton_hills.docx -t typst --wrap=none -o oped_all.typ
python3 - <<'PY'
paras=[p for p in open('oped_all.typ').read().split('\n\n') if p.strip()]
open('oped_headline.typ','w').write(paras[0].strip()+'\n')
open('oped_byline.typ','w').write(paras[1].strip()+'\n')
open('oped_body.typ','w').write('\n\n'.join(paras[2:])+'\n')
PY
rm -f oped_all.typ
typst compile --root .. --font-path /System/Library/AssetsV2/com_apple_MobileAsset_Font8/f176934755dc63066ca27be1d95f5a88979424d1.asset/AssetData oped.typ ../submission/oped_winton_hills.pdf

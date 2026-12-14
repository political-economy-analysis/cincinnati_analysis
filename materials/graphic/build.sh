#!/bin/sh
# Rebuild the op-ed graphic: map panel (matplotlib) then the composed figure (Typst) as PDF and PNG.
cd "$(dirname "$0")"
FONTS=/System/Library/AssetsV2/com_apple_MobileAsset_Font8/f176934755dc63066ca27be1d95f5a88979424d1.asset/AssetData
/usr/bin/python3 make_map.py
typst compile --font-path "$FONTS" graphic.typ winton_hills_graphic.pdf
typst compile --font-path "$FONTS" --ppi 200 graphic.typ winton_hills_graphic.png

#!/bin/sh
# Rebuild the appendix: refresh model outputs and tables, then typeset (root = final_pre_work so code can be read).
cd "$(dirname "$0")/.."
FONTS=/System/Library/AssetsV2/com_apple_MobileAsset_Font8/f176934755dc63066ca27be1d95f5a88979424d1.asset/AssetData
/usr/bin/python3 technical/cost_bond_model.py > /dev/null
/usr/bin/python3 appendix/make_tables.py > /dev/null
typst compile --root . --font-path "$FONTS" appendix/appendix.typ appendix/appendix.pdf

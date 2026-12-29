#!/usr/bin/env python3
"""Corregeix les respostes del lab 1.  Ús: comprova.py GRUP respostes.txt   (línies: clau = valor)"""
import pathlib, sys, tempfile
from genera import genera

if len(sys.argv) != 3:
    sys.exit(__doc__)
with tempfile.TemporaryDirectory() as t:
    bones = genera(sys.argv[1], pathlib.Path(t))
meves = {}
for linia in pathlib.Path(sys.argv[2]).read_text(encoding='utf-8').splitlines():
    if '=' in linia and not linia.lstrip().startswith('#'):
        k, v = linia.split('=', 1)
        meves[k.strip()] = v.strip()
be = 0
for k, v in bones.items():
    ok = meves.get(k) == v
    be += ok
    print(f'BÉ   {k}' if ok else f"NO   {k}: has posat «{meves.get(k, '')}»")
print(f'{be} de {len(bones)}')
sys.exit(be != len(bones))

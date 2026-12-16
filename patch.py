#!/usr/bin/env python3
import hashlib
import shutil
import sys
from pathlib import Path

if len(sys.argv) != 2:
    sys.exit("Usage: python3 patch.py /path/to/LatisPro.exe")

path = Path(sys.argv[1])
data = bytearray(path.read_bytes())

# making sure its the same version cuz im pretty sure itd be diff offsets otherwise
expected = "abb47cd08755bba234b4dc09c5898ee250bb91cc11a068d2d903a29faa1e4f88"
if hashlib.sha256(data).hexdigest() != expected:
    sys.exit("Unsupported executable version.")

# patch
offset = 0x61B1D3
original = bytes.fromhex("80 7D FF 00 75 05")
patched = bytes.fromhex("C6 45 FF 01 EB 05")

# cooked
if data[offset:offset+6] != original:
    sys.exit("Unexpected bytes.")

# backup old exe incase and patch
backup = path.with_suffix(".exe.bak")
shutil.copy2(path, backup)
data[offset:offset+6] = patched
path.write_bytes(data)

print("Patch successfully applied !")

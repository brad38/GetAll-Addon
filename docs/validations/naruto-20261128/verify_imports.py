"""Inspect PE import/export tables as data. No game or Microsoft installer executes."""
from pathlib import Path
import hashlib
import json
import struct
import sys
import zipfile

CACHE = Path(sys.argv[1]).resolve()
ROOT = CACHE / "msvc-proof"
COMPONENTS = ("msvcp140.dll", "msvcp140_1.dll", "msvcp140_2.dll",
              "msvcp140_atomic_wait.dll", "vcruntime140.dll", "vcruntime140_1.dll")

def pe(data):
    if data[:2] != b"MZ":
        raise ValueError("Not PE")
    h = struct.unpack_from("<I", data, 0x3C)[0]
    if data[h:h+4] != b"PE\0\0":
        raise ValueError("PE signature")
    machine, count = struct.unpack_from("<HH", data, h + 4)
    optional_size = struct.unpack_from("<H", data, h + 20)[0]
    opt = h + 24
    if machine != 0x8664 or struct.unpack_from("<H", data, opt)[0] != 0x20B:
        raise ValueError("Not AMD64 PE32+")
    sections = []
    for i in range(count):
        length, address, raw_size, pointer = struct.unpack_from("<IIII", data, opt + optional_size + i*40 + 8)
        sections.append((address, max(length, raw_size), pointer))
    def offset(rva):
        for address, length, pointer in sections:
            if address <= rva < address + length:
                result = pointer + rva - address
                if not 0 <= result < len(data):
                    raise ValueError("Invalid RVA bounds")
                return result
        raise ValueError("Unknown RVA")
    def cstring(rva):
        a = offset(rva)
        b = data.index(0, a)
        if b-a > 8192:
            raise ValueError("Oversized PE name")
        return data[a:b].decode("ascii")
    return opt+112, offset, cstring

def imports(data):
    dd, off, text = pe(data)
    rva = struct.unpack_from("<I", data, dd+8)[0]
    result = {}
    if not rva:
        return result
    pos = off(rva)
    while any(data[pos:pos+20]):
        lookup, _, _, name, table = struct.unpack_from("<IIIII", data, pos)
        dll = text(name).lower()
        q = off(lookup or table)
        names = []
        while True:
            value = struct.unpack_from("<Q", data, q)[0]
            if not value:
                break
            names.append("#" + str(value & 0xFFFF) if value >> 63 else text(value + 2))
            q += 8
        result[dll] = names
        pos += 20
    return result

def exports(data):
    dd, off, text = pe(data)
    rva = struct.unpack_from("<I", data, dd)[0]
    q = off(rva)
    base, funcs, names, funcs_rva, names_rva, ordinals_rva = struct.unpack_from("<IIIIII", data, q+16)
    if funcs > 100000 or names > 100000:
        raise ValueError("Oversized export table")
    result = set()
    for i in range(funcs):
        if struct.unpack_from("<I", data, off(funcs_rva) + i*4)[0]:
            result.add("#" + str(base+i))
    for i in range(names):
        result.add(text(struct.unpack_from("<I", data, off(names_rva)+i*4)[0]))
    return result

available = {name: exports((ROOT/"runtime"/(name+"_amd64")).read_bytes()) for name in COMPONENTS}
result = []
for key in ("rise", "bond"):
    manifest = json.loads((CACHE/key/"manifest.json").read_text(encoding="utf-8"))
    with zipfile.ZipFile(CACHE/key/manifest["asset"]["name"]) as archive:
        for entry in manifest["files"]:
            if not entry["path"].lower().endswith((".exe", ".dll")):
                continue
            data = archive.read(entry["path"])
            for module, symbols in imports(data).items():
                if module not in available:
                    continue
                missing = sorted(set(symbols) - available[module])
                result.append({"profile": key, "file": entry["path"], "file_sha256": hashlib.sha256(data).hexdigest(),
                               "dependency": module, "import_count": len(symbols), "missing_exports": missing})
report = {"method": "PE32+ import names/ordinals compared with pinned Microsoft 14.44.35211 export tables; no runtime execution",
          "components": json.loads((ROOT/"components.json").read_text()),
          "checks": result, "passed": all(not x["missing_exports"] for x in result)}
(ROOT/"import-export-verification.json").write_bytes((json.dumps(report, indent=2)+"\n").encode())
print(json.dumps({"passed": report["passed"], "checks":len(result), "missing":[x for x in result if x["missing_exports"]]}))
if not report["passed"]:
    raise SystemExit(1)

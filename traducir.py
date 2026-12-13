"""Generate Spanish resources from IORegistryExplorer 3.0.2 (14) on macOS."""
import hashlib
import json
import plistlib
import subprocess
import sys
from pathlib import Path

base = Path(__file__).resolve().parent
app = Path(sys.argv[1] if len(sys.argv) > 1 else "/Applications/IORegistryExplorer.app")
source = app / "Contents/Resources/English.lproj"
target = base / "es.lproj"
if app.resolve() in target.resolve().parents or target.exists():
    sys.exit("Usa una carpeta nueva fuera de la aplicación.")
resources = {}
for name, (digest, changes) in json.loads((base / "es.json").read_text("utf8")).items():
    if Path(name).name != name or not name.endswith((".strings", ".nib")):
        sys.exit("Nombre de recurso incorrecto.")
    path = source / name
    if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        sys.exit(f"Falta {name} o es incompatible. Se requiere IORegistryExplorer 3.0.2 (14).")
    if name.endswith(".strings"):
        obj = json.loads(subprocess.check_output(
            ["/usr/bin/plutil", "-convert", "json", "-o", "-", str(path)]))
        keys = sorted(obj)
        for index, translation in changes.items():
            obj[keys[int(index)]] = translation
    else:
        obj = plistlib.loads(path.read_bytes())
        items = obj["$objects"]
        for index, field, translation, offset in changes:
            if len(items) != offset:
                sys.exit("Secuencia de traducción incorrecta.")
            items[index][field] = plistlib.UID(offset)
            items.append(translation)
    resources[name] = plistlib.dumps(obj, fmt=plistlib.FMT_BINARY,
                                     sort_keys=name.endswith(".strings"))
target.mkdir()
for name, content in resources.items():
    (target / name).write_bytes(content)
print("Traducción lista en", target)

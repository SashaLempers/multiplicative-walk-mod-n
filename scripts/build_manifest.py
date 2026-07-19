
#!/usr/bin/env python3
from __future__ import annotations
import hashlib, json, subprocess
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "manifest"
EXCLUDE = {"MANIFEST.json", "MANIFEST_SEAL.json", "SHA256SUMS.txt"}
SKIP = {".git", ".work", "__pycache__", ".pytest_cache", "runtime_logs"}
MODIFIED = set(subprocess.check_output(
    ["git", "-C", str(ROOT), "diff", "--name-only", "-z", "HEAD", "--"]
).decode("utf-8", errors="surrogateescape").split("\0"))

def h(p):
    x = hashlib.sha256()
    with p.open("rb") as f:
        for b in iter(lambda: f.read(1024*1024), b""): x.update(b)
    return x.hexdigest()

def canonical_bytes(p, rel):
    if rel not in MODIFIED:
        return subprocess.check_output(["git", "-C", str(ROOT), "show", f"HEAD:{rel}"])
    oid = subprocess.check_output([
        "git", "-C", str(ROOT), "hash-object", "-w",
        f"--path={rel}", "--filters", str(p),
    ], text=True).strip()
    return subprocess.check_output(["git", "-C", str(ROOT), "cat-file", "blob", oid])
rows=[]
for p in sorted(ROOT.rglob("*"), key=lambda item: item.relative_to(ROOT).as_posix()):
    if not p.is_file(): continue
    relp=p.relative_to(ROOT)
    if any(part in SKIP for part in relp.parts): continue
    if p.parent == OUT and p.name in EXCLUDE: continue
    if p.suffix in {".pyc", ".pyo", ".aux", ".log", ".out"}: continue
    rel = relp.as_posix()
    data = canonical_bytes(p, rel)
    rows.append({"path":rel, "size_bytes":len(data), "sha256":hashlib.sha256(data).hexdigest()})
OUT.mkdir(exist_ok=True)
(OUT / "SHA256SUMS.txt").write_bytes("".join(f"{r['sha256']}  {r['path']}\n" for r in rows).encode("utf-8"))
manifest={"schema":"prime.manifest.v0.1", "file_count":len(rows), "payload_bytes":sum(r["size_bytes"] for r in rows), "files":rows}
raw=json.dumps(manifest, ensure_ascii=False, sort_keys=True, indent=2)+"\n"
(OUT / "MANIFEST.json").write_bytes(raw.encode("utf-8"))
seal={"schema":"prime.manifest_seal.v0.1", "manifest_sha256":hashlib.sha256(raw.encode()).hexdigest(), "sha256sums_sha256":h(OUT / "SHA256SUMS.txt")}
(OUT / "MANIFEST_SEAL.json").write_bytes((json.dumps(seal, sort_keys=True, indent=2)+"\n").encode("utf-8"))
print(json.dumps({"status":"PASS", "file_count":len(rows), "seal":seal}, indent=2))

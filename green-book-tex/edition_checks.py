"""Audit per-path coverage and pinned provenance. Run from green-book-tex."""
import csv
from collections import Counter
import re
from pathlib import Path

here = Path(__file__).resolve().parent
rows = list(csv.DictReader((here / "inventory.tsv").open(), delimiter="\t"))
inventory = {r["path"]: (r["blob_sha"], r["status"]) for r in rows}
assert len(rows) == len(inventory) == 161
assert all(re.fullmatch(r"[a-f0-9]{40}", sha) for sha, _ in inventory.values())
assert Counter(status for _, status in inventory.values()) == {
    "draft-transcribed": 114, "annotated-edition": 46, "duplicate-annotated": 1
}
main = (here / "GreenBook.tex").read_text()
patterns = {
    "scan": ("metric-tensor/{0}.jpeg", 1),
    "subscan": ("metric-tensor/{0}/{1}.jpeg", 2),
    "coscan": ("metric-tensor/metricky_tensor_rozpinajici_se_vesmir/{1}.jpeg", 2),
    "wavescan": ("hyperspace-waves-packets/{0}.jpeg", 1),
    "nlscan": ("non-local-transformer/{0}.jpeg", 1),
    "phscan": ("philadelphia/{1}", 2),
}
paths = []
for command, (template, n) in patterns.items():
    pattern = r"^\\" + command + r"\{([^{}]*)\}" * n
    paths.extend("green-book/" + template.format(*match).replace(r"\%20", " ") for match in
                 (m.groups() for m in re.finditer(pattern, main, re.M)))
assert len(paths) == len(set(paths)) == 114
assert set(paths) == {p for p, (_, status) in inventory.items() if status == "draft-transcribed"}
ann = (here / "remaining_scans.tex").read_text()
pairs = re.findall(r"^% SOURCE: (.+?) ([a-f0-9]{40})$", ann, re.M)
assert len(pairs) == 47 and len(dict(pairs)) == 47
assert dict(pairs) == {p: sha for p, (sha, status) in inventory.items() if status != "draft-transcribed"}
assert set(paths).isdisjoint(dict(pairs))
assert set(paths) | set(dict(pairs)) == set(inventory)
for p, sha in pairs:
    assert "6ab1903d6d671fa2839f78e3fdf93454101d8813/" + p in ann
    assert r"\texttt{" + sha + "}" in ann
assert r"\input{remaining_scans.tex}" in main
duplicate = "green-book/scanned-calculations/chyba_je_zde.jpg"
original = "green-book/scanned-calculations/03-chyba_je_zde.jpg"
assert inventory[duplicate][0] == inventory[original][0]
# When run from an actual repository checkout, verify every original blob.
source = here.parent / "green-book"
if source.is_dir():
    import hashlib
    actual = {str(p.relative_to(here.parent)) for p in source.rglob("*")
              if p.is_file() and p.suffix.lower() in {".jpg", ".jpeg", ".png"}}
    assert actual == set(inventory)
    for p, (sha, _) in inventory.items():
        data = (here.parent / p).read_bytes()
        assert hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest() == sha
print("PASS: 161/161 unique scan paths, 114 draft + 46 condensed + 1 duplicate; all pinned")

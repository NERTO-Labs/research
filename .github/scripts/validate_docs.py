"""Repository document checks for NERTO Labs research (run by .github/workflows/docs-check.yml).

Fails (exit 1) on: broken relative links, unlinked documents, proposal ID problems,
likely secrets or personal identifiers, model weights or binary files, oversized
files, and unfilled template placeholders outside templates/.
Warns (does not fail) on hypothesis/threshold lines in proposals/ not labeled prospective.

Run from anywhere: python3 -I .github/scripts/validate_docs.py
"""
import os
import re
import subprocess
import sys
from collections import Counter, defaultdict

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SELF = os.path.relpath(os.path.abspath(__file__), ROOT)
MAX_BYTES = 1_000_000
WEIGHT_EXT = (".gguf", ".safetensors", ".bin", ".pt", ".pth", ".ckpt", ".onnx", ".h5")

errors, warnings = [], []


def all_files():
    """Files Git would include (tracked + untracked, minus ignored); falls back to a directory walk."""
    try:
        res = subprocess.run(
            ["git", "-C", ROOT, "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
            capture_output=True, check=True,
        )
        listed = [p for p in res.stdout.decode("utf-8").split("\0") if p]
        return sorted(p for p in listed if os.path.isfile(os.path.join(ROOT, p)))
    except (OSError, subprocess.CalledProcessError):
        pass
    out = []
    for d, ds, fs in os.walk(ROOT):
        ds[:] = [x for x in ds if x != ".git"]
        for f in fs:
            out.append(os.path.relpath(os.path.join(d, f), ROOT).replace(os.sep, "/"))
    return sorted(out)


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
        return fh.read()


files = all_files()

# 1. Files: no weights, binaries or oversized files.
text_files = []
for f in files:
    path = os.path.join(ROOT, f)
    size = os.path.getsize(path)
    if f.lower().endswith(WEIGHT_EXT):
        errors.append(f"{f}: model-weight/binary extension is not allowed in Git")
        continue
    if size > MAX_BYTES:
        errors.append(f"{f}: {size} bytes exceeds {MAX_BYTES}; store large artifacts outside Git with a manifest")
    with open(path, "rb") as fh:
        data = fh.read()
    try:
        data.decode("utf-8")
        if b"\0" in data:
            raise UnicodeDecodeError("utf-8", data, 0, 1, "NUL byte")
        text_files.append(f)
    except UnicodeDecodeError:
        errors.append(f"{f}: binary or non-UTF-8 file")

md = [f for f in text_files if f.endswith(".md")]

# 2. Relative links resolve; every document outside .github/ is linked from somewhere.
link = re.compile(r"\]\(([^)\s]+)\)")
inbound = defaultdict(set)
for f in md:
    for target in link.findall(read(f)):
        if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target) or target.startswith("#"):
            continue
        p = os.path.normpath(os.path.join(os.path.dirname(f), target.split("#")[0])).replace(os.sep, "/")
        if not os.path.exists(os.path.join(ROOT, p)):
            errors.append(f"{f}: broken relative link -> {target}")
        inbound[p].add(f)
for f in md:
    if f != "README.md" and not f.startswith(".github/") and f not in inbound:
        errors.append(f"{f}: not linked from any other document (add it to README 'Start here' or a section README)")

# 3. Research IDs: proposal H1 matches filename, no duplicates, referenced projects exist.
seen = Counter()
for f in md:
    if f.startswith("proposals/"):
        first = read(f).splitlines()[0] if read(f) else ""
        m = re.match(r"# (NERTO-RP-\d{3}) ", first)
        expected = os.path.basename(f)[:-3]
        if not m or m.group(1) != expected:
            errors.append(f"{f}: first heading must start with '# {expected} '")
        else:
            seen[m.group(1)] += 1
for k, v in seen.items():
    if v > 1:
        errors.append(f"duplicate proposal ID {k}")
for f in md:
    for pid in set(re.findall(r"\bNERTO-RP-\d{3}\b", read(f))):
        if not os.path.exists(os.path.join(ROOT, "proposals", pid + ".md")) and f != "METHODOLOGY.md":
            errors.append(f"{f}: references {pid} but proposals/{pid}.md does not exist")

# 4. Likely secrets and personal identifiers.
sensitive = re.compile(
    r"\b(?:\d{1,3}\.){3}\d{1,3}\b"                      # IPv4 address
    r"|\b(?:[0-9A-Fa-f]{2}[:-]){5}[0-9A-Fa-f]{2}\b"     # MAC address
    r"|[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"  # email address
    r"|AKIA[0-9A-Z]{16}"                                # AWS access key
    r"|gh[pousr]_[A-Za-z0-9]{20,}"                      # GitHub token
    r"|sk-[A-Za-z0-9]{20,}"                             # API secret key
    r"|BEGIN [A-Z ]*PRIVATE KEY"                        # private key block
    r"|/home/[a-z]|/Users/[A-Za-z]|[A-Za-z]:\\Users"    # local home paths
)
for f in text_files:
    if f == SELF:
        continue
    for i, line in enumerate(read(f).splitlines(), 1):
        m = sensitive.search(line)
        if m:
            errors.append(f"{f}:{i}: possible secret or personal identifier '{m.group(0)}'")

# 5. Unfilled template placeholders outside templates/.
placeholder = re.compile(r"\[(?:value|values|name|levels|actual|after run)\]|\bTODO\b|\bTBD\b|lorem ipsum", re.I)
for f in md:
    if f.startswith("templates/") or f.startswith(".github/"):
        continue
    for i, line in enumerate(read(f).splitlines(), 1):
        if placeholder.search(line):
            errors.append(f"{f}:{i}: unfilled placeholder")

# 6. Warning only: hypothesis/threshold lines in proposals not labeled prospective.
for f in md:
    if not f.startswith("proposals/"):
        continue
    heading = ""
    for i, line in enumerate(read(f).splitlines(), 1):
        if line.startswith("#"):
            heading = line
            continue
        if re.search(r"\bH[01]:|hypothesis (?:is|that)|candidate hypothesis|threshold", line, re.I):
            if not re.search("prospective", line + heading, re.I):
                warnings.append(f"{f}:{i}: hypothesis/threshold text not labeled prospective")

for w in warnings:
    print(f"::warning::{w}")
for e in errors:
    print(f"::error::{e}")
print(f"checked {len(files)} files ({len(md)} Markdown): {len(errors)} error(s), {len(warnings)} warning(s)")
sys.exit(1 if errors else 0)

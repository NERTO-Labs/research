"""Repository document checks for NERTO Labs research (run by .github/workflows/docs-check.yml).

Fails (exit 1) on:
  - model weights, binary or oversized files;
  - broken relative links, and broken #anchors in links to Markdown files
    (GitHub heading ids; links inside code spans and fenced blocks are ignored);
  - documents not linked from any other document;
  - proposal ID problems: first heading must match the file name, no duplicates,
    referenced NERTO-RP-NNN proposals must exist;
  - research IDs that do not match the formats in METHODOLOGY.md section 10
    (NERTO-RP-NNN, NERTO-RP-NNN-EXP-NNN, NERTO-TR-YYYY-NNN, NERTO-DS-NNN), outside templates/;
    the NNN/YYYY notation itself is accepted;
  - program IDs: the README "Research Programs" table must list exactly PROGRAMS, and
    hyphenated AI-/AGI-/COG- tokens must be one of PROGRAMS;
  - proposal Status lines (templates/research-proposal.md): the first line after the
    title must start with "Status:" and hold exactly one evidence label E0-E5 and
    one maturity label RML-0..RML-8 (METHODOLOGY.md sections 5 and 6);
  - the README project index (table under "Initial Research Projects") must list every
    proposal, with one program ID per row and Evidence/Maturity equal to the proposal's
    Status line; the RESEARCH_AGENDA.md "Program ID" column must hold one program ID per row;
  - likely secrets or personal identifiers;
  - unfilled template placeholders outside templates/.
Warns (does not fail) on hypothesis/threshold lines in proposals/ not labeled prospective.

Known limits: heading ids are computed from the heading source (inline links, code and
simple emphasis are reduced to text); setext headings are not recognized. A NEURO typo is
caught only where program IDs are checked as table cells, since the token check covers
hyphenated IDs only.

Run from anywhere: python3 -I .github/scripts/validate_docs.py
"""
import html
import os
import re
import subprocess
import sys
import urllib.parse
from collections import Counter, defaultdict

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SELF = os.path.relpath(os.path.abspath(__file__), ROOT)
MAX_BYTES = 1_000_000
WEIGHT_EXT = (".gguf", ".safetensors", ".bin", ".pt", ".pth", ".ckpt", ".onnx", ".h5")

# Canonical program IDs (README "Research Programs" table).
PROGRAMS = ("AI-SYS", "AGI-ORCH", "COG-ARCH", "NEURO")
# Research ID formats (METHODOLOGY.md section 10).
ID_TOKEN = re.compile(r"\bNERTO-[A-Z]{2}-[A-Za-z0-9-]*[A-Za-z0-9]")
ID_FORMAT = re.compile(r"NERTO-RP-\d{3}(?:-EXP-\d{3})?|NERTO-TR-\d{4}-\d{3}|NERTO-DS-\d{3}")
# Format notation used in docs (e.g. "NERTO-RP-NNN-EXP-NNN") is allowed.
ID_NOTATION = re.compile(r"NERTO-RP-NNN(?:-EXP-NNN)?|NERTO-TR-YYYY-NNN|NERTO-DS-NNN")
PROGRAM_TOKEN = re.compile(r"\b(?:AI|AGI|COG)-[A-Z]+\b")
UPPER_TOKEN = re.compile(r"\b[A-Z][A-Z0-9]+(?:-[A-Z0-9]+)*\b")
EVIDENCE = re.compile(r"\bE\d+\b")
MATURITY = re.compile(r"\bRML-?\d+\b")
EVIDENCE_OK = re.compile(r"E[0-5]")
MATURITY_OK = re.compile(r"RML-[0-8]")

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


_cache = {}


def read(rel):
    if rel not in _cache:
        with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
            _cache[rel] = fh.read()
    return _cache[rel]


def strip_code(text):
    """Blank fenced blocks and inline code spans, keeping line numbers and columns."""
    out, fence = [], None
    for line in text.splitlines():
        m = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if fence:
            if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence):
                fence = None
            out.append("")
            continue
        if m:
            fence = m.group(1)
            out.append("")
            continue
        out.append(re.sub(r"(`+)(?:(?!\1).)+?\1", lambda s: " " * len(s.group(0)), line))
    return out


def headings(rel):
    """Text of ATX headings outside fenced blocks."""
    found, fence = [], None
    for line in read(rel).splitlines():
        m = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if fence:
            if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence):
                fence = None
            continue
        if m:
            fence = m.group(1)
            continue
        h = re.match(r"^ {0,3}#{1,6}[ \t]+(.*?)(?:[ \t]+#+)?[ \t]*$", line)
        if h:
            found.append(h.group(1))
    return found


def slug(text):
    """GitHub heading id: one hyphen per space, punctuation dropped, lowercase."""
    t = html.unescape(text)
    t = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", t)
    t = t.replace("`", "")
    t = re.sub(r"(\*\*|__|\*|_)(?=\S)(.+?)(?<=\S)\1", r"\2", t)
    t = t.strip().lower()
    t = re.sub(r"[^\w\- ]", "", t)
    return t.replace(" ", "-")


_anchors = {}


def anchors(rel):
    if rel not in _anchors:
        used = set()
        for text in headings(rel):
            base = s = slug(text)
            n = 0
            while s in used:
                n += 1
                s = f"{base}-{n}"
            used.add(s)
        _anchors[rel] = used
    return _anchors[rel]


def split_row(line):
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|") and not s.endswith("\\|"):
        s = s[:-1]
    return [c.strip() for c in re.split(r"(?<!\\)\|", s)]


def find_table(rel, section, required):
    """First table whose header has all `required` columns, under heading `section`
    (or anywhere in the file if section is None).

    Returns (header list, [(line number, cells)]) or None.
    """
    lines = read(rel).splitlines()
    start, level = 0, 0
    if section is not None:
        for i, line in enumerate(lines):
            m = re.match(r"^(#{1,6})[ \t]+(.*?)[ \t]*$", line)
            if m and m.group(2) == section:
                start, level = i + 1, len(m.group(1))
                break
        else:
            return None
    i = start
    while i < len(lines):
        m = re.match(r"^(#{1,6})[ \t]", lines[i])
        if m and level and len(m.group(1)) <= level:
            return None
        if lines[i].lstrip().startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|?\s*:?-{3,}", lines[i + 1]):
            header = split_row(lines[i])
            rows = []
            j = i + 2
            while j < len(lines) and lines[j].lstrip().startswith("|"):
                rows.append((j + 1, split_row(lines[j])))
                j += 1
            if all(r in header for r in required):
                return header, rows
            i = j
            continue
        i += 1
    return None


def check_program_cell(where, cell):
    tokens = UPPER_TOKEN.findall(cell)
    bad = [t for t in tokens if t not in PROGRAMS]
    if bad or len(tokens) != 1:
        errors.append(f"{where}: program cell '{cell}' must name exactly one of {', '.join(PROGRAMS)}")


def labels(where, text, kind):
    """Return the single evidence (kind='E') or maturity (kind='RML') label in text, or None."""
    found = (EVIDENCE if kind == "E" else MATURITY).findall(text)
    ok = EVIDENCE_OK if kind == "E" else MATURITY_OK
    name = "evidence label E0-E5" if kind == "E" else "maturity label RML-0..RML-8"
    if len(found) != 1 or not ok.fullmatch(found[0]):
        errors.append(f"{where}: must contain exactly one {name} (found {found or 'none'})")
        return None
    return found[0]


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

# 2. Relative links and anchors resolve; every document outside .github/ is linked from somewhere.
link = re.compile(r"\]\(\s*(?:<([^>]+)>|([^)\s]+))(?:\s+\"[^\"]*\")?\s*\)")
inbound = defaultdict(set)
for f in md:
    for line in strip_code(read(f)):
        for m in link.finditer(line):
            target = m.group(1) or m.group(2)
            if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target):
                continue
            path, _, frag = target.partition("#")
            if path:
                p = os.path.normpath(os.path.join(os.path.dirname(f), urllib.parse.unquote(path))).replace(os.sep, "/")
                if not os.path.exists(os.path.join(ROOT, p)):
                    errors.append(f"{f}: broken relative link -> {target}")
                    continue
                inbound[p].add(f)
            else:
                p = f
            if not frag:
                continue
            doc = p
            if os.path.isdir(os.path.join(ROOT, p)):
                doc = os.path.normpath(os.path.join(p, "README.md")).replace(os.sep, "/")
            if doc.endswith(".md") and os.path.isfile(os.path.join(ROOT, doc)):
                if urllib.parse.unquote(frag) not in anchors(doc):
                    errors.append(f"{f}: broken anchor -> {target}")
for f in md:
    if f != "README.md" and not f.startswith(".github/") and f not in inbound:
        errors.append(f"{f}: not linked from any other document (add it to README 'Start here' or a section README)")

# 3. Research IDs: proposal H1 matches filename, no duplicates, referenced projects exist.
seen = Counter()
proposals = sorted(f for f in md if f.startswith("proposals/"))
for f in proposals:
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

# 3b. Research ID formats (METHODOLOGY.md section 10) and program ID tokens.
for f in md:
    for i, line in enumerate(read(f).splitlines(), 1):
        if not f.startswith("templates/"):
            for tok in ID_TOKEN.findall(line):
                if not ID_FORMAT.fullmatch(tok) and not ID_NOTATION.fullmatch(tok):
                    errors.append(f"{f}:{i}: malformed research ID '{tok}' (see METHODOLOGY.md section 10)")
        for tok in PROGRAM_TOKEN.findall(line):
            if tok not in PROGRAMS:
                errors.append(f"{f}:{i}: unknown program ID '{tok}' (canonical: {', '.join(PROGRAMS)})")

# 3c. Proposal Status lines: one evidence label and one maturity label.
status = {}
for f in proposals:
    lines = read(f).splitlines()
    rest = [(i, l) for i, l in enumerate(lines[1:], 2) if l.strip()]
    if not rest or not rest[0][1].startswith("Status:"):
        errors.append(f"{f}: the first line after the title must start with 'Status:'")
        continue
    i, line = rest[0]
    e = labels(f"{f}:{i}", line, "E")
    r = labels(f"{f}:{i}", line, "RML")
    status[os.path.basename(f)[:-3]] = (e, r)

# 3d. README program table and project index; RESEARCH_AGENDA program column.
if os.path.isfile(os.path.join(ROOT, "README.md")):
    prog = find_table("README.md", "Research Programs", ["ID"])
    if not prog:
        errors.append("README.md: 'Research Programs' table with an 'ID' column not found")
    else:
        col = prog[0].index("ID")
        ids = [cells[col] for _, cells in prog[1] if len(cells) > col]
        if sorted(ids) != sorted(PROGRAMS):
            errors.append(f"README.md: 'Research Programs' IDs {ids} must be exactly {list(PROGRAMS)}")
    idx = find_table("README.md", "Initial Research Projects", ["ID", "Program", "Evidence", "Maturity"])
    if not idx:
        errors.append("README.md: project index table (ID, Program, Evidence, Maturity) under 'Initial Research Projects' not found")
    else:
        header, rows = idx
        c = {h: header.index(h) for h in ("ID", "Program", "Evidence", "Maturity")}
        listed = set()
        for n, cells in rows:
            where = f"README.md:{n}"
            if len(cells) < len(header):
                errors.append(f"{where}: project index row has {len(cells)} cells, header has {len(header)}")
                continue
            pids = sorted(set(re.findall(r"NERTO-RP-\d{3}", cells[c["ID"]])))
            if len(pids) != 1:
                errors.append(f"{where}: ID cell must name exactly one proposal (found {pids or 'none'})")
                continue
            pid = pids[0]
            listed.add(pid)
            check_program_cell(where, cells[c["Program"]])
            e = labels(where + " Evidence", cells[c["Evidence"]], "E")
            r = labels(where + " Maturity", cells[c["Maturity"]], "RML")
            if pid in status:
                pe, pr = status[pid]
                if e and pe and e != pe:
                    errors.append(f"{where}: Evidence {e} does not match proposals/{pid}.md Status line ({pe})")
                if r and pr and r != pr:
                    errors.append(f"{where}: Maturity {r} does not match proposals/{pid}.md Status line ({pr})")
        for f in proposals:
            pid = os.path.basename(f)[:-3]
            if pid not in listed:
                errors.append(f"README.md: project index has no row for {pid}")
if os.path.isfile(os.path.join(ROOT, "RESEARCH_AGENDA.md")):
    agenda = find_table("RESEARCH_AGENDA.md", None, ["Program ID"])
    if agenda:
        col = agenda[0].index("Program ID")
        for n, cells in agenda[1]:
            check_program_cell(f"RESEARCH_AGENDA.md:{n}", cells[col] if len(cells) > col else "")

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
for f in proposals:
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

#!/usr/bin/env python3
"""Check that BoxFamily/Spec.lean copies the Formal Conjectures definitions verbatim.

Python standard library only; reads files, writes nothing; exit status 0 if every check passes.

1. upstream/IntegralBoxUniqueness.lean.txt is the file
   FormalConjectures/Arxiv/2602.02349/IntegralBoxUniqueness.lean of
   google-deepmind/formal-conjectures at commit 599cfdfc8758de33186b134b3da34563305b7e9c:
   its git blob id is the one recorded for that path at that commit (anyone can compare it with
   `git ls-tree 599cfdfc8758de33186b134b3da34563305b7e9c FormalConjectures/Arxiv/2602.02349/`
   in a clone of that repository).
2. The block of BoxFamily/Spec.lean between the lines `-- BEGIN VERBATIM EXCERPT ...` and
   `-- END VERBATIM EXCERPT` occurs in the upstream file, byte for byte, exactly once, and it
   contains the declarations SideTuple, halfSurfaceArea, IsAdmissible, IsMinimizer and the two
   Decidable instances.
3. The body of `def MinimumSurfaceBoxUnique : Prop :=` in Spec.lean equals the statement of the
   upstream theorem `minimum_surface_box_unique` (the text between its colon and `:= by`), with
   white space ignored.
4. Outside the excerpt, Spec.lean declares nothing but MinimumSurfaceBoxUnique.
5. Main.lean and BoxFamily.lean state their results with these definitions: outside comments,
   Main.lean has the line `import BoxFamily.Spec`, both have the line `open BoxFamily.Spec`, and
   neither they nor Core.lean define SideTuple, halfSurfaceArea, IsAdmissible, IsMinimizer or
   MinimumSurfaceBoxUnique themselves.  (checks/verify_4_sources_and_logs.py also checks, in the
   recorded output of `#check`, that the main statements as elaborated use BoxFamily.Spec.)
"""
import hashlib
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UPSTREAM = os.path.join(ROOT, "upstream", "IntegralBoxUniqueness.lean.txt")
SPEC = os.path.join(ROOT, "BoxFamily", "Spec.lean")

UPSTREAM_COMMIT = "599cfdfc8758de33186b134b3da34563305b7e9c"
UPSTREAM_BLOB = "366f0f33f3971cdbb24b1b813683383cbdb4eb57"
UPSTREAM_SHA256 = "2f328778d00b9df53407d3bcd4a9143fd5b178c2799bf76f8e2195b385b40f01"

RESULTS = []


def check(label, ok, detail=""):
    RESULTS.append(bool(ok))
    print("%s  %s%s" % ("PASS" if ok else "FAIL", label, ("   [%s]" % detail) if detail else ""))


def strip_lean_comments(src):
    """SRC without comments and docstrings (nested /- -/ blocks and -- lines)."""
    out, i, depth, n = [], 0, 0, len(src)
    while i < n:
        if src.startswith("/-", i):
            depth += 1
            i += 2
        elif depth and src.startswith("-/", i):
            depth -= 1
            i += 2
        elif depth:
            i += 1
        elif src.startswith("--", i):
            j = src.find("\n", i)
            i = n if j < 0 else j
        else:
            out.append(src[i])
            i += 1
    return "".join(out)


def read_bytes(path):
    with open(path, "rb") as fh:
        return fh.read()


def main():
    up = read_bytes(UPSTREAM)
    blob = hashlib.sha1(b"blob %d\0" % len(up) + up).hexdigest()
    check("[1] upstream copy: git blob id of FormalConjectures/Arxiv/2602.02349/"
          "IntegralBoxUniqueness.lean at commit %s" % UPSTREAM_COMMIT[:12],
          blob == UPSTREAM_BLOB, blob)
    sha = hashlib.sha256(up).hexdigest()
    check("[1] upstream copy: SHA-256", sha == UPSTREAM_SHA256, sha[:16] + "...")

    spec = read_bytes(SPEC)
    m = re.search(rb"\n-- BEGIN VERBATIM EXCERPT[^\n]*\n(.*?\n)-- END VERBATIM EXCERPT\n", spec, re.S)
    check("[2] Spec.lean contains one marked excerpt", m is not None
          and spec.count(b"-- BEGIN VERBATIM EXCERPT") == 1
          and spec.count(b"-- END VERBATIM EXCERPT") == 1)
    if m is None:
        return finish()
    excerpt = m.group(1)
    check("[2] the excerpt occurs in the upstream file byte for byte, exactly once",
          up.count(excerpt) == 1, "%d bytes, %d lines" % (len(excerpt), excerpt.count(b"\n")))
    names = re.findall(rb"^(?:abbrev|def|instance)\s+([^\s{(:]*)", excerpt, re.M)
    check("[2] the excerpt declares SideTuple, halfSurfaceArea, IsAdmissible, IsMinimizer and two "
          "instances", names == [b"SideTuple", b"halfSurfaceArea", b"IsAdmissible", b"", b"IsMinimizer", b""],
          ", ".join(n.decode() or "instance" for n in names))

    ut = up.decode("utf-8")
    st = spec.decode("utf-8")
    mu = re.search(r"theorem minimum_surface_box_unique\s*:(.*?):=\s*by", ut, re.S)
    ms = re.search(r"def MinimumSurfaceBoxUnique\s*:\s*Prop\s*:=(.*?)\n\s*\nend BoxFamily\.Spec", st, re.S)
    ok = mu is not None and ms is not None and "".join(mu.group(1).split()) == "".join(ms.group(1).split())
    check("[3] MinimumSurfaceBoxUnique is the statement of the upstream theorem "
          "minimum_surface_box_unique (white space ignored)", ok,
          " ".join(ms.group(1).split()) if ms else "not found")

    outside = st[:st.index("-- BEGIN VERBATIM EXCERPT")] + st[st.index("-- END VERBATIM EXCERPT"):]
    outside = re.sub(r"/-.*?-/", "", outside, flags=re.S)          # drop comments and docstrings
    outside = re.sub(r"--[^\n]*", "", outside)
    decls = re.findall(r"^\s*(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+|noncomputable\s+)*"
                       r"(abbrev|def|instance|theorem|lemma|axiom|opaque|structure|class|inductive|"
                       r"macro|syntax|notation|set_option|attribute|variable|open|universe|namespace|"
                       r"end|section|import)\b([^\n]*)", outside, re.M)
    kinds = [(k, rest.split()[0] if rest.split() else "") for k, rest in decls]
    expected = [("import", "Mathlib.Algebra.BigOperators.Group.Finset.Defs"),
                ("import", "Mathlib.Data.Fintype.Pi"),
                ("namespace", "BoxFamily.Spec"),
                ("def", "MinimumSurfaceBoxUnique"),
                ("end", "BoxFamily.Spec")]
    check("[4] outside the excerpt Spec.lean has only its imports, the namespace and "
          "MinimumSurfaceBoxUnique", kinds == expected, "; ".join("%s %s" % kv for kv in kinds))

    bad = []
    for rel in ("BoxFamily.lean", os.path.join("BoxFamily", "Main.lean"),
                os.path.join("BoxFamily", "Core.lean")):
        with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
            src = fh.read()
        for name in ("SideTuple", "halfSurfaceArea", "IsAdmissible", "IsMinimizer",
                     "MinimumSurfaceBoxUnique"):
            if re.search(r"^\s*(?:abbrev|def|structure|class|inductive|opaque|axiom)\s+(?:\S*\.)?%s\b"
                         % name, src, re.M):
                bad.append("%s defines %s" % (rel, name))
    with open(os.path.join(ROOT, "BoxFamily", "Main.lean"), encoding="utf-8") as fh:
        main_code = strip_lean_comments(fh.read())
    with open(os.path.join(ROOT, "BoxFamily.lean"), encoding="utf-8") as fh:
        root_code = strip_lean_comments(fh.read())
    opened = re.compile(r"^open BoxFamily\.Spec[ \t]*$", re.M)
    check("[5] BoxFamily.lean and Main.lean use the copied definitions (open BoxFamily.Spec) and do "
          "not redefine them",
          not bad and opened.search(main_code) and opened.search(root_code)
          and re.search(r"^import BoxFamily\.Spec[ \t]*$", main_code, re.M), "; ".join(bad))
    return finish()


def finish():
    failed = RESULTS.count(False)
    print()
    print("%d checks, %d failed" % (len(RESULTS), failed))
    return 1 if failed or not RESULTS else 0


if __name__ == "__main__":
    sys.exit(main())

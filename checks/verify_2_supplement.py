#!/usr/bin/env python3
"""Run the verifier and the certificate check of the computational supplement, and compare the
manuscript with the Lean sources.

Python standard library only; reads files, writes nothing; exit status 0 if every check passes.

1. supplement/code/verify.py --members supplement/data/family_members_s_le_40000.txt: the
   stand-alone verifier of the experiment (an unchanged copy; supplement/README.md).  It
   recomputes every finite computation of the manuscript (the identities of Section 3, Table 1
   and the local conditions, the coefficients of Proposition 4.3 and of all unbalanced
   distributions, the Sturm certificates of Proposition 4.3 and Remark 4.4, the member
   (282,-275) and the search s <= 320 behind the least volume, the published examples, the
   lifting lemma on small cases, the constants of Sections 5 and 6) and must end with
   "N checks, 0 failed".  Its check [11] ends with a comparison of the note with the Lean
   package in the layout of the experiment archive; in this repository it skips that comparison
   and says so in one INFO line, and check 3 below makes the same comparison here.
2. supplement/code/prop43_certificate.py check: checks the certificate
   supplement/certificates/prop43_coefficients.txt (unchanged copies) and must end with
   "certificate VALID".
3. paper/note.tex against the Lean sources: the Lean statement printed in the section "Formal
   verification and reproducibility" is the statement of BoxFamily.main_theorem in
   BoxFamily/Main.lean (white space removed), and the table of SHA-256 checksums printed there
   gives, for each of BoxFamily.lean, BoxFamily/Spec.lean, BoxFamily/Core.lean and
   BoxFamily/Main.lean, the checksum of that file.
4. supplement/ against the experiment archive: every file listed in supplement/SHA256SUMS.archive
   (the archive's own checksums of the 41 files copied from it) is present with that checksum,
   and supplement/code, certificates, data and logs contain no other file.
"""
import contextlib
import hashlib
import io
import os
import re
import runpy
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SUPPLEMENT = os.path.join(ROOT, "supplement")

RESULTS = []


def check(label, ok, detail=""):
    RESULTS.append(bool(ok))
    print("%s  %s%s" % ("PASS" if ok else "FAIL", label, ("   [%s]" % detail) if detail else ""))
    sys.stdout.flush()


def run_script(path, args):
    """Run a Python program of the supplement in this interpreter, as if called with `args`;
    return (exit status, printed output)."""
    buf = io.StringIO()
    saved = sys.argv
    sys.argv = [path] + args
    status = 0
    try:
        with contextlib.redirect_stdout(buf):
            try:
                runpy.run_path(path, run_name="__main__")
            except SystemExit as e:
                status = e.code if isinstance(e.code, int) else (0 if e.code is None else 1)
    finally:
        sys.argv = saved
    return status, buf.getvalue()


def main():
    verify = os.path.join(SUPPLEMENT, "code", "verify.py")
    members = os.path.join(SUPPLEMENT, "data", "family_members_s_le_40000.txt")
    status, out = run_script(verify, ["--members", members])
    print("---- output of supplement/code/verify.py --members "
          "supplement/data/family_members_s_le_40000.txt")
    print(out.rstrip())
    print("----")
    last = out.strip().splitlines()[-1] if out.strip() else ""
    npass = sum(1 for line in out.splitlines() if line.startswith("PASS"))
    nfail = sum(1 for line in out.splitlines() if line.startswith("FAIL"))
    check("[1] supplement/code/verify.py: every check passes", status == 0 and nfail == 0
          and last == "%d checks, 0 failed" % npass and npass >= 47, last)

    cert = os.path.join(SUPPLEMENT, "code", "prop43_certificate.py")
    status, out = run_script(cert, ["check"])
    print("---- output of supplement/code/prop43_certificate.py check")
    print(out.rstrip())
    print("----")
    check("[2] supplement/code/prop43_certificate.py check: certificate of Proposition 4.3 valid",
          status == 0 and out.strip().splitlines()[-1] == "certificate VALID"
          and "partitions verified: 278 of 278" in out)

    with open(os.path.join(ROOT, "paper", "note.tex"), encoding="utf-8") as fh:
        tex = fh.read()
    with open(os.path.join(ROOT, "BoxFamily", "Main.lean"), encoding="utf-8") as fh:
        src = fh.read()
    printed = tex[tex.index("\\begin{verbatim}") + len("\\begin{verbatim}"):tex.index("\\end{verbatim}")]
    i = src.index("theorem main_theorem")
    stated = src[i:src.index(":= by", i)]
    check("[3] the Lean statement printed in paper/note.tex is the statement of main_theorem in "
          "BoxFamily/Main.lean (white space removed)",
          "".join(printed.split()) == "".join(stated.split()),
          "%d non-blank characters" % len("".join(stated.split())))
    sums = []
    for rel in ("BoxFamily.lean", "BoxFamily/Spec.lean", "BoxFamily/Core.lean", "BoxFamily/Main.lean"):
        with open(os.path.join(ROOT, *rel.split("/")), "rb") as fh:
            sums.append((rel, hashlib.sha256(fh.read()).hexdigest()))
    # the table: \texttt{FILE}\\ followed by \texttt{CHECKSUM}\\
    table = re.findall(r"\\texttt\{(BoxFamily[A-Za-z./]*\.lean)\}\\\\\s*\\texttt\{([0-9a-f]{64})\}", tex)
    check("[3] the table of SHA-256 checksums in paper/note.tex gives for BoxFamily.lean, "
          "BoxFamily/Spec.lean, BoxFamily/Core.lean and BoxFamily/Main.lean the checksum of that "
          "file", table == sums,
          ", ".join("%s %s..." % (rel, h[:12]) for rel, h in sums) if table == sums
          else "printed: %s" % ["%s %s..." % (rel, h[:12]) for rel, h in table])

    listed, bad = [], []
    with open(os.path.join(SUPPLEMENT, "SHA256SUMS.archive"), encoding="utf-8") as fh:
        for line in fh:
            m = re.match(r"^([0-9a-f]{64})  (\S+)$", line.rstrip("\n"))
            if not m:
                bad.append("unreadable line: %r" % line[:60])
                continue
            path = os.path.join(SUPPLEMENT, *m.group(2).split("/"))
            listed.append(m.group(2))
            if not os.path.isfile(path):
                bad.append("missing: " + m.group(2))
                continue
            with open(path, "rb") as f:
                if hashlib.sha256(f.read()).hexdigest() != m.group(1):
                    bad.append("changed: " + m.group(2))
    present = []
    for top in ("code", "certificates", "data", "logs"):
        for dirpath, dirnames, filenames in os.walk(os.path.join(SUPPLEMENT, top)):
            dirnames[:] = [d for d in dirnames if not d.startswith(".") and d != "__pycache__"]
            for f in filenames:
                if not f.startswith("."):
                    present.append(os.path.relpath(os.path.join(dirpath, f), SUPPLEMENT)
                                   .replace(os.sep, "/"))
    bad += ["not listed: " + f for f in sorted(set(present) - set(listed))]
    check("[4] supplement/SHA256SUMS.archive: the %d files copied from the experiment archive are "
          "present with the archive's checksums, and there are no others" % len(listed),
          listed and not bad, "; ".join(bad[:5]))

    failed = RESULTS.count(False)
    print()
    print("%d checks, %d failed" % (len(RESULTS), failed))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

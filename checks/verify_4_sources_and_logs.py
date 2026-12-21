#!/usr/bin/env python3
"""Scan the Lean sources and check the recorded transcripts in logs/ against this repository.

Python standard library only; reads files, writes nothing; exit status 0 if every check passes.

The transcripts are written by tools/replay.sh.  Each starts with the command that produced it,
and its second line records the digest of the input files of the run: the SHA-256 of the list
of their checksums that logs/01_environment.txt gives.  The input files are all files of the
repository except logs/, Markdown files, and files and directories whose name begins with a dot
other than .gitignore.  (No file of the package lies in such a directory, and Lean cannot import
from one; caches that a replay environment may create there are not inputs.)

1. Text scan of every .lean file of the repository (comments and string literals removed): no
   `sorry`, `admit`, `axiom` declaration, `native_decide`, `decide +native`, `native := true`,
   `ofReduceBool`, `ofReduceNat`, `trustCompiler`, `implemented_by`, `extern`, `unsafe`,
   `opaque` or `debug.skipKernelTC`.
2. logs/01_environment.txt lists the SHA-256 of every input file, and each listed checksum is
   that of the file as it is now.  The digest of this list was recorded at the start and at the
   end of the run (no input changed during the run), and every other transcript, and each run in
   logs/08_python_checks.txt, records the same digest: all transcripts come from one run on
   exactly the present files.
3. logs/02_lake_build.txt (`lake build`): exit status 0, "Build completed successfully", no
   warning and no error, and every module of the package (BoxFamily and BoxFamily.*, as given by
   the .lean files) was compiled ("Built ...").
4. logs/03_axioms.txt (`lake env lean BoxFamily/Audit.lean`): `#print axioms` was run for exactly
   the statements named in BoxFamily/Audit.lean, and each depends on exactly propext,
   Classical.choice and Quot.sound.  As elaborated (`#check`, full names), Theorem 2.1 and the
   example are stated with BoxFamily.Spec.SideTuple and BoxFamily.Spec.IsMinimizer, and the
   refutation is exactly `¬BoxFamily.Spec.MinimumSurfaceBoxUnique`.
5. logs/04_leanchecker.txt and logs/05_leanchecker_fresh.txt: leanchecker on all modules of the
   package, and `leanchecker --fresh BoxFamily` (the package and everything it imports, from
   scratch), each with exit status 0.
6. logs/06_fidelity_build.txt and logs/07_fidelity_leanchecker.txt: the project fidelity/ was
   built against the Formal Conjectures package with no warning and no error, and its statements
   depend on no axioms beyond the three standard ones.  As elaborated (`#check`, full names),
   they are exactly the equations of each copied definition with the definition of the same name
   in Arxiv.«2602.02349» and of BoxFamily.Spec.MinimumSurfaceBoxUnique with the statement of the
   theorem minimum_surface_box_unique of that file, and the results are stated with that file's
   own definitions (the two refutations exactly).  leanchecker replayed the module Fidelity and the Formal Conjectures statement
   file with exit status 0.
7. logs/08_python_checks.txt: checks 1, 2 and 3, check 3 up to s <= 200000, and checks 5
   and 6 were run in this order and ended with exit status 0 and no failed check.
"""
import hashlib
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STANDARD = "[propext, Classical.choice, Quot.sound]"
FC = "Arxiv.«2602.02349»."
LOGS = ["01_environment.txt", "02_lake_build.txt", "03_axioms.txt", "04_leanchecker.txt",
        "05_leanchecker_fresh.txt", "06_fidelity_build.txt", "07_fidelity_leanchecker.txt",
        "08_python_checks.txt"]
PYTHON_RUNS = ["python3 -I checks/verify_1_spec_copy.py",
               "python3 -I checks/verify_2_supplement.py",
               "python3 -I checks/verify_3_search_counts.py",
               "python3 -I checks/verify_3_search_counts.py 200000",
               "python3 -I checks/verify_5_roberts_example.py",
               "python3 -I checks/verify_6_recurrence.py"]

# The statements as elaborated, white space removed: a string is the exact statement, a list holds
# substrings that the statement must contain.
VOLUME = "436562491500608696898589560250102453026438043"
EXPECT_AUDIT = {
    "BoxFamily.Paper.theorem_2_1": [
        "Squarefree(p11*p12*p13*p21*p22*p23*p31*p32*p33)",
        "BoxFamily.Spec.SideTuple(p11*p12*p13*p21*p22*p23*p31*p32*p33)3",
        "BoxFamily.Spec.IsMinimizerd↔d=dR∨d=dC"],
    "BoxFamily.Paper.example_282_exactly_two": [
        "BoxFamily.Spec.SideTuple" + VOLUME + "3", "BoxFamily.Spec.IsMinimizerd↔d=dR∨d=dC"],
    "BoxFamily.Paper.minimum_surface_box_unique_false": "¬BoxFamily.Spec.MinimumSurfaceBoxUnique",
}
STATEMENT = "∀(n:ℕ),1≤n→∀(k:ℕ),2≤k→∃!d," + FC + "IsMinimizerd"
EXPECT_FIDELITY = {
    "Fidelity.sideTuple_eq": "BoxFamily.Spec.SideTuple=" + FC + "SideTuple",
    "Fidelity.halfSurfaceArea_eq": "@BoxFamily.Spec.halfSurfaceArea=@" + FC + "halfSurfaceArea",
    "Fidelity.isAdmissible_eq": "@BoxFamily.Spec.IsAdmissible=@" + FC + "IsAdmissible",
    "Fidelity.isMinimizer_eq": "@BoxFamily.Spec.IsMinimizer=@" + FC + "IsMinimizer",
    "Fidelity.statement_eq": "BoxFamily.Spec.MinimumSurfaceBoxUnique=" + STATEMENT,
    "Fidelity.main_theorem": [
        "Squarefree(p11*p12*p13*p21*p22*p23*p31*p32*p33)",
        FC + "SideTuple(p11*p12*p13*p21*p22*p23*p31*p32*p33)3",
        FC + "IsMinimizerd↔d=dR∨d=dC"],
    "Fidelity.exactly_two": [FC + "SideTuple(BoxFamily.volsu)3", FC + "IsMinimizerd↔d=dR∨d=dC"],
    "Fidelity.not_unique_282": "¬∃!d," + FC + "IsMinimizerd",
    "Fidelity.example_282_exactly_two": [FC + "SideTuple" + VOLUME + "3",
                                         FC + "IsMinimizerd↔d=dR∨d=dC"],
    "Fidelity.repo_statement_false": "¬" + STATEMENT,
}
# the restated results must not use the copies
FIDELITY_RESULTS = ["Fidelity.main_theorem", "Fidelity.exactly_two", "Fidelity.not_unique_282",
                    "Fidelity.example_282_exactly_two", "Fidelity.repo_statement_false"]

RESULTS = []
MISSING = []


def check(label, ok, detail=""):
    RESULTS.append(bool(ok))
    print("%s  %s%s" % ("PASS" if ok else "FAIL", label, ("   [%s]" % detail) if detail else ""))


def read(rel):
    with open(os.path.join(ROOT, *rel.split("/")), encoding="utf-8") as fh:
        return fh.read()


def read_log(name):
    """The transcript logs/NAME, or the empty string (which fails every check) if it is missing."""
    try:
        return read("logs/" + name)
    except FileNotFoundError:
        MISSING.append(name)
        return ""


def missing_note(*names):
    gone = [n for n in names if n in MISSING]
    return ("missing: logs/" + ", logs/".join(gone)) if gone else ""


def strip_lean_comments(src):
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
        elif src[i] == '"':
            j = i + 1
            while j < n and src[j] != '"':
                j += 2 if src[j] == "\\" else 1
            i = j + 1
        else:
            out.append(src[i])
            i += 1
    return "".join(out)


def repo_files():
    """All files of the repository except those in directories whose name begins with a dot
    (.git, .lake and the like) or in __pycache__, and except files whose name begins with a dot
    other than .gitignore."""
    files = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if not d.startswith(".") and d != "__pycache__"]
        for f in filenames:
            if f.startswith(".") and f != ".gitignore":
                continue
            files.append(os.path.relpath(os.path.join(dirpath, f), ROOT).replace(os.sep, "/"))
    return sorted(files)


def sha256_file(rel):
    with open(os.path.join(ROOT, *rel.split("/")), "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def first_line(text):
    lines = text.splitlines()
    return lines[0] if lines else ""


def log_status(text):
    m = re.findall(r"^exit status: (\d+)$", text, re.M)
    return int(m[-1]) if m else None


def squash(text):
    return "".join(text.split())


def messages(text, start):
    """The messages in TEXT whose first line matches START (a regex with a group `name`), each
    with its indented continuation lines, as {name: message without white space}."""
    out, current = {}, None
    for line in text.splitlines():
        m = start.match(line)
        if m:
            current = m.group("name")
            out[current] = squash(line[m.end():])
        elif current is not None and line[:1] in (" ", "\t"):
            out[current] += squash(line)
        else:
            current = None
    return out


def compare(found, expected, forbidden=(), forbidden_in=()):
    """Names whose message is missing, differs from the expected statement (a string), lacks an
    expected part (a list), or has a forbidden part."""
    bad = []
    for name, parts in expected.items():
        text = found.get(name)
        if text is None:
            bad.append(name)
        elif isinstance(parts, str):
            if text != parts:
                bad.append(name)
        elif any(p not in text for p in parts):
            bad.append(name)
        elif name in forbidden_in and any(f in text for f in forbidden):
            bad.append(name)
    return bad


def main():
    files = repo_files()
    lean_files = [f for f in files if f.endswith(".lean")]
    modules = sorted(f[:-len(".lean")].replace("/", ".") for f in lean_files
                     if f == "BoxFamily.lean" or f.startswith("BoxFamily/"))
    logs = dict((name, read_log(name)) for name in LOGS)

    # [1] text scan
    pattern = re.compile(r"\b(sorry|admit|native_decide|implemented_by|extern|unsafe|opaque|"
                         r"ofReduceBool|ofReduceNat|trustCompiler)\b|\+\s*native\b|"
                         r"\bnative\s*:=\s*true\b|"
                         r"^\s*(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+|noncomputable\s+)*axiom\b|"
                         r"debug\.skipKernelTC", re.M)
    hits = []
    for rel in lean_files:
        code = strip_lean_comments(read(rel))
        for m in pattern.finditer(code):
            hits.append("%s: %s" % (rel, m.group(0).strip()))
    check("[1] text scan of the %d .lean files: no sorry, admit, axiom, native_decide, "
          "decide +native, ofReduceBool, trustCompiler, implemented_by, extern, unsafe, opaque"
          % len(lean_files), not hits and lean_files,
          "; ".join(hits) if hits else ", ".join(lean_files))

    # [2] the input files and the digest in every transcript
    env = logs["01_environment.txt"]
    listed = dict((name, h) for h, name in re.findall(r"^([0-9a-f]{64})  (\S.*)$", env, re.M))
    inputs = [f for f in files if not f.startswith("logs/") and not f.endswith(".md")]
    sums = dict((f, sha256_file(f)) for f in inputs)
    missing = [f for f in inputs if f not in listed]
    extra = [f for f in listed if f not in sums]
    changed = [f for f in inputs if f in listed and listed[f] != sums[f]]
    check("[2] logs/01_environment.txt lists the SHA-256 of all %d input files, and each is the "
          "checksum of the file as it is now" % len(inputs),
          not missing and not extra and not changed and inputs and env,
          missing_note("01_environment.txt") or
          ("not listed: %s; listed but not present: %s; changed: %s" % (missing, extra, changed)
           if missing or extra or changed else "%d files" % len(inputs)))
    block = "".join("%s  %s\n" % (sums[f], f) for f in inputs)
    digest = hashlib.sha256(block.encode("utf-8")).hexdigest()
    stale = []
    start = re.search(r"^inputs: ([0-9a-f]{64}) ", env, re.M)
    end = re.search(r"^inputs at the end of the run: ([0-9a-f]{64})$", env, re.M)
    if not (start and start.group(1) == digest and end and end.group(1) == digest):
        stale.append("01_environment.txt")
    for name in LOGS[1:7]:
        lines = logs[name].splitlines()
        if len(lines) < 2 or lines[1] != "inputs: " + digest:
            stale.append(name)
    lines = logs["08_python_checks.txt"].splitlines()
    runs = [i for i, line in enumerate(lines) if line.startswith("$ ")]
    if not runs or any(i + 1 >= len(lines) or lines[i + 1] != "inputs: " + digest for i in runs):
        stale.append("08_python_checks.txt")
    check("[2] every transcript records the digest of these input files (%s...), and the "
          "digest was the same at the end of the run" % digest[:12], not stale,
          "other digest or none: logs/" + ", logs/".join(stale) if stale else "")

    # [3] the build
    b = logs["02_lake_build.txt"]
    bad = [l for l in b.splitlines() if re.match(r"\s*(warning|error)\b|.*declaration uses|^[⚠✖]", l)]
    built = set(re.findall(r"^\S+ \[\d+/\d+\] Built (\S+)", b, re.M))
    unbuilt = [m for m in modules if m not in built]
    check("[3] logs/02_lake_build.txt: lake build succeeded without warnings or errors, and the "
          "%d modules of the package were compiled" % len(modules),
          first_line(b) == "$ (cd ./ && lake build)" and log_status(b) == 0
          and "Build completed successfully" in b and not bad and not unbuilt and modules,
          missing_note("02_lake_build.txt") or "; ".join(bad[:3] + ["not compiled: %s" % m
                                                                    for m in unbuilt]))

    # [4] axioms and elaborated statements
    named = re.findall(r"^#print axioms (\S+)", read("BoxFamily/Audit.lean"), re.M)
    ax = logs["03_axioms.txt"]
    printed = re.findall(r"'(\S+)' depends on axioms: (\[[^\]]*\])", ax)
    ok = (first_line(ax) == "$ (cd ./ && lake env lean BoxFamily/Audit.lean)"
          and log_status(ax) == 0 and [n for n, _ in printed] == named
          and all(a == STANDARD for _, a in printed) and "sorryAx" not in ax
          and "ofReduceBool" not in ax and "trustCompiler" not in ax)
    check("[4] logs/03_axioms.txt: the %d statements named in BoxFamily/Audit.lean depend exactly "
          "on propext, Classical.choice, Quot.sound" % len(named), ok and named,
          missing_note("03_axioms.txt") or "%d printed" % len(printed))
    found = messages(ax, re.compile(r"^@?(?P<name>BoxFamily\.[\w.]+) : "))
    wrong = compare(found, EXPECT_AUDIT)
    check("[4] logs/03_axioms.txt: as elaborated, Theorem 2.1, the example and the refutation use "
          "BoxFamily.Spec.SideTuple, IsMinimizer and MinimumSurfaceBoxUnique", not wrong,
          missing_note("03_axioms.txt") or ("not as expected: " + ", ".join(wrong) if wrong else ""))

    # [5] leanchecker
    t = logs["04_leanchecker.txt"]
    m = re.match(r"\$ \(cd \./ && lake env leanchecker ([^()]+)\)$", first_line(t))
    check("[5] logs/04_leanchecker.txt: kernel replay of the %d modules of the package, exit "
          "status 0" % len(modules),
          m and sorted(m.group(1).split()) == modules and log_status(t) == 0 and modules,
          missing_note("04_leanchecker.txt") or (m.group(1) if m else ""))
    t = logs["05_leanchecker_fresh.txt"]
    check("[5] logs/05_leanchecker_fresh.txt: kernel replay from scratch of the package and all "
          "modules it imports, exit status 0",
          first_line(t) == "$ (cd ./ && lake env leanchecker --fresh BoxFamily)"
          and log_status(t) == 0, missing_note("05_leanchecker_fresh.txt"))

    # [6] the separate project against Formal Conjectures
    fb = logs["06_fidelity_build.txt"]
    bad = [l for l in fb.splitlines() if re.match(r"\s*(warning|error)\b|.*declaration uses|^[⚠✖]", l)]
    fprinted = re.findall(r"'(\S+)' (?:depends on axioms: (\[[^\]]*\])|does not depend on any axioms)", fb)
    fnamed = re.findall(r"^#print axioms (\S+)", read("fidelity/Fidelity.lean"), re.M)
    ok = (first_line(fb) == "$ (cd ./fidelity && lake build)" and log_status(fb) == 0
          and re.search(r"^\S+ \[\d+/\d+\] Built Fidelity\b", fb, re.M)
          and "Build completed successfully" in fb and not bad
          and [n for n, _ in fprinted] == fnamed and all(a in ("", STANDARD) for _, a in fprinted))
    check("[6] logs/06_fidelity_build.txt: fidelity/ built against Formal Conjectures without "
          "warnings or errors; its %d statements use no axioms beyond the standard three"
          % len(fnamed), ok and fnamed,
          missing_note("06_fidelity_build.txt") or "; ".join(bad[:3]))
    found = messages(fb, re.compile(r"^info: [^:]+:\d+:\d+: @?(?P<name>Fidelity\.\w+) : "))
    wrong = compare(found, EXPECT_FIDELITY, forbidden=("BoxFamily.Spec",),
                    forbidden_in=FIDELITY_RESULTS)
    check("[6] logs/06_fidelity_build.txt: as elaborated, the copied definitions and the statement "
          "equal those of Formal Conjectures, and the results are stated with its definitions",
          not wrong, missing_note("06_fidelity_build.txt") or
          ("not as expected: " + ", ".join(wrong) if wrong else "%d statements" % len(found)))
    t = logs["07_fidelity_leanchecker.txt"]
    check("[6] logs/07_fidelity_leanchecker.txt: kernel replay of the module Fidelity and of the "
          "Formal Conjectures statement file, exit status 0",
          first_line(t) == "$ (cd ./fidelity && lake env leanchecker Fidelity "
                           "FormalConjectures.Arxiv.«2602.02349».IntegralBoxUniqueness)"
          and log_status(t) == 0, missing_note("07_fidelity_leanchecker.txt"))

    # [7] the Python checks
    p = logs["08_python_checks.txt"]
    commands = re.findall(r"^\$ (.*)$", p, re.M)
    statuses = re.findall(r"^exit status: (\d+)$", p, re.M)
    finals = re.findall(r"^(\d+) checks, (\d+) failed$", p, re.M)
    check("[7] logs/08_python_checks.txt: the %d runs of checks 1, 2, 3, 5 and 6 passed"
          % len(PYTHON_RUNS),
          commands == PYTHON_RUNS and statuses == ["0"] * len(PYTHON_RUNS)
          and len(finals) >= len(PYTHON_RUNS) and all(f == "0" for _, f in finals)
          and "FAILED:" not in p,
          missing_note("08_python_checks.txt") or "exit statuses %s" % statuses)

    failed = RESULTS.count(False)
    print()
    print("%d checks, %d failed" % (len(RESULTS), failed))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

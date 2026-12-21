#!/usr/bin/env bash
# Writes the transcripts in logs/ (see logs/README.md):
#   01_environment.txt        date, system, toolchain, the SHA-256 of every input file, and the
#                             digest of that list at the start and at the end of the run
#   02_lake_build.txt         lake build of the package after removing its build directory
#                             (Mathlib and the other dependencies are not rebuilt)
#   03_axioms.txt             lean BoxFamily/Audit.lean: #print axioms and #check of the main
#                             statements
#   04_leanchecker.txt        leanchecker on the five modules of the package
#   05_leanchecker_fresh.txt  leanchecker --fresh BoxFamily: replays the package and every module
#                             it imports (Lean core and the Mathlib modules used), from scratch
#   06_fidelity_build.txt     lake build of fidelity/ (against the Formal Conjectures package)
#   07_fidelity_leanchecker.txt  leanchecker on the module Fidelity and the Formal Conjectures file
#   08_python_checks.txt      checks/verify_1 to verify_3, verify_3 up to s <= 200000, verify_5,
#                             verify_6
# Every transcript starts with its command; the next line records the digest of the input files
# (the SHA-256 of the list of their checksums in 01_environment.txt).
# Usage: tools/replay.sh, in a clone where `lake exe cache get` has been run in the top directory
# and `lake update` (or a build) has fetched the dependencies of fidelity/.  Needs elan and python3.
# Exit status 0 only if every step succeeded and no input file changed during the run.
# checks/verify_4_sources_and_logs.py then checks the transcripts against the files of the
# repository.
set -u
cd "$(dirname "$0")/.." || exit 2
REPO="$(pwd -P)"
LOGS="$REPO/logs"
mkdir -p "$LOGS"
FAILED=0

sanitize() {
  # no absolute paths of this machine in the transcripts (on macOS /tmp is /private/tmp)
  sed -e "s#$REPO#<repo>#g" -e "s#${REPO#/private}#<repo>#g" -e "s#$HOME#~#g"
}

# The input files: what git lists (tracked, or untracked and not ignored), without logs/, Markdown
# files, and hidden files and directories other than .gitignore.  `inputs list` prints
# "SHA-256  path" for each, `inputs digest` the SHA-256 of that list.
INPUTS_PY='
import hashlib, sys
block = ""
for name in sys.stdin.read().split("\n"):
    if not name or name.startswith("logs/") or name.endswith(".md"):
        continue
    if any(part.startswith(".") and part != ".gitignore" for part in name.split("/")):
        continue
    with open(name, "rb") as fh:
        block += "%s  %s\n" % (hashlib.sha256(fh.read()).hexdigest(), name)
if sys.argv[1] == "list":
    sys.stdout.write(block)
else:
    print(hashlib.sha256(block.encode("utf-8")).hexdigest())
'
inputs() {
  git ls-files --cached --others --exclude-standard | LC_ALL=C sort | python3 -I -c "$INPUTS_PY" "$1"
}

step() {
  # step LOGFILE DIR COMMAND...: run COMMAND in DIR, record command, input digest, output,
  # exit status and time
  local name="$1" dir="$2"
  shift 2
  local log="$LOGS/$name" tmp
  tmp="$(mktemp)"
  local rel="${dir#"$REPO"}"
  rel="${rel#/}"
  printf '$ (cd ./%s && %s)\ninputs: %s\n' "$rel" "$*" "$DIGEST" > "$log"
  local t0 t1 status
  t0=$(date +%s)
  (cd "$dir" && "$@") > "$tmp" 2>&1
  status=$?
  t1=$(date +%s)
  sanitize < "$tmp" >> "$log"
  rm -f "$tmp"
  printf 'exit status: %s\nwall time: %s s\n' "$status" "$((t1 - t0))" >> "$log"
  if [ "$status" -ne 0 ]; then FAILED=1; fi
  printf '%-28s exit status %s, %s s\n' "$name" "$status" "$((t1 - t0))"
}

# 01: environment, checksums of all inputs, and their digest
DIGEST="$(inputs digest)"
{
  echo "date (UTC): $(date -u '+%Y-%m-%d %H:%M:%S')"
  echo "system: $(uname -srm)"
  echo "elan: $(elan --version 2>&1 | head -1)"
  echo "lean-toolchain: $(cat lean-toolchain)"
  echo "lean: $(lake env lean --version 2>&1 | head -1)"
  echo "lake: $(lake --version 2>&1 | head -1)"
  echo "python3: $(python3 --version 2>&1)"
  echo "git: parent commit $(git rev-parse HEAD 2>/dev/null)"
  echo
  echo "inputs: $DIGEST (SHA-256 of the list below)"
  echo
  echo "SHA-256 of the input files (git ls-files --cached --others --exclude-standard,"
  echo "without logs/, *.md, and hidden files and directories other than .gitignore):"
  inputs list
} 2>&1 | sanitize > "$LOGS/01_environment.txt"
echo "01_environment.txt           written"

rm -rf "$REPO/.lake/build"
step 02_lake_build.txt "$REPO" lake build
step 03_axioms.txt "$REPO" lake env lean BoxFamily/Audit.lean
step 04_leanchecker.txt "$REPO" lake env leanchecker BoxFamily BoxFamily.Spec BoxFamily.Core \
  BoxFamily.Main BoxFamily.Audit
step 05_leanchecker_fresh.txt "$REPO" lake env leanchecker --fresh BoxFamily

rm -rf "$REPO/fidelity/.lake/build"
step 06_fidelity_build.txt "$REPO/fidelity" lake build
step 07_fidelity_leanchecker.txt "$REPO/fidelity" lake env leanchecker Fidelity \
  'FormalConjectures.Arxiv.«2602.02349».IntegralBoxUniqueness'

{
  for c in "checks/verify_1_spec_copy.py" "checks/verify_2_supplement.py" \
           "checks/verify_3_search_counts.py" "checks/verify_3_search_counts.py 200000" \
           "checks/verify_5_roberts_example.py" "checks/verify_6_recurrence.py"; do
    echo "\$ python3 -I $c"
    echo "inputs: $DIGEST"
    t0=$(date +%s)
    # shellcheck disable=SC2086
    python3 -I $c
    status=$?
    t1=$(date +%s)
    echo "exit status: $status"
    echo "wall time: $((t1 - t0)) s"
    echo
    if [ "$status" -ne 0 ]; then echo "FAILED: $c"; fi
  done
} 2>&1 | sanitize > "$LOGS/08_python_checks.txt"
if grep -q '^FAILED: ' "$LOGS/08_python_checks.txt"; then FAILED=1; fi
echo "08_python_checks.txt         $(grep -c '^exit status: 0$' "$LOGS/08_python_checks.txt") of 6 runs with exit status 0"

# the inputs must not have changed during the run
END_DIGEST="$(inputs digest)"
echo "inputs at the end of the run: $END_DIGEST" >> "$LOGS/01_environment.txt"
if [ "$END_DIGEST" != "$DIGEST" ]; then
  echo "== an input file changed during the run =="
  FAILED=1
fi

if [ "$FAILED" -ne 0 ]; then
  echo "== some step failed =="
  exit 1
fi
echo "== all steps succeeded =="

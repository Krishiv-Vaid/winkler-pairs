"""Run the published checks and the two supplementary math checks."""
from pathlib import Path
import subprocess
import sys

base = Path(__file__).resolve().parent
paper = base / "winkler-pairs"
work = base / "archive" / "work"

def run(path, capture=False):
    print("Running", path.relative_to(base), flush=True)
    return subprocess.run([sys.executable, "-B", path.name], cwd=path.parent,
                          check=True, text=True, stdout=subprocess.PIPE if capture else None)

if __name__ == "__main__":
    if sys.version_info < (3, 10):
        raise SystemExit("Use Python 3.10 or later.")
    actual = run(paper / "winkler_proof.py", capture=True).stdout
    expected = (paper / "data" / "verification.txt").read_text(encoding="utf-8")
    if actual.splitlines() != expected.splitlines():
        raise SystemExit("Verification output differs from data/verification.txt.")
    print("Replay matches the saved transcript.", flush=True)
    run(paper / "audit.py")
    run(work / "edits" / "test.py")
    run(work / "revision" / "extra.py")
    print("All checks passed.")

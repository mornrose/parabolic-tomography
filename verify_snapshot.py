"""Run the archived finite checks without overwriting any reference output."""
import argparse
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
# Each row pairs a script and arguments with the original research record.
QUICK = [
    ("prime/coeff.py", "coeff.txt"),
    ("prime/check.py", "check.txt"),
    ("prime/three_levels.py", "three_levels.txt"),
    ("prime/retention_check.py", "retention_check.txt"),
    ("prime/onepole.py", "onepole.txt"),
    ("prime/probe.py", "quartic.txt"),
    ("entropy/connections.py", "connections.txt"),
    ("entropy/verify_shape.py", "shape_check.txt"),
    ("entropy/verify_linear.py", "linear_check.txt"),
    ("flex/verify_tuned.py", "tuned.txt"),
    ("flex/roots.py", "roots.txt"),
    ("flex/energy.py", "energy.txt"),
    ("lab/verify.py", "checks.txt"),
    ("lab/verify_sym.py", "checks_sym.txt"),
    ("lab/verify_curvature.py", "checks_curvature.txt"),
]
FULL = [
    ("prime/check.cpp 300", "exponents.txt"),
    ("entropy/degree.py 15 1000000007", "degrees15.txt"),
    ("entropy/degree.py 15 998244353", "degrees15b.txt"),
    ("flex/early.py", "early.txt"),
    ("flex/mod.py 15 53", "fp53.txt"),
    ("flex/check_extra.py", "check_extra.txt"),
    ("flex/boost.py", "boost.txt"),
]


def run(command, record):
    name, *args = command.split()
    source = ROOT / name
    with tempfile.TemporaryDirectory() as tmp:
        if source.suffix == ".cpp":
            binary = str(Path(tmp) / "exponents")
            subprocess.run(["c++", "-O3", "-std=c++17", str(source), "-o", binary], check=True)
            cmd = [binary, *args]
        else:
            cmd = [sys.executable, "-B", source.name, *args]
        result = subprocess.run(cmd, cwd=source.parent, text=True, check=True, stdout=subprocess.PIPE)
    actual = result.stdout.strip()
    expected = source.with_name(record).read_text(encoding="utf-8").strip()
    if actual == expected:
        return "matched"
    if name == "lab/verify.py":
        # The script asserts its own numerical tolerance. Last digits can vary.
        def stable_lines(data):
            return [line.split(" errors ")[0] for line in data.splitlines()]
        if stable_lines(actual) == stable_lines(expected):
            return "passed tolerance (quadrature digits differ)"
    raise ValueError("Output differs from " + str(source.with_name(record).relative_to(ROOT)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true", help="also run the large finite certificates")
    options = parser.parse_args()
    checks = QUICK + (FULL if options.full else [])
    failed = []
    for command, record in checks:
        print(command, flush=True)
        try:
            print("  " + run(command, record), flush=True)
        except (OSError, ValueError, subprocess.CalledProcessError) as exc:
            print("  FAILED", exc, flush=True)
            failed.append(command)
    print(len(checks) - len(failed), "of", len(checks), "checks passed")
    return int(bool(failed))


if __name__ == "__main__":
    sys.exit(main())

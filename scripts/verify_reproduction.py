"""Verify native Python reproduction against committed reference values."""
from __future__ import annotations
import json, math, platform, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
JOBS = [
    ("core", "reproduce.py", "results/verification.json"),
    ("orientational_partition", "supplements/rotor/reproduce_rotor.py", "supplements/rotor/results/verification.json"),
    ("quantum_rank_two", "supplements/quantum/reproduce_quantum.py", "supplements/quantum/results/verification.json"),
]

def compare(a, b, path="$"):
    if isinstance(a, bool) or isinstance(b, bool):
        if a != b: raise AssertionError(path)
        return 0.0
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        if not math.isclose(a, b, rel_tol=2e-8, abs_tol=2e-12):
            raise AssertionError(f"{path}: {a!r} != {b!r}")
        return abs(a-b)
    if isinstance(a, dict) and isinstance(b, dict) and a.keys() == b.keys():
        return max([compare(a[k], b[k], f"{path}.{k}") for k in a] or [0.0])
    if isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        return max([compare(x, y, f"{path}[{i}]") for i,(x,y) in enumerate(zip(a,b))] or [0.0])
    if a != b: raise AssertionError(f"{path}: {a!r} != {b!r}")
    return 0.0

def main():
    report = {"python":sys.version.split()[0], "platform":platform.platform(),
              "comparison":{"relative_tolerance":2e-8,"absolute_tolerance":2e-12}, "jobs":[]}
    # Save original numerical references before execution.
    references = {name: json.loads((ROOT/path).read_text(encoding="utf-8")) for name,script,path in JOBS}
    for name,script,path in JOBS:
        result = subprocess.run([sys.executable, str(ROOT/script)], cwd=ROOT, text=True,
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=True)
        print(result.stdout, end="")
        actual = json.loads((ROOT/path).read_text(encoding="utf-8"))
        max_error = compare(references[name], actual)
        report["jobs"].append({"name":name,"script":script,"passed":True,
                               "max_absolute_numeric_difference":max_error})
    report["status"] = "PASS"
    path = ROOT/"pdfs"/"python-verification.json"
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(report, indent=2)+"\n", encoding="utf-8")
    print("PASS: all three native reproduction programs and reference comparisons")

if __name__ == "__main__":
    main()

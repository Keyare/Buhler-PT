"""Verify PT3.51 core and supplementary simulations in an isolated worktree.

Committed numerical references are read-only. The report is written only to the
explicit output path. No third-party Python libraries are required.
"""
from __future__ import annotations
import argparse
import csv
import json
import math
import platform
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
JOBS = [
    ("core", "reproduce.py", "results/verification.json",
     ["results/" + f for f in ["profile_bias.csv", "profile_fields.csv",
      "orientation.csv", "charge_ratio.csv", "retention.csv"]],
     ["figures/" + f for f in ["profiles.svg", "bias.svg", "orientation.svg", "retention.svg"]]),
    ("orientational_partition", "supplements/rotor/reproduce_rotor.py",
     "supplements/rotor/results/verification.json",
     ["supplements/rotor/results/rotor_expansion.csv"], ["supplements/rotor/figures/rotor.svg"]),
    ("quantum_rank_two", "supplements/quantum/reproduce_quantum.py",
     "supplements/quantum/results/verification.json",
     ["supplements/quantum/results/spin.csv"], ["supplements/quantum/figures/spin.svg"]),
]
RTOL, ATOL = 2e-8, 2e-12

def compare(a, b, path="$"):
    if isinstance(a, bool) or isinstance(b, bool):
        if type(a) is not type(b) or a != b:
            raise AssertionError(path)
        return 0.
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        if not math.isfinite(a) or not math.isfinite(b) or not math.isclose(a,b,rel_tol=RTOL,abs_tol=ATOL):
            raise AssertionError(f"{path}: {a!r} != {b!r}")
        return abs(a-b)
    if isinstance(a, dict) and isinstance(b, dict) and a.keys() == b.keys():
        return max((compare(a[k], b[k], f"{path}.{k}") for k in a), default=0.)
    if isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        return max((compare(x,y,f"{path}[{i}]") for i,(x,y) in enumerate(zip(a,b))), default=0.)
    if type(a) is not type(b) or a != b:
        raise AssertionError(f"{path}: {a!r} != {b!r}")
    return 0.

def csv_items(path):
    with path.open(encoding="utf-8", newline="") as f:
        rows=list(csv.reader(f))
    def convert(s):
        try:
            x=float(s)
            if math.isfinite(x): return x
        except ValueError:
            pass
        return s
    return [[convert(s) for s in row] for row in rows]

def actual_json(path):
    return json.loads(path.read_text(encoding="utf-8"))

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--report", type=Path, help="Write report to this path (default: stdout only).")
    args=p.parse_args()
    report={"python":sys.version.split()[0], "platform":platform.platform(),
            "comparison":{"relative_tolerance":RTOL,"absolute_tolerance":ATOL},
            "reference_policy":"Read-only committed JSON/CSV; regeneration in isolated temporary directory; SVG structure checked.",
            "jobs":[]}
    with tempfile.TemporaryDirectory(prefix="pt351-check-") as name:
        work=Path(name)
        for _,script,_,_,_ in JOBS:
            dest=work/script
            dest.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(ROOT/script,dest)
        for name,script,path,csvs,svgs in JOBS:
            result=subprocess.run([sys.executable,str(work/script)],cwd=work,text=True,
                                  stdout=subprocess.PIPE,stderr=subprocess.STDOUT,check=True)
            print(result.stdout,end="")
            max_error=compare(actual_json(ROOT/path),actual_json(work/path),path)
            csv_error=max((compare(csv_items(ROOT/x),csv_items(work/x),x) for x in csvs),default=0.)
            for svg in svgs:
                if ET.parse(work/svg).getroot().tag!="{http://www.w3.org/2000/svg}svg":
                    raise AssertionError(svg)
            report["jobs"].append({"name":name,"script":script,"passed":True,
                 "max_absolute_numeric_difference":max_error,"max_absolute_csv_difference":csv_error,
                 "csv_files":csvs,"generated_svg_files":svgs})
    report["status"]="PASS"
    output=json.dumps(report,indent=2)+"\n"
    if args.report:
        args.report.parent.mkdir(parents=True,exist_ok=True)
        args.report.write_text(output,encoding="utf-8")
    print(output,end="")
    print("PASS: native core and two mathematical supplements; immutable JSON/CSV comparisons.")

if __name__=="__main__":
    main()

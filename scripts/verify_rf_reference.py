"""Compare generated RF references from an explicit output directory."""
import argparse
from pathlib import Path
import xml.etree.ElementTree as ET
from verify_reproduction import compare, csv_items, actual_json

ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser()
p.add_argument("generated",type=Path)
args=p.parse_args()
files=["rf-control.json","rf-joint-screen.csv","rf-sensitivity.csv","rf-retention.csv"]
for name in files:
    ref=ROOT/"results"/name
    actual=args.generated/"results"/name
    load=actual_json if name.endswith(".json") else csv_items
    reference, generated=load(ref),load(actual)
    if name.endswith(".json"):
        # Relative refinement errors at numerical nulls divide round-off-sized
        # differences by a floor of 1e-12. Their raw force values, not the
        # ill-conditioned relative diagnostic, are the reference quantities.
        for a,b in zip(reference["convergence"],generated["convergence"]):
            if abs(a["fine"]) < 1e-10 and abs(b["fine"]) < 1e-10:
                for k in ("coarse","refined","fine"):
                    assert abs(a[k])<1e-10 and abs(b[k])<1e-10
                a.pop("relativeFineDelta")
                b.pop("relativeFineDelta")
                print("Numerical null: raw convergence values compared; relative diagnostic omitted.")
    difference=compare(reference,generated,name)
    print(f"{name}: maximum absolute numerical difference {difference:.3g}")
for name in ["rf-phase-control.svg","rf-phase-frequency.svg","rf-charge-modulation.svg","rf-retention-control.svg"]:
    f=args.generated/"figures"/name
    assert ET.parse(f).getroot().tag=="{http://www.w3.org/2000/svg}svg"
print("PASS: RF reference regeneration and SVG structure.")

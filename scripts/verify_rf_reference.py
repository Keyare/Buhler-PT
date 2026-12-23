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
    difference=compare(load(ref),load(actual),name)
    print(f"{name}: maximum absolute numerical difference {difference:.3g}")
for name in ["rf-phase-control.svg","rf-phase-frequency.svg","rf-charge-modulation.svg","rf-retention-control.svg"]:
    f=args.generated/"figures"/name
    assert ET.parse(f).getroot().tag=="{http://www.w3.org/2000/svg}svg"
print("PASS: RF reference regeneration and SVG structure.")

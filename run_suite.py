
import argparse,json
from pathlib import Path
from taxsuite.runner import run_campaign

ap=argparse.ArgumentParser()
ap.add_argument("--scenarios",type=int,default=4000)
ap.add_argument("--out",type=Path,default=Path("diagnostic_output"))
a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True)

report=run_campaign(a.scenarios)
report["evidence_mode"]="controlled_multi_jurisdiction_tax_fixture"
report["interpretation"]="Controlled rule universe with planted engine defects. Flags validate the suite; they are not findings about real US tax jurisdictions."
(a.out/"tax_test_report.json").write_text(json.dumps(report,indent=2))
print(json.dumps({k:v for k,v in report.items() if k not in ("top_manual_verification_queue","hard_examples","metamorphic_examples")},indent=2))
print("TOP_QUEUE",json.dumps(report["top_manual_verification_queue"][:5],indent=2))

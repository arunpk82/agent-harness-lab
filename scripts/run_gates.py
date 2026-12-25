from __future__ import annotations
import json, subprocess, sys, tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
# Executed evidence: tests are the milestone gate proof for deterministic capabilities.
p=subprocess.run([sys.executable,"-m","pytest","-q",str(ROOT/"tests")],cwd=ROOT,text=True,capture_output=True)
passed=p.returncode==0
milestones={
 "M1":{"status":"PASS_LOCAL" if passed else "FAIL","evidence":"pytest + 30x2 mock baseline matrix; live-provider repeated-run evidence still UNVERIFIED"},
 "M2":{"status":"PASS" if passed else "FAIL","evidence":"pytest: recovery, idempotency, interrupt/resume"},
 "M3":{"status":"PASS" if passed else "FAIL","evidence":"pytest: plan_execute + router"},
 "M4":{"status":"PASS" if passed else "FAIL","evidence":"pytest: multi-agent handoff"},
 "M5":{"status":"PASS" if passed else "FAIL","evidence":"pytest: approval + adversarial tool result"},
 "M6":{"status":"PASS_LOCAL" if passed else "FAIL","evidence":"pytest: local MemoryAdapter boundary + reset; existing Memory Lab integration UNVERIFIED"},
 "M7":{"status":"PASS" if passed else "FAIL","evidence":"pytest: enforced budget stop"},
 "M8":{"status":"PARTIAL","evidence":"common orchestration contract present; external framework comparison intentionally not claimed without installing/running selected framework"}
}
report={"overall":"PASS_WITH_EXTERNAL_GAPS" if passed else "FAIL","pytest_returncode":p.returncode,"pytest_stdout":p.stdout,"pytest_stderr":p.stderr,"milestones":milestones,"unverified":["live model provider execution","existing Memory Lab API integration","existing Metric Eval Lab API integration","external framework comparison"]}
(ROOT/"evidence").mkdir(exist_ok=True); (ROOT/"evidence/gate_report.json").write_text(json.dumps(report,indent=2)); print(json.dumps(report,indent=2)); sys.exit(0 if passed else 1)

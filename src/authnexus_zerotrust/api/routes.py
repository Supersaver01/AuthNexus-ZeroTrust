from authnexus_zerotrust.engine.orchestrator import Scanner
from authnexus_zerotrust.reports.json_report import render_json

def health(): return {"status": "ok"}
def scan(payload): return render_json(Scanner().scan(payload))

from authnexus_zerotrust.models.asset import Asset
from authnexus_zerotrust.models.scan import ScanResult
from authnexus_zerotrust.engine.evaluator import Evaluator
from authnexus_zerotrust.engine.normalizer import normalize_inventory
from authnexus_zerotrust.engine.dedupe import deduplicate

class Scanner:
    def __init__(self, evaluator=None): self.evaluator = evaluator or Evaluator()
    def scan(self, raw_assets):
        normalized = normalize_inventory(raw_assets)
        assets = [Asset.from_dict(item) for item in normalized]
        findings = []
        for asset in assets: findings.extend(self.evaluator.evaluate(asset))
        return ScanResult(scanned_assets=len(assets), findings=deduplicate(findings))

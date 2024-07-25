import unittest
from authnexus_zerotrust.models.asset import Asset
from authnexus_zerotrust.rules.rule_03 import Rule03
class TestRule03(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'session_ttl_minutes': 61}); self.assertIsNotNone(Rule03().evaluate(asset))

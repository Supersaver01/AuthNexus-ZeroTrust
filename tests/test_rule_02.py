import unittest
from authnexus_zerotrust.models.asset import Asset
from authnexus_zerotrust.rules.rule_02 import Rule02
class TestRule02(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'password_min_length': 11}); self.assertIsNotNone(Rule02().evaluate(asset))

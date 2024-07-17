import unittest
from authnexus_zerotrust.models.asset import Asset
from authnexus_zerotrust.rules.rule_08 import Rule08
class TestRule08(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'brute_force_protection': False}); self.assertIsNotNone(Rule08().evaluate(asset))

import unittest
from authnexus_zerotrust.models.asset import Asset
from authnexus_zerotrust.rules.rule_05 import Rule05
class TestRule05(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'csrf_protection': False}); self.assertIsNotNone(Rule05().evaluate(asset))

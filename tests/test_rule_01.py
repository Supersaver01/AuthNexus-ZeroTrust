import unittest
from authnexus_zerotrust.models.asset import Asset
from authnexus_zerotrust.rules.rule_01 import Rule01
class TestRule01(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'mfa_required': False}); self.assertIsNotNone(Rule01().evaluate(asset))

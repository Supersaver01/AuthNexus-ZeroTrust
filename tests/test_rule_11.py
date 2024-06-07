import unittest
from authnexus_zerotrust.models.asset import Asset
from authnexus_zerotrust.rules.rule_11 import Rule11
class TestRule11(unittest.TestCase):
    def test_match(self):
        asset=Asset("a","demo","asset",{'cookie_httponly': False}); self.assertIsNotNone(Rule11().evaluate(asset))

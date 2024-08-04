import unittest
from authnexus_zerotrust.engine.orchestrator import Scanner
class TestEndToEnd(unittest.TestCase):
    def test_sample_rule_detects(self):
        data=[{"id":"x","type":"demo","name":"demo","attributes":{'mfa_required': False}}]
        self.assertGreaterEqual(len(Scanner().scan(data).findings),1)

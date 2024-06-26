import unittest
from authnexus_zerotrust.engine.orchestrator import Scanner
from authnexus_zerotrust.reports.html_report import render_html
class TestReports(unittest.TestCase):
    def test_html_output(self): self.assertIn("Security Assessment", render_html(Scanner().scan([])))

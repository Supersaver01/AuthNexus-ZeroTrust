from authnexus_zerotrust.rules.base import BaseRule


class Rule07(BaseRule):
    rule_id = "AUTHNEXUS_ZEROTRUST-007"
    title = 'Review Redirect uri wildcard control'
    severity = 'critical'
    field = 'redirect_uri_wildcard'
    operator = 'truthy'
    expected = 'OAuth redirect URI uses a wildcard'
    description = 'Detects risky value for redirect_uri_wildcard'
    remediation = 'Use exact pre-registered redirect URI matching.'

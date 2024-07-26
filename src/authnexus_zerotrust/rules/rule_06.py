from authnexus_zerotrust.rules.base import BaseRule


class Rule06(BaseRule):
    rule_id = "AUTHNEXUS_ZEROTRUST-006"
    title = 'Review Pkce required control'
    severity = 'high'
    field = 'pkce_required'
    operator = 'falsey'
    expected = 'OAuth authorization code flow does not require PKCE'
    description = 'Detects risky value for pkce_required'
    remediation = 'Require PKCE with S256 for public clients.'

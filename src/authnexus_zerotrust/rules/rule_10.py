from authnexus_zerotrust.rules.base import BaseRule


class Rule10(BaseRule):
    rule_id = "AUTHNEXUS_ZEROTRUST-010"
    title = 'Review Cookie secure control'
    severity = 'high'
    field = 'cookie_secure'
    operator = 'falsey'
    expected = 'Authentication cookie lacks Secure flag'
    description = 'Detects risky value for cookie_secure'
    remediation = 'Set Secure on all authentication cookies.'

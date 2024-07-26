from authnexus_zerotrust.rules.base import BaseRule


class Rule11(BaseRule):
    rule_id = "AUTHNEXUS_ZEROTRUST-011"
    title = 'Review Cookie httponly control'
    severity = 'high'
    field = 'cookie_httponly'
    operator = 'falsey'
    expected = 'Authentication cookie lacks HttpOnly flag'
    description = 'Detects risky value for cookie_httponly'
    remediation = 'Set HttpOnly to reduce script access to session cookies.'

from authnexus_zerotrust.rules.base import BaseRule


class Rule02(BaseRule):
    rule_id = "AUTHNEXUS_ZEROTRUST-002"
    title = 'Review Password min length control'
    severity = 'medium'
    field = 'password_min_length'
    operator = 'lt'
    expected = 12
    description = 'Detects risky value for password_min_length'
    remediation = 'Set a risk-based minimum password length and support breached-password checks.'

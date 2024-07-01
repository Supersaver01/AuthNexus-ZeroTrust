from authnexus_zerotrust.rules.base import BaseRule


class Rule08(BaseRule):
    rule_id = "AUTHNEXUS_ZEROTRUST-008"
    title = 'Review Brute force protection control'
    severity = 'high'
    field = 'brute_force_protection'
    operator = 'falsey'
    expected = 'Login abuse protection is missing'
    description = 'Detects risky value for brute_force_protection'
    remediation = 'Apply throttling, progressive challenges and anomaly monitoring.'

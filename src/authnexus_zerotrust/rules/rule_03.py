from authnexus_zerotrust.rules.base import BaseRule


class Rule03(BaseRule):
    rule_id = "AUTHNEXUS_ZEROTRUST-003"
    title = 'Review Session ttl minutes control'
    severity = 'medium'
    field = 'session_ttl_minutes'
    operator = 'gt'
    expected = 60
    description = 'Detects risky value for session_ttl_minutes'
    remediation = 'Reduce session lifetime based on application risk and re-authenticate sensitive actions.'

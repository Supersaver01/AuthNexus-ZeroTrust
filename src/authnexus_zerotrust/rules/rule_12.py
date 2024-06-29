from authnexus_zerotrust.rules.base import BaseRule


class Rule12(BaseRule):
    rule_id = "AUTHNEXUS_ZEROTRUST-012"
    title = 'Review Audit events control'
    severity = 'medium'
    field = 'audit_events'
    operator = 'falsey'
    expected = 'Identity security events are not audited'
    description = 'Detects risky value for audit_events'
    remediation = 'Record login, logout, recovery, MFA and privilege-change events.'

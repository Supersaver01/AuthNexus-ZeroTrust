from authnexus_zerotrust.rules.base import BaseRule


class Rule01(BaseRule):
    rule_id = "AUTHNEXUS_ZEROTRUST-001"
    title = 'Review Mfa required control'
    severity = 'critical'
    field = 'mfa_required'
    operator = 'falsey'
    expected = 'MFA is not required for protected accounts'
    description = 'Detects risky value for mfa_required'
    remediation = 'Require MFA for privileged and sensitive account access.'

from authnexus_zerotrust.rules.base import BaseRule


class Rule05(BaseRule):
    rule_id = "AUTHNEXUS_ZEROTRUST-005"
    title = 'Review Csrf protection control'
    severity = 'high'
    field = 'csrf_protection'
    operator = 'falsey'
    expected = 'CSRF protection is disabled for cookie-authenticated flows'
    description = 'Detects risky value for csrf_protection'
    remediation = 'Use CSRF tokens and appropriate SameSite cookie settings.'

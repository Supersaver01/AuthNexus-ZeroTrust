from authnexus_zerotrust.rules.base import BaseRule


class Rule04(BaseRule):
    rule_id = "AUTHNEXUS_ZEROTRUST-004"
    title = 'Review Refresh token rotation control'
    severity = 'high'
    field = 'refresh_token_rotation'
    operator = 'falsey'
    expected = 'Refresh token rotation is disabled'
    description = 'Detects risky value for refresh_token_rotation'
    remediation = 'Rotate refresh tokens and detect token reuse.'

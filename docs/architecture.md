# Architecture

A security control auditor and reference policy service for authentication flows. It evaluates MFA, session management, OAuth/OIDC redirect handling, cookie flags, CSRF and abuse protections.

The runtime follows a small pipeline: input adapter -> normalized asset model -> rule registry -> evaluator -> risk scoring -> deduplication -> report writer. Each stage is deterministic and independently testable.

## Trust boundaries

Input inventories are untrusted. Parsing validates types and limits payload sizes. Rule implementations are pure functions over normalized data. Report writers escape HTML and avoid embedding credentials. External integrations are intentionally represented by mock connectors.

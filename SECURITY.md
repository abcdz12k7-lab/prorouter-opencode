# Security Policy

## Reporting a vulnerability

Please do **not** open a public issue for security problems.

- Preferred: use GitHub private vulnerability reporting on this repository
  (**Security** tab -> **Report a vulnerability**).
- Alternative: contact the maintainers via https://www.prorouter.in/contact.

Please include the affected version or commit, reproduction steps, and the
impact you believe the issue has. We aim to acknowledge reports within a few
business days.

## Secrets

Never commit API keys, tokens, or other credentials. All examples in this
repository read credentials from environment variables such as
`PROROUTER_API_KEY`. If you believe a credential was exposed, revoke or rotate
it in the ProRouter dashboard immediately.

## Scope

This policy covers the source code and documentation in this repository. It
does not cover the ProRouter hosted service itself; service vulnerabilities
should be reported privately through the same contact channels.

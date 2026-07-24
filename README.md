# Password Health

`password-health` is a local-only password-strength checker built for security-awareness demonstrations. It reports length, character diversity, common-pattern warnings, and a simple estimated search-space score.

## Use

```bash
python password_health.py
python -m unittest discover -s tests -v
```

The password is requested through a hidden terminal prompt and is never written to disk or sent over the network.

## Important limitation

This is an educational heuristic, not a replacement for a breach-password service, a password manager, MFA, or an organization-wide password policy. Do not use it to validate production passwords in shared environments.

## License

MIT

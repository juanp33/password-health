# Password Health

`password-health` checks a password using length, character types, common patterns, and a simple estimated search-space score.

## Use

```bash
python password_health.py
python -m unittest discover -s tests -v
```

The password is requested through a hidden terminal prompt and is never written to disk or sent over the network.

## Notes

The result is only a quick estimate. It does not replace a password manager, MFA, a breach-password check, or an organization's password policy. Avoid entering real passwords on shared computers.

## License

MIT

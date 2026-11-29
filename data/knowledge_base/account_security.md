# Account Security Policy

**Last updated:** 2026-03-05

1. Passwords are stored only as salted hashes and are never logged or returned by the API.
2. Two-factor authentication is available for all accounts and is strongly recommended for admin roles.
3. Session tokens expire after 30 minutes of inactivity.
4. Users may request a password reset from the account settings page; resets expire after 60 minutes.
5. Suspicious sign-in attempts trigger a temporary hold on the account and an email alert to the owner.
6. Support agents must never ask for a full password or one-time code; account recovery is handled through verified email channels.

*Internal note for support agents: password resets must be completed by the account owner through the official flow; support cannot reset passwords directly.*

# IdentityFlow

A local model of joiner, mover and leaver workflows. The role defines baseline grants; exceptional access requires a separate reviewer. Transfers reset old grants and offboarding clears permissions and outstanding requests.

```sh
python identity.py
python -m unittest -v
```

The demo prints the audit trail for a fictional employee. Tests cover baseline access, self-approval rejection, approved requests, transfers and offboarding.

This version is deliberately in memory. The reviewer is a simulated identity, not a real authenticated user. It does not connect to Active Directory, SailPoint or Entra ID. A persistent database and authenticated review interface are the next steps.

Development note: AI-assisted implementation; reproducible examples and tests are included.

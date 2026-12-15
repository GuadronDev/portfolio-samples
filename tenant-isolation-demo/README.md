# Multi-tenant access control demo

An independent JavaScript example of tenant-scoped operations and role-based access control, using fictional records and identities.

## Run

Requires Node.js 22. No third-party dependencies.

```sh
node --test access.test.mjs
```

## Design

- Every list or create operation checks membership and role for the requested tenant.
- Owners can read and create; viewers can only read.
- Records are scoped to the authorized tenant; a tenant identifier in the input body cannot override that scope.
- Nine automated tests cover isolation, authorization, input validation, duplicate IDs and returned-record mutation.

## Scope and limitations

This is an illustrative in-memory service, not a deployable SaaS starter or a production security boundary. The actor identifier and requested tenant must be supplied by trusted application code after authentication. A production implementation also requires database-level isolation, authentication, schema validation, transaction handling, audit trails and security testing. No client data, proprietary code, infrastructure identifiers or external services are used.

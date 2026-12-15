# Agent capability routing & approval demo

A standalone Python example of deterministic orchestration for fictional agent workflows. It uses injected mock handlers, not an AI model or an MCP server.

## Run

Python 3.10+; no external dependencies.

```sh
python router.py
python -m unittest -v
```

## Workflow

1. Define a plan with unique step IDs and named capabilities.
2. Preflight the entire plan against a capability registry and a fixed step budget.
3. Require an exact step approval for every simulated write.
4. Execute in order, record outcomes, and stop on handler failure.

Eleven unit tests cover routing, approval scope, budget, validation, and failure handling.

## Boundaries

This is an educational control-flow example, not a secure agent runtime. It assumes trusted typed inputs and a trusted capability registry. It does not implement authentication, durable approval records, time or token budgets, rollback, sandboxing, LLM integration, or an MCP transport. Prior successful steps are not rolled back on failure. All handlers and example data are fictional; no external services or production code are used.

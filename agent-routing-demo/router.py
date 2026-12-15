"""Illustrative, deterministic agent capability router. No external calls."""
from dataclasses import dataclass
from typing import Callable


@dataclass(frozen=True)
class Step:
    id: str
    capability: str
    payload: str


@dataclass(frozen=True)
class Tool:
    capability: str
    writes: bool
    run: Callable[[str], str]


def execute(plan, tools, approvals=(), max_steps=5):
    """Preflight the entire plan; then execute only injected local handlers.

    An approval is an exact Step value, not a blanket capability grant.
    """
    plan, tools, approvals = tuple(plan), tuple(tools), tuple(approvals)
    if type(max_steps) is not int or not 1 <= max_steps <= 20:
        return {'status': 'blocked', 'reason': 'invalid budget', 'events': []}
    if not plan or len(plan) > max_steps:
        return {'status': 'blocked', 'reason': 'step budget', 'events': []}
    if any(not isinstance(s, Step) or not all(isinstance(v, str) and v.strip() for v in (s.id, s.capability, s.payload)) for s in plan):
        return {'status': 'blocked', 'reason': 'invalid step', 'events': []}
    if len({s.id for s in plan}) != len(plan):
        return {'status': 'blocked', 'reason': 'duplicate step', 'events': []}
    routes = {}
    for tool in tools:
        if tool.capability in routes:
            return {'status': 'blocked', 'reason': 'ambiguous capability', 'events': []}
        routes[tool.capability] = tool
    for step in plan:
        tool = routes.get(step.capability)
        if tool is None:
            return {'status': 'blocked', 'reason': 'missing capability', 'events': []}
        if tool.writes and step not in approvals:
            return {'status': 'blocked', 'reason': 'approval required', 'events': []}
    events = []
    for step in plan:
        try:
            result = routes[step.capability].run(step.payload)
            events.append({'step': step.id, 'status': 'ok', 'result': result})
        except Exception:
            events.append({'step': step.id, 'status': 'failed'})
            return {'status': 'failed', 'reason': 'handler failed', 'events': events}
    return {'status': 'completed', 'events': events}


if __name__ == '__main__':
    plan = [Step('1', 'summarize', 'fictional brief'), Step('2', 'save', 'fictional report')]
    tools = [Tool('summarize', False, lambda x: 'Summary: ' + x),
             Tool('save', True, lambda x: 'Simulated save: ' + x)]
    print(execute(plan, tools))
    print(execute(plan, tools, approvals=[plan[1]]))

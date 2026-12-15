# Engineering portfolio samples

Independent, runnable examples of business workflows and software quality checks. All examples use fictional data and intentionally exclude production code, client information and credentials.

| Sample | Skills demonstrated |
| --- | --- |
| [Real estate lead matching and review](#real-estate-lead-matching-and-review) | Python, deterministic matching, human review, automated tests |
| [Editorial delivery quality gate](editorial-quality-gate/) | Python, manifest validation, duplicate detection, review controls, automated tests |
| [Multi-tenant access control demo](tenant-isolation-demo/) | JavaScript, Node.js, tenant isolation, role-based authorization, automated tests |
| [Agent capability routing & approval demo](agent-routing-demo/) | Python, deterministic orchestration, exact-step approvals, capability routing, automated tests |
| [Intelligent CRM Dashboard](crm-dashboard-demo/) | Responsive HTML/CSS/JavaScript, lead filtering, stage management, live KPI updates |
| [Programmatic Video Engine](programmatic-video-demo/) | Python, Pillow, FFmpeg, HyperFrames, GSAP, motion graphics |
| [Premium Design System](premium-design-system/) | Semantic CSS tokens, light/dark themes, responsive UI, interactive accessible controls |

---

## Real estate lead matching and review

A standalone, illustrative engineering sample for a real estate workflow: take a buyer brief, filter the current inventory, and return a shortlist for a human to review. It uses fictional data, no models, no accounts, no network and no production code. It does not send messages, confirm availability or run a CRM.

## Run
```sh
python matching.py
python -m unittest -v
```

## Decision rules

1. Scope inventory to the requested region.
2. Exclude unavailable listings and listings outside budget or below the bedroom requirement.
3. Prefer own inventory, then lower asking price; use the listing ID for consistent ordering.
4. Return a review decision, not a booking or an outbound message.

A production implementation would obtain authorized records from the CRM and a separate inventory source. That integration, AI-assisted interpretation, and access rules are out of scope for this intentionally small sample.

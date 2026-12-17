# Engineering portfolio samples

Independent, runnable examples of the kind of systems I build as an AI Solutions Architect and web app developer: CRM workflows, multi-tenant SaaS and automation. All examples use fictional data and intentionally exclude production code, client information and credentials.

## Case studies on Upwork

My Upwork portfolio has three case studies of real products I designed and built. Their source code is private and is not in this repository; the screens in those case studies use fictitious demo data or a local test environment. The samples below are small, independent illustrations of some of the same ideas, written from scratch for this repository.

| Case study | What it shows | Related samples here |
| --- | --- | --- |
| **Real-Estate CRM: From Listing to Closing** | A public website plus a private panel for one real-estate firm. Listings are checked before they go live, every lead gets a status and a next action, quotes are drafted from the listing's own data, and missing information blocks the next step. Next.js, TypeScript, Supabase. | [Intelligent CRM Dashboard](crm-dashboard-demo/) (lead stages and live indicators), [Real estate lead matching and review](#real-estate-lead-matching-and-review) (shortlist for human review) |
| **Multi-tenant SaaS: Verified Payments, Controlled Access** | Each business gets its own workspace and client portal, with per-workspace roles and an audit log. Returning from checkout never activates an account: access opens only after the billing provider's signed webhook is verified. FastAPI, PostgreSQL, Next.js. | [Multi-tenant access control demo](tenant-isolation-demo/) (tenant scoping and roles). Webhook verification and billing are not covered by any sample here. |
| **Real Estate Platform: Reviewed Listings, Prioritized Leads** | A bilingual real-estate site with an internal workspace. Agents draft listings against a checklist, only an admin can approve and publish, and buyer requests arrive as scored leads with a first-contact alert. Next.js, FastAPI, PostgreSQL. | [Real estate lead matching and review](#real-estate-lead-matching-and-review), [Agent capability routing & approval demo](agent-routing-demo/) (explicit approval before any write) |

The samples are deliberately much smaller than those products. They show the control flow and the tests, not the full systems.

## Samples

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

# AI Commons Architecture

**Open, community-governed AI infrastructure for public institutions**

This document describes the intended architecture of AI Commons. The system is designed so that schools, libraries, nonprofits, and local governments can evaluate, operate, govern, and switch between AI models without permanently renting their intelligence from a single vendor.

---

## Design principles

1. **Agency** — Institutions and communities retain meaningful control over models, data, and decisions.
2. **Commons** — Core components are open source and reusable by other organizations.
3. **Portability** — Switching models or providers should not require rebuilding the entire application.
4. **Auditability** — Evaluation results, model changes, and governance decisions are visible and reviewable.
5. **Practicality** — The system must be usable by organizations that do not have large technology teams.

---

## High-level components

### 1. Community Governance Layer
The human decision-making layer that sits above the technical system.

- Acceptable-use rules co-created with educators, librarians, nonprofit staff, and community members
- Evaluation criteria that institutions can adapt (educational usefulness, accessibility, privacy, cost, bias, drift)
- Mechanisms for challenging or reviewing AI-supported decisions
- Procurement and model-adoption templates aligned with public-sector accountability requirements

### 2. Open AI Gateway
A vendor-neutral routing and control layer.

- Model selection and switching (local models, on-premises models, or cloud models with explicit data controls)
- Policy enforcement (data retention limits, logging rules, allowed use cases)
- Cost and usage tracking
- Fallback and failover between models

### 3. Public-Interest Evaluation Toolkit
Reproducible tests that institutions can run themselves.

- Accuracy and educational usefulness checks
- Accessibility and language coverage tests
- Privacy and data-handling verification
- Cost comparison across models
- Drift and change detection when a model is updated

### 4. Open-Source Implementation
Public code, documentation, deployment guides, and maintenance processes so other organizations can run, adapt, and improve the system.

---

## Data and control flow

```
Community / Institution
        │
        ▼
Governance Layer
 (rules, evaluation criteria,
  challenge mechanisms)
        │
        ▼
Open AI Gateway
 (routing, policy enforcement,
  model switching, logging)
        │
   ┌────┴────┐
   ▼         ▼
Local      Cloud models
models     (with data controls)
```

Key control points:
- No model receives data unless the institution’s policy allows it.
- Evaluation results are stored locally or under institutional control.
- Model changes are detectable and can trigger re-evaluation.

---

## Current implementation status

| Component              | Status                          |
|------------------------|---------------------------------|
| Governance Layer       | Design + templates              |
| Open AI Gateway        | Early scaffolding               |
| Evaluation Toolkit     | Design                          |
| Documentation & Repo   | In progress                     |

This architecture is intentionally modular. Institutions can adopt individual components (for example, the evaluation toolkit or procurement templates) even before the full gateway is deployed.

---

## Next steps

- Implement minimal gateway routing between at least two models
- Release first version of evaluation protocol and sample tests
- Document deployment options suitable for libraries and community colleges
- Pilot with willing public or nonprofit institutions

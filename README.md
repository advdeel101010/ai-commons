# AI Commons: Intelligence Without Landlords

**Open, community-governed AI infrastructure for public institutions.**

Public schools, libraries, nonprofits, and local governments should not have to permanently rent their intelligence from a handful of private companies. AI Commons is an open-source effort to let institutions evaluate, operate, govern, and switch between AI models without surrendering control of their data or becoming locked into one vendor.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Early%20Prototype-orange)]()

---

## Why this exists

Public institutions are rapidly adopting AI, yet most lack the contractual rights, audit capacity, or technical alternatives needed to retain meaningful control. Vendor terms often prioritize scale and data extraction over public purpose. Empirical research shows that average educational effects of AI tools are small and highly context-dependent; institutional readiness and human oversight determine whether benefits materialize.

AI Commons aims to provide practical, open infrastructure that public institutions can own and adapt.

---

## What is in this repository

| Path | Description | Status |
|------|-------------|--------|
| `gateway/gateway_skeleton.py` | Minimal Open AI Gateway with policy checks and model routing | Early scaffolding |
| `examples/demo_gateway.ipynb` | Short demonstration notebook | Working demo |
| `docs/architecture.md` | Architecture overview | Design |
| `docs/architecture-diagram-description.md` | Description for creating a visual diagram | Ready |
| `CONTRIBUTING.md` | Contribution guidelines | Ready |

---

## Quick start

```bash
git clone https://github.com/advdeel101010/ai-commons.git
cd ai-commons
python gateway/gateway_skeleton.py

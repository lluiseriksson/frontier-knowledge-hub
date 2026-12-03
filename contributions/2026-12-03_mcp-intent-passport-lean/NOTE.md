# Intent-Bound Authorization for MCP Tool Calls: Constructive Lean 4 ALL 3/3 ZERO-AXIOM [] Universal Per-Task Passport Confinement, Tightening Monotonicity & Out-of-Passport Rejection

- **Original Paper:** Ridwan Amure, Precious Sanni, [arXiv:2612.03586](https://arxiv.org/abs/2612.03586)
- **Date (UTC):** 2026-12-03T15:43:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f6dda6e6116b49a9`), Lean 4.36.0 `3/3` (**ALL `3/3` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_mcp_intent_passport.py`](src/verify_mcp_intent_passport.py), [`lean/McpIntentPassport.lean`](lean/McpIntentPassport.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ridwan Amure and Precious Sanni ([arXiv:2612.03586](https://arxiv.org/abs/2612.03586), *Right Intent, Malicious Action: Intent-Bound Authorization for Model Context Protocol Tool Calls*) introduce SemFW, an MCP proxy enforcing signed per-task passports that stop all out-of-scope tool and resource escalations.

## Our Verified Contribution

1. **ALL `3/3` Zero-Axiom `[]` Universal MCP Passport Confinement, Tightening Monotonicity (`P2 ⊆ P1`) & Out-of-Passport Rejection (`¬ Pass c -> ¬ semFwAllow c`) (Lean 4 `3/3`, ALL `3/3` axiom-free `[]`, `0 Classical.choice`):** proves protocol-boundary confinement with zero axioms.
2. **Exact-Q Set-Intersection Passport Confinement Audit (Python `0/0/0`):** certifies `6/6` out-of-passport calls rejected.

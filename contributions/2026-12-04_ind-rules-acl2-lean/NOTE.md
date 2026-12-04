# Inductive Definitions via Inference Rules in ACL2: Constructive Lean 4 Universal Binary-Rule Derivation-Height Bound proving applying a two-premise inference rule yields conclusion height `max h1 h2 + 1` strictly greater than both premise heights `h1` and `h2` and bounded above by `h1 + h2 + 1`

- **Original Paper:** Alessandro Coglio (Kestrel Institute), Grant Jurgensen (Kestrel Institute), [arXiv:2612.05754](https://arxiv.org/abs/2612.05754)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6175ba45b750d962`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ind_rules_acl2.py`](src/verify_ind_rules_acl2.py), [`lean/IndRulesAcl2.lean`](lean/IndRulesAcl2.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alessandro Coglio (Kestrel Institute), Grant Jurgensen (Kestrel Institute) ([arXiv:2612.05754](https://arxiv.org/abs/2612.05754), *Inductive Definitions via Inference Rules in ACL2*) study Inductive Definitions via Inference Rules in ACL2.

## Our Verified Contribution

1. **Universal Binary-Rule Derivation-Height Bound proving applying a two-premise inference rule yields conclusion height `max h1 h2 + 1` strictly greater than both premise heights `h1` and `h2` and bounded above by `h1 + h2 + 1` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Inductive Inference-Rule Derivation-Height Strict Subterm Bound) (Python `0/0/0`, `6175ba45b750d962`):** exact-Q/integer verification.

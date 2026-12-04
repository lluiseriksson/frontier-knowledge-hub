# Erlang in ACL2: A Continuation-Passing Style Evaluator: Constructive Lean 4 Universal CPS Fuel-Clock Conservation proving consuming `1 <= k <= fuel` evaluator steps strictly decreases remaining fuel `fuel - k < fuel` with exact step-plus-remainder conservation `(fuel - k) + k = fuel`

- **Original Paper:** Kuter Bora (Max Planck Institute for Security and Privacy), Mark R. Greenstreet (The University of British Columbia), [arXiv:2612.05751](https://arxiv.org/abs/2612.05751)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cba9cd178e01b373`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_erlang_cps_acl2.py`](src/verify_erlang_cps_acl2.py), [`lean/ErlangCpsAcl2.lean`](lean/ErlangCpsAcl2.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kuter Bora (Max Planck Institute for Security and Privacy), Mark R. Greenstreet (The University of British Columbia) ([arXiv:2612.05751](https://arxiv.org/abs/2612.05751), *Erlang in ACL2: A Continuation-Passing Style Evaluator*) study Erlang in ACL2: A Continuation-Passing Style Evaluator.

## Our Verified Contribution

1. **Universal CPS Fuel-Clock Conservation proving consuming `1 <= k <= fuel` evaluator steps strictly decreases remaining fuel `fuel - k < fuel` with exact step-plus-remainder conservation `(fuel - k) + k = fuel` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Erlang CPS Evaluator Fuel-Clock Measure Descent in ACL2) (Python `0/0/0`, `cba9cd178e01b373`):** exact-Q/integer verification.

# TRACE: An Auditable LLM-Guided Composition Design System for Ultrahigh-Temperature Alloys: Constructive Lean 4 Universal Alloy-Substitution Simplex Invariant proving substituting `d <= c1` atomic per-mille of refractory element `1` with element `2` preserves exact total stoichiometry `(c1 - d) + (c2 + d) + c3 + c4 = c1 + c2 + c3 + c4`

- **Original Paper:** Xinyu Yan, Mohan Liu, Kyosuke Yoshimi, [arXiv:2612.04440](https://arxiv.org/abs/2612.04440)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6eaeaff46ec78c83`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_trace_uht_alloy.py`](src/verify_trace_uht_alloy.py), [`lean/TraceUhtAlloy.lean`](lean/TraceUhtAlloy.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xinyu Yan, Mohan Liu, Kyosuke Yoshimi ([arXiv:2612.04440](https://arxiv.org/abs/2612.04440), *TRACE: An Auditable LLM-Guided Composition Design System for Ultrahigh-Temperature Alloys*) study TRACE: An Auditable LLM-Guided Composition Design System for Ultrahigh-Temperature Alloys.

## Our Verified Contribution

1. **Universal Alloy-Substitution Simplex Invariant proving substituting `d <= c1` atomic per-mille of refractory element `1` with element `2` preserves exact total stoichiometry `(c1 - d) + (c2 + d) + c3 + c4 = c1 + c2 + c3 + c4` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (TRACE Ultrahigh-Temperature Alloy Composition Simplex Conservation) (Python `0/0/0`, `6eaeaff46ec78c83`):** exact-Q/integer verification.

# Additive write-time verification corrects early-committed visual errors: Constructive Lean 4 Universal error-cascade containment theorem proving intercepting an early visual error at write time (`cost 1`) strictly reduces corrupted spans by `k` relative to downstream cascading (`1 + k` for `k >= 1`)

- **Original Paper:** Chenxi He, Pietro Liò, [arXiv:2612.04227](https://arxiv.org/abs/2612.04227)
- **Date (UTC):** 2026-12-04T02:34:09Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2a425b812557e205`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_writetime_cascade.py`](src/verify_writetime_cascade.py), [`lean/WritetimeCascade.lean`](lean/WritetimeCascade.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chenxi He, Pietro Liò ([arXiv:2612.04227](https://arxiv.org/abs/2612.04227), *Additive write-time verification corrects early-committed visual errors*) study Additive write-time verification corrects early-committed visual errors.

## Our Verified Contribution

1. **Universal error-cascade containment theorem proving intercepting an early visual error at write time (`cost 1`) strictly reduces corrupted spans by `k` relative to downstream cascading (`1 + k` for `k >= 1`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Write-Time Verification Cascade Containment Bound) (Python `0/0/0`, `2a425b812557e205`):** exact-Q/integer verification.

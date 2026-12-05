# Relativistic aberration by two-focus projection on a stationary spheroidal screen: Constructive Lean 4 Universal Spheroidal Two-Focus Sum proving for semi-major axis `a` and focal offset `c < a`, periapsis/apoapsis ray distances `(a - c)` and `(a + c)` sum exactly to major-axis diameter `(a - c) + (a + c) = 2 * a` with positive periapsis `1 <= a - c`.

- **Original Paper:** Toshiyuki Shimono, [arXiv:2612.04406](https://arxiv.org/abs/2612.04406)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f52ad51dfd548231`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rel_aberr_spher.py`](src/verify_rel_aberr_spher.py), [`lean/RelAberrSpher.lean`](lean/RelAberrSpher.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Toshiyuki Shimono ([arXiv:2612.04406](https://arxiv.org/abs/2612.04406), *Relativistic aberration by two-focus projection on a stationary spheroidal screen*) study Relativistic aberration by two-focus projection on a stationary spheroidal screen.

## Our Verified Contribution

1. **Universal Spheroidal Two-Focus Sum proving for semi-major axis `a` and focal offset `c < a`, periapsis/apoapsis ray distances `(a - c)` and `(a + c)` sum exactly to major-axis diameter `(a - c) + (a + c) = 2 * a` with positive periapsis `1 <= a - c`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Two-Focus Spheroidal Screen Relativistic Aberration Focal Sum Identity) (Python `0/0/0`, `f52ad51dfd548231`):** exact-Q/integer verification.

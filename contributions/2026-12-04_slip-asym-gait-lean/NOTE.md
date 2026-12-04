# Minimal discontinuous SLIP model for asymmetric human running gaits: Constructive Lean 4 Universal gait-asymmetry identity proving unequal left/right step durations (`tLeft < tRight`) witness strictly positive gait asymmetry (`1 <= tRight - tLeft`) with exact stride closure `(tRight - tLeft) + 2 * tLeft = tLeft + tRight`

- **Original Paper:** Piotr Kowalczyk, Zofia Wróblewska, [arXiv:2612.00017](https://arxiv.org/abs/2612.00017)
- **Date (UTC):** 2026-12-04T07:17:55Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`11e7377b2a696894`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_slip_asym_gait.py`](src/verify_slip_asym_gait.py), [`lean/SlipAsymGait.lean`](lean/SlipAsymGait.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Piotr Kowalczyk, Zofia Wróblewska ([arXiv:2612.00017](https://arxiv.org/abs/2612.00017), *Minimal discontinuous SLIP model for asymmetric human running gaits*) study Minimal discontinuous SLIP model for asymmetric human running gaits.

## Our Verified Contribution

1. **Universal gait-asymmetry identity proving unequal left/right step durations (`tLeft < tRight`) witness strictly positive gait asymmetry (`1 <= tRight - tLeft`) with exact stride closure `(tRight - tLeft) + 2 * tLeft = tLeft + tRight` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Asymmetric SLIP Running-Gait Stride-Period Decomposition Law) (Python `0/0/0`, `11e7377b2a696894`):** exact-Q/integer verification.

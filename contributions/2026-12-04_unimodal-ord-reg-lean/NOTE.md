# Unimodal, Calibrated, and Order-Aware: A Deep Architecture for Reliable Ordinal Regression: Constructive Lean 4 Universal 5-Class Discrete Unimodality Envelope proving ascending left flank (`p0 <= p1 <= p2`) and descending right flank (`p4 <= p3 <= p2`) certify `p2` dominates every tail class (`max p0 p4 <= p2`) and total mass is bounded by `5 * p2`

- **Original Paper:** Guy Ben Razon, Daniel Bazar, Jonathan Svirsky, Uri Shaham, [arXiv:2612.05653](https://arxiv.org/abs/2612.05653)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`558ba79aa136bb00`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_unimodal_ord_reg.py`](src/verify_unimodal_ord_reg.py), [`lean/UnimodalOrdReg.lean`](lean/UnimodalOrdReg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Guy Ben Razon, Daniel Bazar, Jonathan Svirsky, Uri Shaham ([arXiv:2612.05653](https://arxiv.org/abs/2612.05653), *Unimodal, Calibrated, and Order-Aware: A Deep Architecture for Reliable Ordinal Regression*) study Unimodal, Calibrated, and Order-Aware: A Deep Architecture for Reliable Ordinal Regression.

## Our Verified Contribution

1. **Universal 5-Class Discrete Unimodality Envelope proving ascending left flank (`p0 <= p1 <= p2`) and descending right flank (`p4 <= p3 <= p2`) certify `p2` dominates every tail class (`max p0 p4 <= p2`) and total mass is bounded by `5 * p2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Unimodal Calibrated Ordinal-Regression Mode Dominance Bound) (Python `0/0/0`, `558ba79aa136bb00`):** exact-Q/integer verification.

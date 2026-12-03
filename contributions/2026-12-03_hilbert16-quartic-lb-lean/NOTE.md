# A quartic lower bound for the Hilbert number: Constructive Lean 4 Universal Exact Quartic Scaling (12m)^4 = 20736*m^4 & Quartic-over-Cubic Dominance

- **Original Paper:** Erik Lundberg, [arXiv:2612.01169](https://arxiv.org/abs/2612.01169)
- **Date (UTC):** 2026-12-03T17:02:03Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`573428e5b6a80e35`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_hilbert16_quartic_lb.py`](src/verify_hilbert16_quartic_lb.py), [`lean/Hilbert16QuarticLb.lean`](lean/Hilbert16QuarticLb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Erik Lundberg ([arXiv:2612.01169](https://arxiv.org/abs/2612.01169), *A quartic lower bound for the Hilbert number*) construct real planar polynomial vector fields of degree <= 12m with at least m^4 nested hyperbolic limit cycles, proving liminf H(n)/n^4 >= 12^-4.

## Our Verified Contribution

1. **Universal Exact Quartic Scaling (12m)^4 = 20736*m^4 & Quartic-over-Cubic Dominance (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Constant 1/20736 & Degree-12m Ratio Audit (Python `0/0/0`, `573428e5b6a80e35`):** exact-Q/integer verification.

# Homogeneous control of security functions via cross-domain delegation: Constructive Lean 4 Universal Delegation Privilege-Attenuation Transitivity proving chained cross-domain capability grants `pC <= pB` and `pB <= pA` never escalate beyond root domain authority `pC <= pA` and preserve non-negative restriction `pA - pB <= pA - pC`

- **Original Paper:** Nicola Poidomani, Daniele Canavese, Daniele Bringhenti, Fulvio Valenza, Matteo Repetto, [arXiv:2612.05409](https://arxiv.org/abs/2612.05409)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b13389475a0fa821`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sec_cross_deleg.py`](src/verify_sec_cross_deleg.py), [`lean/SecCrossDeleg.lean`](lean/SecCrossDeleg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nicola Poidomani, Daniele Canavese, Daniele Bringhenti, Fulvio Valenza, Matteo Repetto ([arXiv:2612.05409](https://arxiv.org/abs/2612.05409), *Homogeneous control of security functions via cross-domain delegation*) study Homogeneous control of security functions via cross-domain delegation.

## Our Verified Contribution

1. **Universal Delegation Privilege-Attenuation Transitivity proving chained cross-domain capability grants `pC <= pB` and `pB <= pA` never escalate beyond root domain authority `pC <= pA` and preserve non-negative restriction `pA - pB <= pA - pC` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Cross-Domain Security-Function Delegation Privilege-Attenuation Transitivity) (Python `0/0/0`, `b13389475a0fa821`):** exact-Q/integer verification.

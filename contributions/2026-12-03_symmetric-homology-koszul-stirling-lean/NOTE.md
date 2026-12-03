# Symmetric Homology over Arbitrary Rings: Constructive Lean 4 Universal Koszul Degree-2 & Degree-3 Acyclicity Identities & Zero-Axiom [] Signed Stirling-1 S_4/S_5 Parity Kernel

- **Original Paper:** Yuri Berest, Ajay C. Ramadoss, [arXiv:2612.03185](https://arxiv.org/abs/2612.03185)
- **Date (UTC):** 2026-12-03T11:43:38Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ff493be97895db0d`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_symmetric_homology_koszul_stirling.py`](src/verify_symmetric_homology_koszul_stirling.py), [`lean/SymmetricHomologyKoszulStirling.lean`](lean/SymmetricHomologyKoszulStirling.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuri Berest and Ajay C. Ramadoss ([arXiv:2612.03185](https://arxiv.org/abs/2612.03185), *Symmetric homology over arbitrary rings*) establish symmetric homology over arbitrary commutative base rings via crossed simplicial group structures.

## Our Verified Contribution

1. **Universal Koszul Degree-2 & Degree-3 Complex Acyclicity (`d^2 = 0` / Alternating Euler Cancellation) & Zero-Axiom `[]` Signed Stirling-1 `S_4/S_5` Parity Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively universal Koszul differential cancellation and exact symmetric-group cycle-index parity.
2. **`S_1..S_6` Unsigned/Signed Stirling Numbers, Cycle-Index Alternating Sums & `Delta S` Crossed-Simplicial Audit (Python `0/0/0`):** verifies exact factorial and signed cycle-polynomial cancellation.

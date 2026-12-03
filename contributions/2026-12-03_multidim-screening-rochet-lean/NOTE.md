# Revealed Preference Approach to Multidimensional Screening: Constructive Lean 4 Universal Rochet 2-Cycle & 3-Cycle Monotonicity from Incentive Compatibility + Zero-Axiom [] Implementable-vs-Violation Kernel

- **Original Paper:** Maxwell Rosenthal, [arXiv:2612.04080](https://arxiv.org/abs/2612.04080)
- **Date (UTC):** 2026-12-03T12:59:55Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a166c728972a9e06`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_multidim_screening_rochet.py`](src/verify_multidim_screening_rochet.py), [`lean/MultidimScreeningRochet.lean`](lean/MultidimScreeningRochet.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Maxwell Rosenthal ([arXiv:2612.04080](https://arxiv.org/abs/2612.04080), *A Revealed Preference Approach to Multidimensional Screening*) develops a data-driven revealed-preference framework for multidimensional screening.

## Our Verified Contribution

1. **Universal 2D Multidimensional IC -> Rochet 2-Cycle Monotonicity `(t1 - t2) · (q1 - q2) >= 0`, Universal 3-Type IC -> Rochet 3-Cycle Monotonicity & Zero-Axiom `[]` Implementable-vs-Nonimplementable Swap Kernel (`+24` vs `-24`) (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively transfer elimination and cyclic monotonicity.
2. **3-Type 2-Good Incentive Compatibility Menu, 2-Cycle & 3-Cycle Monotonicity (`6 >= 0`) & Swapped Violation (`-6 < 0`) Audit (Python `0/0/0`):** certifies exact multidimensional mechanism-design conditions.

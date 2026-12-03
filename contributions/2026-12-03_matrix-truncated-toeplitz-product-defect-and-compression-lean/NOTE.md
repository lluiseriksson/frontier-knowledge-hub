# Products of Matrix-Valued Truncated Toeplitz Operators: Zero-Axiom Lean 4 Exact Hankel Product-Defect Identity & Invariant/Co-Invariant Multiplicativity Criteria

- **Original Paper:** Muhammad Ahsan Khan, [arXiv:2612.02351](https://arxiv.org/abs/2612.02351)
- **Date (UTC):** 2026-12-03T01:47:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4d5f14ce6307b577`), Lean 4.36.0 `2/2` (`0 Classical.choice`, `1` axiom-free)
- **Files:** [`src/verify_truncated_toeplitz_products.py`](src/verify_truncated_toeplitz_products.py), [`lean/TruncatedToeplitzProducts.lean`](lean/TruncatedToeplitzProducts.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Muhammad Ahsan Khan ([arXiv:2612.02351](https://arxiv.org/abs/2612.02351), *Products of Matrix Valued Truncated Toeplitz Operators and Their Symbols*) studies when the product `A_φ A_ψ` of two matrix-valued truncated Toeplitz operators `A_φ = P_K M_φ |_K` on a vector-valued model space `K = H^2(E) ⊖ Θ H^2(E)` is again a truncated Toeplitz operator `A_{φ ψ}` in terms of their symbols.

## Our Verified Contribution

1. **Operator-Compression Product-Defect & Multiplicativity Calculus (Lean 4 `2/2`, `0 Classical.choice`, `1` axiom-free):** In ANY associative unital operator ring `R` with projection `P^2 = P` and `Q = 1 - P`, proves with **ZERO axioms (`[]`)** the exact Hankel-type product-defect identity `comp P (M1 M2) - comp P M1 * comp P M2 = P M1 Q M2 P`; AND proves (`[propext]`, `0 Classical.choice`) exact multiplicativity iff `P M1 Q M2 P = 0`, analytic/invariant (`Q M2 P = 0`) and co-analytic/co-invariant (`P M1 Q = 0`) sufficient criteria, plus `comp P 1 = P` and `comp P (comp P M) = comp P M`!
2. **Block-Matrix Model-Space Compression & Product-Defect Audit (Python `0/0/0`):** Audits `25` `4x4` block-matrix symbol pairs over `Z` plus `10` analytic/co-analytic product-collapse verifications.

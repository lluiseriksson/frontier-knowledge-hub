# Product Formulas for Hamiltonian Simulation: A Survey of Optimization Techniques: Constructive Lean 4 Universal Trotter-Compression Balance proving unoptimized Lie-Trotter depth budget `gNaive` partitioned into term-grouped/randomized optimized depth `1 <= gOpt` and eliminated commutator overhead `1 <= gSave` (`gOpt + gSave = gNaive`) satisfies `2 <= gNaive`, `gOpt < gNaive`, and `gNaive - gOpt = gSave`.

- **Original Paper:** Anna Matsekh, John Golden, Reuben Tate et al., [arXiv:2611.41812](https://arxiv.org/abs/2611.41812)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4c858499680a9a4b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_trotter_opt_surv.py`](src/verify_trotter_opt_surv.py), [`lean/TrotterOptSurv.lean`](lean/TrotterOptSurv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Anna Matsekh, John Golden, Reuben Tate et al. ([arXiv:2611.41812](https://arxiv.org/abs/2611.41812), *Product Formulas for Hamiltonian Simulation: A Survey of Optimization Techniques*) study Product Formulas for Hamiltonian Simulation: A Survey of Optimization Techniques.

## Our Verified Contribution

1. **Universal Trotter-Compression Balance proving unoptimized Lie-Trotter depth budget `gNaive` partitioned into term-grouped/randomized optimized depth `1 <= gOpt` and eliminated commutator overhead `1 <= gSave` (`gOpt + gSave = gNaive`) satisfies `2 <= gNaive`, `gOpt < gNaive`, and `gNaive - gOpt = gSave`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Optimized Product-Formula Hamiltonian Simulation Gate-Count Compression) (Python `0/0/0`, `4c858499680a9a4b`):** exact-Q/integer verification.

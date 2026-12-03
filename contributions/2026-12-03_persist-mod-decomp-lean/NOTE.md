# Decomposing Persistence Modules Efficiently in Theory and Practice: Constructive Lean 4 Universal Direct-Sum Proper-Split Strict Descent & Inductive Indecomposable-Count <= Generators Bound

- **Original Paper:** Tamal K. Dey, Maksim Lavrenko, [arXiv:2612.00575](https://arxiv.org/abs/2612.00575)
- **Date (UTC):** 2026-12-03T17:02:07Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f90e8240a981e648`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_persist_mod_decomp.py`](src/verify_persist_mod_decomp.py), [`lean/PersistModDecomp.lean`](lean/PersistModDecomp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tamal K. Dey, Maksim Lavrenko ([arXiv:2612.00575](https://arxiv.org/abs/2612.00575), *Decomposing Persistence Modules Efficiently in Theory and Practice*) combine direct-summand preprocessing with grade refinement and AIDA to decompose persistence modules in polynomial time.

## Our Verified Contribution

1. **Universal Direct-Sum Proper-Split Strict Descent & Inductive Indecomposable-Count <= Generators Bound (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Integer Krull-Schmidt Split Tree Conservation Audit (Python `0/0/0`, `f90e8240a981e648`):** exact-Q/integer verification.

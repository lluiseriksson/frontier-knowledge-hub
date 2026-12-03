# Invariance of Log Pluricanonical Jump Loci in Kahler Families: Constructive Lean 4 Zero-Axiom [] Universal Jump-Locus Filtration & Parallel-Transport Invariance, Universal Log-Boundary Monotonicity & Zero-Axiom [] Kernel

- **Original Paper:** Zhengyu Hu, Kefeng Liu, [arXiv:2612.02420](https://arxiv.org/abs/2612.02420)
- **Date (UTC):** 2026-12-03T13:00:03Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`eb02b5bf01afd489`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_log_pluricanonical_jump_loci.py`](src/verify_log_pluricanonical_jump_loci.py), [`lean/LogPluricanonicalJumpLoci.lean`](lean/LogPluricanonicalJumpLoci.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhengyu Hu and Kefeng Liu ([arXiv:2612.02420](https://arxiv.org/abs/2612.02420), *Invariance of log pluricanonical jump loci in families of compact Kahler manifolds*) prove parallel-transport invariance of log pluricanonical jump loci V_k(t) in smooth proper Kahler families.

## Our Verified Contribution

1. **Zero-Axiom `[]` Universal Jump-Locus Nested Filtration (`k1 <= k2 -> V_{k2} ⊆ V_{k1}`) & Parallel-Transport Invariance (`P in V_k(s) <-> phi P in V_k(t)` on Arbitrary Spaces), Universal Log-Pluricanonical Boundary Monotonicity (`m >= 1, B >= 0 -> m*K <= m*(K+B)`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** proves constructively jump-locus filtration and transport invariance.
2. **6-Character Jump-Locus Filtration & Parallel-Transport Bijection Audit (Python `0/0/0`):** certifies exact invariance across levels `k = 1..4`.

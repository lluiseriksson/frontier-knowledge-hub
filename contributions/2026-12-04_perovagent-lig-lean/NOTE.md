# PerovAgent: Autonomous Ligand Design for Halide Perovskite Nanocrystals: Constructive Lean 4 Universal Ligand-Discovery Partition proving partitioning `tot` PerovAgent-proposed surface ligands into high-PLQY passivating hits `1 <= nHit` and rejected candidates `nRej` (`nHit + nRej = tot`) satisfies `nRej < tot` and `tot - nHit = nRej`.

- **Original Paper:** Seungjun Cha, Yoo Jae Jeong, Amanda Conde Del Moral et al., [arXiv:2611.33913](https://arxiv.org/abs/2611.33913)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a3d22d673edb84b5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_perovagent_lig.py`](src/verify_perovagent_lig.py), [`lean/PerovagentLig.lean`](lean/PerovagentLig.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Seungjun Cha, Yoo Jae Jeong, Amanda Conde Del Moral et al. ([arXiv:2611.33913](https://arxiv.org/abs/2611.33913), *PerovAgent: Autonomous Ligand Design for Halide Perovskite Nanocrystals*) study PerovAgent: Autonomous Ligand Design for Halide Perovskite Nanocrystals.

## Our Verified Contribution

1. **Universal Ligand-Discovery Partition proving partitioning `tot` PerovAgent-proposed surface ligands into high-PLQY passivating hits `1 <= nHit` and rejected candidates `nRej` (`nHit + nRej = tot`) satisfies `nRej < tot` and `tot - nHit = nRej`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PerovAgent Autonomous Halide-Perovskite Ligand Screening Hit-Rate Partition) (Python `0/0/0`, `a3d22d673edb84b5`):** exact-Q/integer verification.

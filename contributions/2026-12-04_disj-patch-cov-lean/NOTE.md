# Covering Things with Disjoint Things: From Segments to Planar Patches: Constructive Lean 4 Universal Disjoint-Patch Area Partition proving three disjoint patches of measures `a1, a2, a3` covering target `T <= a1 + a2 + a3` satisfy exact overshoot accounting `T + ((a1 + a2 + a3) - T) = a1 + a2 + a3` and monotonicity under patch growth

- **Original Paper:** Madhumita Kundu, Soumi Nandi, [arXiv:2612.05607](https://arxiv.org/abs/2612.05607)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a56b3c225b4c7993`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_disj_patch_cov.py`](src/verify_disj_patch_cov.py), [`lean/DisjPatchCov.lean`](lean/DisjPatchCov.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Madhumita Kundu, Soumi Nandi ([arXiv:2612.05607](https://arxiv.org/abs/2612.05607), *Covering Things with Disjoint Things: From Segments to Planar Patches*) study Covering Things with Disjoint Things: From Segments to Planar Patches.

## Our Verified Contribution

1. **Universal Disjoint-Patch Area Partition proving three disjoint patches of measures `a1, a2, a3` covering target `T <= a1 + a2 + a3` satisfy exact overshoot accounting `T + ((a1 + a2 + a3) - T) = a1 + a2 + a3` and monotonicity under patch growth (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Disjoint Planar-Patch Covering Measure Sufficiency & Excess Identity) (Python `0/0/0`, `a56b3c225b4c7993`):** exact-Q/integer verification.

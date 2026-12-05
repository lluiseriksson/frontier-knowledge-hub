# The parameterized diameter problem for permutation groups: Constructive Lean 4 Universal Cayley-Diameter Word-Length Sub-Additivity proving whenever generator word lengths obey `dG <= diam`, `dH <= diam`, and product word length `dGH <= dG + dH`, the composed permutation length is bounded by `dGH <= 2 * diam`

- **Original Paper:** Markus Lohrey, [arXiv:2612.04549](https://arxiv.org/abs/2612.04549)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b297023b82c5322d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_perm_grp_diam.py`](src/verify_perm_grp_diam.py), [`lean/PermGrpDiam.lean`](lean/PermGrpDiam.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Markus Lohrey ([arXiv:2612.04549](https://arxiv.org/abs/2612.04549), *The parameterized diameter problem for permutation groups*) study The parameterized diameter problem for permutation groups.

## Our Verified Contribution

1. **Universal Cayley-Diameter Word-Length Sub-Additivity proving whenever generator word lengths obey `dG <= diam`, `dH <= diam`, and product word length `dGH <= dG + dH`, the composed permutation length is bounded by `dGH <= 2 * diam` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Permutation-Group Parameterized Cayley-Diameter Sub-Additivity Bound) (Python `0/0/0`, `b297023b82c5322d`):** exact-Q/integer verification.

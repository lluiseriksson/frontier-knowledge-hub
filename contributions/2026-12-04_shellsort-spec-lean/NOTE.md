# Spectral Contraction for Shellsort with Restricted Gaps: Constructive Lean 4 Universal Two-Pass Spectral Contraction proving consecutive pass halvings `2 * inv1 <= inv0` and `2 * inv2 <= inv1` guarantee `4 * inv2 <= inv0`

- **Original Paper:** Miaozhen Yu, [arXiv:2612.04444](https://arxiv.org/abs/2612.04444)
- **Date (UTC):** 2026-12-04T18:58:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`711a23cf25d05d2c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_shellsort_spec.py`](src/verify_shellsort_spec.py), [`lean/ShellsortSpec.lean`](lean/ShellsortSpec.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Miaozhen Yu ([arXiv:2612.04444](https://arxiv.org/abs/2612.04444), *Spectral Contraction for Shellsort with Restricted Gaps*) study Spectral Contraction for Shellsort with Restricted Gaps.

## Our Verified Contribution

1. **Universal Two-Pass Spectral Contraction proving consecutive pass halvings `2 * inv1 <= inv0` and `2 * inv2 <= inv1` guarantee `4 * inv2 <= inv0` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Shellsort Restricted-Gap Two-Pass Spectral Contraction Bound) (Python `0/0/0`, `711a23cf25d05d2c`):** exact-Q/integer verification.

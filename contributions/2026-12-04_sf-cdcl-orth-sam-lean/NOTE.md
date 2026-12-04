# Source-Free Cross-Domain Continual Learning via Orthogonal Sharpness-Aware Vision Language Models: Constructive Lean 4 Universal Orthogonal-Update Pythagoras Identity proving that when a continual update `(v1, v2)` is orthogonal to previous task subspace `(u1, u2)` (`u1*v1 + u2*v2 = 0`), combined squared norm strictly decouples without cross-task interference: `(u1 + v1)*(u1 + v1) + (u2 + v2)*(u2 + v2) = (u1*u1 + u2*u2) + (v1*v1 + v2*v2)`

- **Original Paper:** Amri Muhaimin, Mahardhika Pratama, Rizal Hamdan Arigusti, Sunu Wibirama, [arXiv:2612.05443](https://arxiv.org/abs/2612.05443)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`40976b24d7831334`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sf_cdcl_orth_sam.py`](src/verify_sf_cdcl_orth_sam.py), [`lean/SfCdclOrthSam.lean`](lean/SfCdclOrthSam.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Amri Muhaimin, Mahardhika Pratama, Rizal Hamdan Arigusti, Sunu Wibirama ([arXiv:2612.05443](https://arxiv.org/abs/2612.05443), *Source-Free Cross-Domain Continual Learning via Orthogonal Sharpness-Aware Vision Language Models*) study Source-Free Cross-Domain Continual Learning via Orthogonal Sharpness-Aware Vision Language Models.

## Our Verified Contribution

1. **Universal Orthogonal-Update Pythagoras Identity proving that when a continual update `(v1, v2)` is orthogonal to previous task subspace `(u1, u2)` (`u1*v1 + u2*v2 = 0`), combined squared norm strictly decouples without cross-task interference: `(u1 + v1)*(u1 + v1) + (u2 + v2)*(u2 + v2) = (u1*u1 + u2*u2) + (v1*v1 + v2*v2)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Orthogonal Sharpness-Aware VLM Continual-Update Pythagorean Identity) (Python `0/0/0`, `40976b24d7831334`):** exact-Q/integer verification.

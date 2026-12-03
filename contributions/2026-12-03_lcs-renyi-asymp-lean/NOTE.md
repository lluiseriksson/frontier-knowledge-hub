# Almost sure asymptotics of the longest common substring: Constructive Lean 4 Universal Renyi-2 Collision-Probability Cauchy-Schwarz Lower Bound (2*(p1^2+p2^2) >= (p1+p2)^2)

- **Original Paper:** Saeed Shaabanian, [arXiv:2612.01436](https://arxiv.org/abs/2612.01436)
- **Date (UTC):** 2026-12-03T17:03:48Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`765acfd4269523c4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lcs_renyi_asymp.py`](src/verify_lcs_renyi_asymp.py), [`lean/LcsRenyiAsymp.lean`](lean/LcsRenyiAsymp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Saeed Shaabanian ([arXiv:2612.01436](https://arxiv.org/abs/2612.01436), *Almost sure asymptotics of the longest common substring*) determine almost sure matching-length asymptotics of the longest common substring of symbolic sequences via Renyi entropy.

## Our Verified Contribution

1. **Universal Renyi-2 Collision-Probability Cauchy-Schwarz Lower Bound (2*(p1^2+p2^2) >= (p1+p2)^2) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Renyi-2 Collision Bound & Symbolic LCS Monotonicity Audit (Python `0/0/0`, `765acfd4269523c4`):** exact-Q/integer verification.

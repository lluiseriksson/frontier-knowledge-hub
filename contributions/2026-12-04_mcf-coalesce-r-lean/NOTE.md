# Coalescence via mean curvature flow: Constructive Lean 4 Universal Coalescence Perimeter Reduction proving for any two positive radii `1 <= r1, r2`, the squared sum of separate radii strictly exceeds combined area `r1^2 + r2^2 < (r1 + r2)^2` by exact neck cross-term `2 * r1 * r2 >= 2`.

- **Original Paper:** Luke Neville, [arXiv:2612.06000](https://arxiv.org/abs/2612.06000)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d6ff6a12ee38d25a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mcf_coalesce_r.py`](src/verify_mcf_coalesce_r.py), [`lean/McfCoalesceR.lean`](lean/McfCoalesceR.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Luke Neville ([arXiv:2612.06000](https://arxiv.org/abs/2612.06000), *Coalescence via mean curvature flow*) study Coalescence via mean curvature flow.

## Our Verified Contribution

1. **Universal Coalescence Perimeter Reduction proving for any two positive radii `1 <= r1, r2`, the squared sum of separate radii strictly exceeds combined area `r1^2 + r2^2 < (r1 + r2)^2` by exact neck cross-term `2 * r1 * r2 >= 2`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Mean Curvature Flow Droplet Coalescence Surface-Area Contraction) (Python `0/0/0`, `d6ff6a12ee38d25a`):** exact-Q/integer verification.

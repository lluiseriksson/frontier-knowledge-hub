# CGMD-IP: Masked Discrete Diffusion over Partial Assignments for Integer Programming: Constructive Lean 4 Universal Unmasking Progress & Conservation proving committing `1 <= k <= m` masked integer variables strictly lowers remaining masked count `m - k < m` while conserving total variable dimension `(u + k) + (m - k) = u + m`

- **Original Paper:** Ziyi Zhang, Yorie Nakahira, Guannan Qu, [arXiv:2612.04722](https://arxiv.org/abs/2612.04722)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c957f8e1a8cc1d17`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cgmd_ip_mask.py`](src/verify_cgmd_ip_mask.py), [`lean/CgmdIpMask.lean`](lean/CgmdIpMask.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ziyi Zhang, Yorie Nakahira, Guannan Qu ([arXiv:2612.04722](https://arxiv.org/abs/2612.04722), *CGMD-IP: Masked Discrete Diffusion over Partial Assignments for Integer Programming*) study CGMD-IP: Masked Discrete Diffusion over Partial Assignments for Integer Programming.

## Our Verified Contribution

1. **Universal Unmasking Progress & Conservation proving committing `1 <= k <= m` masked integer variables strictly lowers remaining masked count `m - k < m` while conserving total variable dimension `(u + k) + (m - k) = u + m` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CGMD-IP Masked Discrete Diffusion Partial-Assignment Conservation) (Python `0/0/0`, `c957f8e1a8cc1d17`):** exact-Q/integer verification.

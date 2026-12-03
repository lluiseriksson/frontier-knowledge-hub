# The instance-dependent price of certified Lipschitz optimization: Constructive Lean 4 Universal Sampling-Game Constant Strict Descent (C(d+1) < C(d) for EVERY d >= 2)

- **Original Paper:** Ruiqi Zhao, [arXiv:2612.00986](https://arxiv.org/abs/2612.00986)
- **Date (UTC):** 2026-12-03T17:03:41Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9eaf81c463884324`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_certified_lipschitz_opt.py`](src/verify_certified_lipschitz_opt.py), [`lean/CertifiedLipschitzOpt.lean`](lean/CertifiedLipschitzOpt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ruiqi Zhao ([arXiv:2612.00986](https://arxiv.org/abs/2612.00986), *The instance-dependent price of certified Lipschitz optimization*) determine instance-dependent evaluation complexity for certified Lipschitz optimization with sharp asymptotic sampling-game constant (d+1)(d+2)/2^d.

## Our Verified Contribution

1. **Universal Sampling-Game Constant Strict Descent (C(d+1) < C(d) for EVERY d >= 2) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Optimal Constant C(d) Peak & Descent Audit (Python `0/0/0`, `9eaf81c463884324`):** exact-Q/integer verification.

# miniREM: a few-pass EM algorithm for Gaussian mixtures (`arXiv:2612.11252`)

- **Author:** Eyal Weiss (`cs.LG`)
- **Sweep:** `#1888` (`OPP-2026-12-08-19925`) | **Cycle:** `#1888` | **Contrib:** `#18399`
- **Verification:**
  - Exact-Q Python (`python -W error verify_minirem_gaussian_mixtures.py`)
  - Constructive Lean 4.36.0 `Init`-only (`lean/MiniremGaussianMixtures.lean`, `20` theorems, `0` sorry, `ALL_ZERO_BAD`)

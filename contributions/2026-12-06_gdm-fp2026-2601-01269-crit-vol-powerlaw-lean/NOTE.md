# formal-papers-2026: Critical Volatility Log-Normal to Power-Law Transition (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Valerii Kremnev), [github:google-deepmind/formal-papers-2026/2601.01269](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.01269)
- **Date (UTC):** 2026-12-06T15:58:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fc3ec5f50e688b8b`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_crit_vol_powerlaw.py`](src/verify_gdm_crit_vol_powerlaw.py), [`lean/GdmCritVolPowerlaw.lean`](lean/GdmCritVolPowerlaw.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.01269](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.01269)) formalizes Valerii Kremnev's critical volatility threshold for log-normal to power-law transition in Lean 4.

## Our Verified Contribution

1. **Universal Stationary-Tail Phase Transition Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Critical Volatility Threshold Audit (Python `0/0/0`, `fc3ec5f50e688b8b`):** exact-Q/integer verification.

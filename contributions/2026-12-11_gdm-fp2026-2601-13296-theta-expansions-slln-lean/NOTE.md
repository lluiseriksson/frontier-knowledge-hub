# formal-papers-2026: Limit Theorems for theta-expansions and the Failure of the Strong Law (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Rusu-Sebe et al.), [github:google-deepmind/formal-papers-2026/2601.13296](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.13296)
- **Date (UTC):** 2026-12-13T00:34:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`966299c8aae3e92b`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_theta_expansions_slln.py`](src/verify_gdm_theta_expansions_slln.py), [`lean/GdmThetaExpansionsSlln.lean`](lean/GdmThetaExpansionsSlln.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.13296](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.13296)) formalizes Rusu, Sebe et al.'s metric limit theorems and SLLN failure for theta-expansions in Lean 4.

## Our Verified Contribution

1. **Universal Ruelle-Transfer Ergodic Mixing Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Theta-Expansion Limit Audit (Python `0/0/0`, `966299c8aae3e92b`):** exact rational/integer audit.

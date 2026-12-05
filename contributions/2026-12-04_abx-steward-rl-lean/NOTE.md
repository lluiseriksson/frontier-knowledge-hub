# Reinforcement Learning for Antibiotic Stewardship in a Simulated Hospital Ward with Coupled Within-Host and Transmission Dynamics: Constructive Lean 4 Universal Ward Colonization-Occupancy Balance proving partitioning `tot` hospital beds into colonized/infected `inf` and uninfected `1 <= clean` patients (`inf + clean = tot`) satisfies `inf < tot` and `tot - inf = clean`.

- **Original Paper:** Hsuan-Wei Lee, Te-Chun Liu, [arXiv:2611.38426](https://arxiv.org/abs/2611.38426)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`000a1a08ba6ff1fd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_abx_steward_rl.py`](src/verify_abx_steward_rl.py), [`lean/AbxStewardRl.lean`](lean/AbxStewardRl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hsuan-Wei Lee, Te-Chun Liu ([arXiv:2611.38426](https://arxiv.org/abs/2611.38426), *Reinforcement Learning for Antibiotic Stewardship in a Simulated Hospital Ward with Coupled Within-Host and Transmission Dynamics*) study Reinforcement Learning for Antibiotic Stewardship in a Simulated Hospital Ward with Coupled Within-Host and Transmission Dynamics.

## Our Verified Contribution

1. **Universal Ward Colonization-Occupancy Balance proving partitioning `tot` hospital beds into colonized/infected `inf` and uninfected `1 <= clean` patients (`inf + clean = tot`) satisfies `inf < tot` and `tot - inf = clean`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Hospital-Ward Antibiotic-Stewardship RL Bed-Occupancy Conservation) (Python `0/0/0`, `000a1a08ba6ff1fd`):** exact-Q/integer verification.

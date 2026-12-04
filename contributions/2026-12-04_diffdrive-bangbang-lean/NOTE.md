# Rest-to-rest time-optimal trajectories for differential drive vehicles with bounded wheel accelerations: finite switching, switch patterns and a numerical synthesis: Constructive Lean 4 Universal rest-to-rest switching symmetry proving accelerating at `+a` for duration `t` followed by decelerating at `-a` for equal duration `t` returns wheel velocity identically to zero (`a * t + (-a) * t = 0`)

- **Original Paper:** Ubaldo Ruiz, [arXiv:2612.00726](https://arxiv.org/abs/2612.00726)
- **Date (UTC):** 2026-12-04T12:05:48Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`07f1179f93dd5f0b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_diffdrive_bangbang.py`](src/verify_diffdrive_bangbang.py), [`lean/DiffdriveBangbang.lean`](lean/DiffdriveBangbang.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ubaldo Ruiz ([arXiv:2612.00726](https://arxiv.org/abs/2612.00726), *Rest-to-rest time-optimal trajectories for differential drive vehicles with bounded wheel accelerations: finite switching, switch patterns and a numerical synthesis*) study Rest-to-rest time-optimal trajectories for differential drive vehicles with bounded wheel accelerations: finite switching, switch patterns and a numerical synthesis.

## Our Verified Contribution

1. **Universal rest-to-rest switching symmetry proving accelerating at `+a` for duration `t` followed by decelerating at `-a` for equal duration `t` returns wheel velocity identically to zero (`a * t + (-a) * t = 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Differential-Drive Symmetric Rest-to-Rest Bang-Bang Terminal Rest Identity) (Python `0/0/0`, `07f1179f93dd5f0b`):** exact-Q/integer verification.

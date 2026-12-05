# Phase-resolved dynamics of periodic lift-off and reattachment in an acoustically forced jet diffusion flame: Constructive Lean 4 Universal Acoustic-Cycle Duty Partition proving splitting a forcing cycle `cyc = lift + att` into lifted phase `lift` and reattached phase `1 <= att` satisfies `lift < cyc` and `cyc - lift = att`.

- **Original Paper:** Y. Sungtaek Ju, [arXiv:2611.39167](https://arxiv.org/abs/2611.39167)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ccfd0e2a0a1f70cd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_jet_flame_lift.py`](src/verify_jet_flame_lift.py), [`lean/JetFlameLift.lean`](lean/JetFlameLift.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Y. Sungtaek Ju ([arXiv:2611.39167](https://arxiv.org/abs/2611.39167), *Phase-resolved dynamics of periodic lift-off and reattachment in an acoustically forced jet diffusion flame*) study Phase-resolved dynamics of periodic lift-off and reattachment in an acoustically forced jet diffusion flame.

## Our Verified Contribution

1. **Universal Acoustic-Cycle Duty Partition proving splitting a forcing cycle `cyc = lift + att` into lifted phase `lift` and reattached phase `1 <= att` satisfies `lift < cyc` and `cyc - lift = att`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Acoustically-Forced Jet-Flame Periodic Lift-Off/Reattachment Phase Conservation) (Python `0/0/0`, `ccfd0e2a0a1f70cd`):** exact-Q/integer verification.

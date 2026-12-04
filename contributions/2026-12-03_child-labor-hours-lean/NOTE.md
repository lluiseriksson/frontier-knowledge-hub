# Reassessing the Measurement of Child Labor: Trends Across World Regions, 2000-2025: Constructive Lean 4 Universal inclusive-hours dominance proving including non-negative household chores (`hChore`) preserves all economic-threshold crossings (`thr <= hEcon => thr <= hEcon + hChore`) and strictly increases total burden whenever `0 < hChore`

- **Original Paper:** Fengqing Chao, Estelle Laurière, Weichu Zhao, Yichang Shi, Andrea Verhulst-Georgoulis, [arXiv:2612.01384](https://arxiv.org/abs/2612.01384)
- **Date (UTC):** 2026-12-04T02:34:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`48469c4fbf272cfa`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_child_labor_hours.py`](src/verify_child_labor_hours.py), [`lean/ChildLaborHours.lean`](lean/ChildLaborHours.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Fengqing Chao, Estelle Laurière, Weichu Zhao, Yichang Shi, Andrea Verhulst-Georgoulis ([arXiv:2612.01384](https://arxiv.org/abs/2612.01384), *Reassessing the Measurement of Child Labor: Trends Across World Regions, 2000-2025*) study Reassessing the Measurement of Child Labor: Trends Across World Regions, 2000-2025.

## Our Verified Contribution

1. **Universal inclusive-hours dominance proving including non-negative household chores (`hChore`) preserves all economic-threshold crossings (`thr <= hEcon => thr <= hEcon + hChore`) and strictly increases total burden whenever `0 < hChore` (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Child-Labor Weekly-Hours Threshold Monotonicity with Household Chores) (Python `0/0/0`, `48469c4fbf272cfa`):** exact-Q/integer verification.

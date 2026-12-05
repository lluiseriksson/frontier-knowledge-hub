# Sweep #7425 — A Four-State Potts Model in $\text{Nb}_4\text{Se}_4\text{I}_4$: Constructive Lean 4 Universal 4-State Potts Partition proving total Nb4Se4I4 cluster sites `tot` split into dominant Potts-state sites `1 <= nDom` and the remaining three Potts orientations `nOth` (`nDom + nOth = tot`) satisfies `nOth < tot` and `tot - nDom = nOth`. (`arXiv:2611.35075`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Luke J. Meiler, Veronica J. Stewart, Wyatt L. Bunstine et al. ([arXiv:2611.35075](https://arxiv.org/abs/2611.35075))
- **Contribution:** `contributions/2026-12-04_nb4se4i4-potts4-lean` (#7163)
- **Verification:** Python `0/0/0` (`0fe3e94ab3b4e4b9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal 4-State Potts Partition proving total Nb4Se4I4 cluster sites `tot` split into dominant Potts-state sites `1 <= nDom` and the remaining three Potts orientations `nOth` (`nDom + nOth = tot`) satisfies `nOth < tot` and `tot - nDom = nOth`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Nb4Se4I4 Four-State Potts Model Ordered-Domain Majority Conservation) (`0/0/0`):** exact arithmetic audit (`0fe3e94ab3b4e4b9`).

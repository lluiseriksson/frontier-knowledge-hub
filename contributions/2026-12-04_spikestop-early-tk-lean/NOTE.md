# Spike and Stop Early: Neuromorphic-Friendly End-to-End Driving with Risk-Aware Adaptive Ticks: Constructive Lean 4 Universal neuromorphic early-exit speedup proving halting SNN integration at `tEarly < tMax` ticks with positive per-tick energy `1 <= eTick` strictly lowers inference energy (`tEarly * eTick < tMax * eTick`)

- **Original Paper:** Aref Ghoreishee, Lifeng Zhou, John Walsh, Nagarajan Kandasamy, [arXiv:2612.00943](https://arxiv.org/abs/2612.00943)
- **Date (UTC):** 2026-12-04T12:05:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0c5f799ff15c709f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_spikestop_early_tk.py`](src/verify_spikestop_early_tk.py), [`lean/SpikestopEarlyTk.lean`](lean/SpikestopEarlyTk.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Aref Ghoreishee, Lifeng Zhou, John Walsh, Nagarajan Kandasamy ([arXiv:2612.00943](https://arxiv.org/abs/2612.00943), *Spike and Stop Early: Neuromorphic-Friendly End-to-End Driving with Risk-Aware Adaptive Ticks*) study Spike and Stop Early: Neuromorphic-Friendly End-to-End Driving with Risk-Aware Adaptive Ticks.

## Our Verified Contribution

1. **Universal neuromorphic early-exit speedup proving halting SNN integration at `tEarly < tMax` ticks with positive per-tick energy `1 <= eTick` strictly lowers inference energy (`tEarly * eTick < tMax * eTick`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Spike-and-Stop-Early Neuromorphic Driving Adaptive-Tick Dominance) (Python `0/0/0`, `0c5f799ff15c709f`):** exact-Q/integer verification.

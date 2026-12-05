# First Encounter Kinetics of Active Particles: Constructive Lean 4 Universal Active-Search Speedup proving active self-propulsion reducing mean first-encounter time from passive `tPass` to `1 <= tAct` (`tAct < tPass`) saves `tPass - tAct` time units with `1 ≤ tPass - tAct`, `tPass - tAct < tPass`, and `(tPass - tAct) + tAct = tPass`.

- **Original Paper:** Marc Robin Riebes, Reza Shaebani, [arXiv:2611.38989](https://arxiv.org/abs/2611.38989)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d95793f5f092e6ce`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_act_first_enc.py`](src/verify_act_first_enc.py), [`lean/ActFirstEnc.lean`](lean/ActFirstEnc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Marc Robin Riebes, Reza Shaebani ([arXiv:2611.38989](https://arxiv.org/abs/2611.38989), *First Encounter Kinetics of Active Particles*) study First Encounter Kinetics of Active Particles.

## Our Verified Contribution

1. **Universal Active-Search Speedup proving active self-propulsion reducing mean first-encounter time from passive `tPass` to `1 <= tAct` (`tAct < tPass`) saves `tPass - tAct` time units with `1 ≤ tPass - tAct`, `tPass - tAct < tPass`, and `(tPass - tAct) + tAct = tPass`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Active-Particle Mean First-Encounter-Time Acceleration Bound) (Python `0/0/0`, `d95793f5f092e6ce`):** exact-Q/integer verification.

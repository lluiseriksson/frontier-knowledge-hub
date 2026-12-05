# Sweep #7017 — Developments of the EVN to optimize SKA-VLBI and ngVLA synergies: Constructive Lean 4 Universal VLBI Baseline Multiplicity proving `2 <= n` cross-correlated VLBI antennas form `n * (n - 1)` ordered baseline products that are always even (`(n * (n - 1)) % 2 = 0`) and satisfy `2 ≤ n * (n - 1)`. (`arXiv:2611.41313`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** M. Kadler, S. Garrington, F. Eppel et al. ([arXiv:2611.41313](https://arxiv.org/abs/2611.41313))
- **Contribution:** `contributions/2026-12-04_evn-ska-vlbi-lean` (#6755)
- **Verification:** Python `0/0/0` (`d68b605b5ba42d51`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal VLBI Baseline Multiplicity proving `2 <= n` cross-correlated VLBI antennas form `n * (n - 1)` ordered baseline products that are always even (`(n * (n - 1)) % 2 = 0`) and satisfy `2 ≤ n * (n - 1)`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (EVN-SKA-ngVLA VLBI Interferometric Baseline-Pair Parity Identity) (`0/0/0`):** exact arithmetic audit (`d68b605b5ba42d51`).

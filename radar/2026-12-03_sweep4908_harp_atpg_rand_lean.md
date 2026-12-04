# Sweep #4908 — HARP: Rethinking ATPG-Augmented On-Chip Random Patterns to Enhance Test Efficiency: Constructive Lean 4 Universal ATPG-Augmented Fault-Coverage Gain proving adding `fAtpg >= 1` hard-to-detect faults to random-pattern coverage `fRand + fAtpg = fCov <= fTot` strictly increases coverage `fRand < fCov` and strictly lowers undetected faults `fTot - fCov < fTot - fRand` (`arXiv:2612.04797`)

- **Date (UTC):** 2026-12-04T18:59:13Z
- **Original author(s):** Md Rezoan Ferdous, Aritra Dasgupta, Sudipta Paria, Swarup Bhunia ([arXiv:2612.04797](https://arxiv.org/abs/2612.04797))
- **Contribution:** `contributions/2026-12-04_harp-atpg-rand-lean` (#4762)
- **Verification:** Python `0/0/0` (`6ed031c43f93f546`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal ATPG-Augmented Fault-Coverage Gain proving adding `fAtpg >= 1` hard-to-detect faults to random-pattern coverage `fRand + fAtpg = fCov <= fTot` strictly increases coverage `fRand < fCov` and strictly lowers undetected faults `fTot - fCov < fTot - fRand` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (HARP ATPG-Augmented On-Chip Random Pattern Fault-Coverage Monotonicity) (`0/0/0`):** exact arithmetic audit (`6ed031c43f93f546`).

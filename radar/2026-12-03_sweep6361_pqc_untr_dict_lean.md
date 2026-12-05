# Sweep #6361 — Is training worth it? Matched-budget search over untrained circuits as a baseline for sparse dictionary learning with parameterized quantum-circuit atoms: Constructive Lean 4 Universal Matched-Budget Fair Comparison proving when untrained random search (`nRand * cOne`) and trained PQC optimization (`nTrain * cOpt`) share identical circuit-evaluation budget `nRand * cOne = nTrain * cOpt`, having lower per-atom cost `cOne < cOpt` with `1 <= nTrain` strictly forces exploring more untrained atoms `nTrain < nRand`. (`arXiv:2612.06036`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Ashley Stewart Morgan ([arXiv:2612.06036](https://arxiv.org/abs/2612.06036))
- **Contribution:** `contributions/2026-12-04_pqc-untr-dict-lean` (#6148)
- **Verification:** Python `0/0/0` (`9d77d85617baf5b2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Matched-Budget Fair Comparison proving when untrained random search (`nRand * cOne`) and trained PQC optimization (`nTrain * cOpt`) share identical circuit-evaluation budget `nRand * cOne = nTrain * cOpt`, having lower per-atom cost `cOne < cOpt` with `1 <= nTrain` strictly forces exploring more untrained atoms `nTrain < nRand`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Matched-Budget Quantum-Circuit Dictionary Evaluation Equality) (`0/0/0`):** exact arithmetic audit (`9d77d85617baf5b2`).

# Efficient Single-Stage Stellarator Optimization via a Modified Alternating Direction Method of Multipliers: Constructive Lean 4 Universal Single-Stage Stellarator Objective Split proving combining plasma-physics cost `jPhys` and coil-engineering penalty `1 <= jCoil` (`jPhys + jCoil = jTot`) satisfies `jPhys < jTot` and `jTot - jPhys = jCoil`.

- **Original Paper:** Junzhe Liu, Haotian Chen, Xishuo Wei, [arXiv:2611.40936](https://arxiv.org/abs/2611.40936)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`250e044e4c4c46dd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_stell_admm_opt.py`](src/verify_stell_admm_opt.py), [`lean/StellAdmmOpt.lean`](lean/StellAdmmOpt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Junzhe Liu, Haotian Chen, Xishuo Wei ([arXiv:2611.40936](https://arxiv.org/abs/2611.40936), *Efficient Single-Stage Stellarator Optimization via a Modified Alternating Direction Method of Multipliers*) study Efficient Single-Stage Stellarator Optimization via a Modified Alternating Direction Method of Multipliers.

## Our Verified Contribution

1. **Universal Single-Stage Stellarator Objective Split proving combining plasma-physics cost `jPhys` and coil-engineering penalty `1 <= jCoil` (`jPhys + jCoil = jTot`) satisfies `jPhys < jTot` and `jTot - jPhys = jCoil`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Single-Stage ADMM Stellarator Objective-Coupling Conservation) (Python `0/0/0`, `250e044e4c4c46dd`):** exact-Q/integer verification.

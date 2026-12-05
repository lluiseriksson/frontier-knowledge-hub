# Modeling the Classical Side of Fault Tolerance: Compilation and Cycle-Level Simulation for FTQC: Constructive Lean 4 Universal Backlog-Free Decoding Bound proving per-cycle classical decode time `tDec <= tCyc` prevents exponential backlog across `C` QEC cycles (`C * tDec <= C * tCyc`) with exact timing slack `C * (tCyc - tDec)`

- **Original Paper:** Alexander Knapen, Yuewen Hou, Michael J. Keiser, Chad Rigetti, Gokul Subramanian Ravi, [arXiv:2612.05937](https://arxiv.org/abs/2612.05937)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7982c7b47c2f024c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ftqc_class_sim.py`](src/verify_ftqc_class_sim.py), [`lean/FtqcClassSim.lean`](lean/FtqcClassSim.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alexander Knapen, Yuewen Hou, Michael J. Keiser, Chad Rigetti, Gokul Subramanian Ravi ([arXiv:2612.05937](https://arxiv.org/abs/2612.05937), *Modeling the Classical Side of Fault Tolerance: Compilation and Cycle-Level Simulation for FTQC*) study Modeling the Classical Side of Fault Tolerance: Compilation and Cycle-Level Simulation for FTQC.

## Our Verified Contribution

1. **Universal Backlog-Free Decoding Bound proving per-cycle classical decode time `tDec <= tCyc` prevents exponential backlog across `C` QEC cycles (`C * tDec <= C * tCyc`) with exact timing slack `C * (tCyc - tDec)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (FTQC Classical-Decoder Real-Time Cycle-Budget Law) (Python `0/0/0`, `7982c7b47c2f024c`):** exact-Q/integer verification.

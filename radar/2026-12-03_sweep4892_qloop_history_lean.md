# Sweep #4892 — Keep, Measure, Erase: What a Quantum Loop Does with Its History: Constructive Lean 4 Universal Quantum-History Register Conservation proving that partitioning loop-history qubits into kept `qKeep`, measured `qMeas`, and uncomputed/erased `qErase` registers (`qKeep + qMeas + qErase = qTot`) enforces `qKeep + qMeas <= qTot ∧ qTot - (qKeep + qMeas) = qErase` (`arXiv:2612.04774`)

- **Date (UTC):** 2026-12-04T18:59:09Z
- **Original author(s):** Sanad Kadu, Amr Sabry ([arXiv:2612.04774](https://arxiv.org/abs/2612.04774))
- **Contribution:** `contributions/2026-12-04_qloop-history-lean` (#4746)
- **Verification:** Python `0/0/0` (`5f50fb1fd5f7c413`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Quantum-History Register Conservation proving that partitioning loop-history qubits into kept `qKeep`, measured `qMeas`, and uncomputed/erased `qErase` registers (`qKeep + qMeas + qErase = qTot`) enforces `qKeep + qMeas <= qTot ∧ qTot - (qKeep + qMeas) = qErase` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Quantum Loop Keep-Measure-Erase History-Register Conservation) (`0/0/0`):** exact arithmetic audit (`5f50fb1fd5f7c413`).

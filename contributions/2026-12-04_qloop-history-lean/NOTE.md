# Keep, Measure, Erase: What a Quantum Loop Does with Its History: Constructive Lean 4 Universal Quantum-History Register Conservation proving that partitioning loop-history qubits into kept `qKeep`, measured `qMeas`, and uncomputed/erased `qErase` registers (`qKeep + qMeas + qErase = qTot`) enforces `qKeep + qMeas <= qTot ∧ qTot - (qKeep + qMeas) = qErase`

- **Original Paper:** Sanad Kadu, Amr Sabry, [arXiv:2612.04774](https://arxiv.org/abs/2612.04774)
- **Date (UTC):** 2026-12-04T18:59:09Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5f50fb1fd5f7c413`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qloop_history.py`](src/verify_qloop_history.py), [`lean/QloopHistory.lean`](lean/QloopHistory.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sanad Kadu, Amr Sabry ([arXiv:2612.04774](https://arxiv.org/abs/2612.04774), *Keep, Measure, Erase: What a Quantum Loop Does with Its History*) study Keep, Measure, Erase: What a Quantum Loop Does with Its History.

## Our Verified Contribution

1. **Universal Quantum-History Register Conservation proving that partitioning loop-history qubits into kept `qKeep`, measured `qMeas`, and uncomputed/erased `qErase` registers (`qKeep + qMeas + qErase = qTot`) enforces `qKeep + qMeas <= qTot ∧ qTot - (qKeep + qMeas) = qErase` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Quantum Loop Keep-Measure-Erase History-Register Conservation) (Python `0/0/0`, `5f50fb1fd5f7c413`):** exact-Q/integer verification.

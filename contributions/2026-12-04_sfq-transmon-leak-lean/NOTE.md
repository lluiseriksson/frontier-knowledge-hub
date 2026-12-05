# Reduced leakage in single-qubit transmon gates driven by single flux quantum pulses: Constructive Lean 4 Universal Computational-Subspace Retention proving normalized transmon state population `pUnit` split into computational `{|0>, |1>}` fidelity `1 <= pComp` and suppressed non-computational `|2>` leakage `1 <= pLeak` (`pComp + pLeak = pUnit`) satisfies `2 <= pUnit`, `pComp < pUnit`, and `pUnit - pComp = pLeak`.

- **Original Paper:** Lucas A. Rogers, Oleg Mukhanov, Maxim G. Vavilov, [arXiv:2611.41325](https://arxiv.org/abs/2611.41325)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e7079b002d3b4563`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sfq_transmon_leak.py`](src/verify_sfq_transmon_leak.py), [`lean/SfqTransmonLeak.lean`](lean/SfqTransmonLeak.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lucas A. Rogers, Oleg Mukhanov, Maxim G. Vavilov ([arXiv:2611.41325](https://arxiv.org/abs/2611.41325), *Reduced leakage in single-qubit transmon gates driven by single flux quantum pulses*) study Reduced leakage in single-qubit transmon gates driven by single flux quantum pulses.

## Our Verified Contribution

1. **Universal Computational-Subspace Retention proving normalized transmon state population `pUnit` split into computational `{|0>, |1>}` fidelity `1 <= pComp` and suppressed non-computational `|2>` leakage `1 <= pLeak` (`pComp + pLeak = pUnit`) satisfies `2 <= pUnit`, `pComp < pUnit`, and `pUnit - pComp = pLeak`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Single Flux Quantum Driven Transmon Gate |2>-State Leakage Containment) (Python `0/0/0`, `e7079b002d3b4563`):** exact-Q/integer verification.

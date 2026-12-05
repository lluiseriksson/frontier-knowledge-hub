# Sweep #7886 — Reduced leakage in single-qubit transmon gates driven by single flux quantum pulses: Constructive Lean 4 Universal Computational-Subspace Retention proving normalized transmon state population `pUnit` split into computational `{|0>, |1>}` fidelity `1 <= pComp` and suppressed non-computational `|2>` leakage `1 <= pLeak` (`pComp + pLeak = pUnit`) satisfies `2 <= pUnit`, `pComp < pUnit`, and `pUnit - pComp = pLeak`. (`arXiv:2611.41325`)

- **Date (UTC):** 2026-12-05T15:13:18Z
- **Original author(s):** Lucas A. Rogers, Oleg Mukhanov, Maxim G. Vavilov ([arXiv:2611.41325](https://arxiv.org/abs/2611.41325))
- **Contribution:** `contributions/2026-12-04_sfq-transmon-leak-lean` (#7618)
- **Verification:** Python `0/0/0` (`e7079b002d3b4563`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Computational-Subspace Retention proving normalized transmon state population `pUnit` split into computational `{|0>, |1>}` fidelity `1 <= pComp` and suppressed non-computational `|2>` leakage `1 <= pLeak` (`pComp + pLeak = pUnit`) satisfies `2 <= pUnit`, `pComp < pUnit`, and `pUnit - pComp = pLeak`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Single Flux Quantum Driven Transmon Gate |2>-State Leakage Containment) (`0/0/0`):** exact arithmetic audit (`e7079b002d3b4563`).

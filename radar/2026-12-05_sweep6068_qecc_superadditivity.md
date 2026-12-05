# Sweep #6068 — 50-Qubit Constructive Holevo Superadditivity via QECC Syndrome Averaging (`arXiv:2612.06131`, Cycle #438)

- **Date:** 2026-12-05
- **Paper:** *Constructive examples of superadditivity of classical communication via quantum error correcting codes*, `arXiv:2612.06131` (`quant-ph`)
- **Contribution:** [#5892 — `contributions/2026-12-05_qecc_superadditivity/NOTE.md`](../contributions/2026-12-05_qecc_superadditivity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6093` | **Lemma ID:** `LEM-2026-12-05-333315798`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `33d7136695fb5807d0f27bee2c37d6eba208ad4323b72b4e1e2e935e7a934b55`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact Q[i] realification R(T) homomorphism, circuit K-conjugation, and stabilizer code compression J^dag U_i^dag U_j J = R(A_ij) across all 36 error pairs plus Cauchy-Schwarz Hamming-excess lower bound.
Proved with pure rational Taylor envelopes (zero floats) at 50-qubit parameters (r=1/32, k=2^17, c=0.433) that L(c) < 0.11128648, D_b(r||1/k) > 0.22918103, and entropy gap > 5.0415e-8 > 4e-8.
Formalized 20 zero-axiom Lean 4.36.0 theorems covering unitary gate counts, Prop. 1(4) square-root measurement polynomial positivity, Renyi-2 purity sum, concavity extension, and the 50-qubit strict gap margin.

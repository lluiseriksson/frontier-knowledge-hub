# Sweep #19870 — Learning from the classical part of quantum echoes (`arXiv:2612.11329`, Cycle #1863)

- **Date:** 2026-12-08
- **Paper:** *Learning from the classical part of quantum echoes*, `arXiv:2612.11329` (`Quantum Chaos & Spin Representation Theory (quant-ph)`)
- **Contribution:** [#18374 — `contributions/2026-12-08_quantum_echoes_otoc_dimension/NOTE.md`](../contributions/2026-12-08_quantum_echoes_otoc_dimension/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19900` | **Verifier SHA-256:** `2a251bfcb9c3a068294a38e465dc12f3cc8cce2ff1ba62c305939ceee0f818bc`
- **Verification:** **CLEAN PASS** — `python -W error verify_quantum_echoes_otoc_dimension.py` -> `CHECKS=72`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true QuantumEchoesOtocDimension.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact polynomial dimension scaling 2*dim <= k*(k+2), spin-sector idempotent orthogonality Pi^{j'} Pi^{j,l}, singlet/triplet traces, and Chebyshev T_k moments
- Formalized 20 Init-only Lean 4.36.0 theorems for quadratic abelian k-OTOC dimension growth, projector orthogonality, and k-OTOC deficit [0, 2] bounds (ALL_ZERO_BAD)

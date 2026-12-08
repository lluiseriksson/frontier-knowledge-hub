# Learning from the classical part of quantum echoes (`arXiv:2612.11329`)

- **Cycle:** `#1863` | **Contrib:** `#18374` | **Sweep:** `#19870`
- **Opportunity ID:** `OPP-2026-12-08-19900`
- **Domain:** `Quantum Chaos & Spin Representation Theory (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_quantum_echoes_otoc_dimension.py`](./verify_quantum_echoes_otoc_dimension.py) — `CHECKS=72`, `OVERALL: ALL PASS`, `CERT_SHA256=2a251bfcb9c3a068294a38e465dc12f3cc8cce2ff1ba62c305939ceee0f818bc`
- **Lean 4.36.0 Module:** [`lean/QuantumEchoesOtocDimension.lean`](./lean/QuantumEchoesOtocDimension.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Establishes polynomial abelian k-OTOC sector dimension bound dim A_{ab}^{(k)} <= k(k/2+1), spin-cycle projector orthogonality, and Chebyshev k-OTOC moment bounds.

- Verified exact polynomial dimension scaling 2*dim <= k*(k+2), spin-sector idempotent orthogonality Pi^{j'} Pi^{j,l}, singlet/triplet traces, and Chebyshev T_k moments
- Formalized 20 Init-only Lean 4.36.0 theorems for quadratic abelian k-OTOC dimension growth, projector orthogonality, and k-OTOC deficit [0, 2] bounds (ALL_ZERO_BAD)

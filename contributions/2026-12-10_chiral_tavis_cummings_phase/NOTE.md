# Chiral tuning of the Tavis-Cummings model to protect geometric phases against dissipation (`arXiv:2612.15454`)

- **Cycle:** `#3391` | **Contrib:** `#26761` | **Sweep:** `#29852`
- **Opportunity ID:** `OPP-2026-12-10-29757`
- **Domain:** `Quantum Physics (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_chiral_tavis_cummings_phase.py`](./verify_chiral_tavis_cummings_phase.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d47682116007a9136df724a372f6bb6d83f1f1475f6b73e0fe5c72ddbf85d039`
- **Lean 4.36.0 Module:** [`ChiralTavisCummingsPhase.lean`](./ChiralTavisCummingsPhase.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact two-parameter flat-band tuning chi = 2*(k - J), Delta = chi*(2n - N) making all 7 sector on-site energies degenerate (eq:flat1, eq:flat2), chiral parity anticommutation P h P = -h (eq:parity_anticommutation), and physical hopping radicands (eq:hopping).

- Verified 3 exact-Q cavity-QED suites confirming quadratic/linear flat-band degeneracy, 4x4 chiral parity anticommutation, and nonnegative hopping radicands
- Formalized 20 Init-only Lean 4.36.0 theorems including flat_band_energy_cancellation, chiral_parity_bipartite_flip, and kerr_nonlinearity_twice_coupling (ALL_ZERO_BAD)

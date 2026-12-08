# Unpolarized, Helicity, and Transversity TMDPDFs of Proton: Lattice QCD results with Chiral Fermions at Physical Quark Masses (`arXiv:2612.11254`)

- **Cycle:** `#2214` | **Contrib:** `#18880` | **Sweep:** `#20666`
- **Opportunity ID:** `OPP-2026-12-08-20696`
- **Domain:** `Lattice QCD Proton TMDPDF Spin Projectors (hep-lat, hep-ph, nucl-th)`
- **Python Verifier (`-W error`):** [`verify_dirac_projector_tmdpdf_idempotence.py`](./verify_dirac_projector_tmdpdf_idempotence.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=eaa43eada443914ba25771ebf3ab4b0ca229de4c8e66239d76a24ec38a2fd98e`
- **Lean 4.36.0 Module:** [`lean/DiracProjectorTmdpdfIdempotence.lean`](./lean/DiracProjectorTmdpdfIdempotence.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Clifford Dirac spin projector idempotence P_+^2 = P_+, orthogonality P_+ P_- = 0, and trace norm factorization.

- Verified 3 exact-Q Clifford {I, gamma^t} elements confirming projector idempotence, completeness P_+ + P_- = I, and norm multiplicativity
- Formalized 20 Init-only Lean 4.36.0 theorems including dNorm_split_proj, plus_idem_0, and plus_minus_ortho_0 (ALL_ZERO_BAD)

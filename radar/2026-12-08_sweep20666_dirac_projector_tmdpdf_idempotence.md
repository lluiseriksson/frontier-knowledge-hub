# Sweep #20666 — Unpolarized, Helicity, and Transversity TMDPDFs of Proton: Lattice QCD results with Chiral Fermions at Physical Quark Masses (`arXiv:2612.11254`, Cycle #2214)

- **Date:** 2026-12-08
- **Paper:** *Unpolarized, Helicity, and Transversity TMDPDFs of Proton: Lattice QCD results with Chiral Fermions at Physical Quark Masses*, `arXiv:2612.11254` (`Lattice QCD Proton TMDPDF Spin Projectors (hep-lat, hep-ph, nucl-th)`)
- **Contribution:** [#18880 — `contributions/2026-12-08_dirac_projector_tmdpdf_idempotence/NOTE.md`](../contributions/2026-12-08_dirac_projector_tmdpdf_idempotence/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20696` | **Verifier SHA-256:** `eaa43eada443914ba25771ebf3ab4b0ca229de4c8e66239d76a24ec38a2fd98e`
- **Verification:** **CLEAN PASS** — `python -W error verify_dirac_projector_tmdpdf_idempotence.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DiracProjectorTmdpdfIdempotence.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Clifford {I, gamma^t} elements confirming projector idempotence, completeness P_+ + P_- = I, and norm multiplicativity
- Formalized 20 Init-only Lean 4.36.0 theorems including dNorm_split_proj, plus_idem_0, and plus_minus_ortho_0 (ALL_ZERO_BAD)

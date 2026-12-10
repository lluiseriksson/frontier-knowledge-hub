# Hidden Multicritical Scaling and Fast-to-Slow Quench Crossover in Antisymmetric Quantum Phase Transitions (`arXiv:2612.09455`)

- **Cycle:** `#2947` | **Contrib:** `#24092` | **Sweep:** `#26738`
- **Opportunity ID:** `OPP-2026-12-10-26643`
- **Domain:** `Condensed Matter & Statistical Mechanics (cond-mat.stat-mech)`
- **Python Verifier (`-W error`):** [`verify_antisym_multicritical.py`](./verify_antisym_multicritical.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=301dd80a3015acaee6f3802d6fba31403c1b2b0c2fa32f69c18735f1c7468c02`
- **Lean 4.36.0 Module:** [`AntisymQuantumMulticritical.lean`](./AntisymQuantumMulticritical.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies BdG Bloch Hamiltonian H_k = zeta_k I + (h - cos k) sigma_z + sin k sigma_y spectrum eq:single.spectrum, rational Pythagorean circle winding sign separation (h < 1 vs h > 1), and DM cubic dispersion asymmetry eps^DM_k.

- Verified 3 exact-Q suites covering rational stereographic circle BdG determinants, winding parity crossing separation, and DM cubic dispersion shifts
- Formalized 20 Init-only Lean 4.36.0 theorems including circle_rational_param, bdg_radicand_identity, and radicand_lower_bound_sq (ALL_ZERO_BAD)

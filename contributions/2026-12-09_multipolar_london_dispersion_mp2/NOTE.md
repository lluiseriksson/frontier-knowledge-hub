# Short-range multipolar resolution of London dispersion without empirical damping (`arXiv:2612.09914`)

- **Cycle:** `#2778` | **Contrib:** `#22798` | **Sweep:** `#25234`
- **Opportunity ID:** `OPP-2026-12-09-25139`
- **Domain:** `Quantum Chemistry & Intermolecular Forces, Multipolar Dispersion (physics.chem-ph)`
- **Python Verifier (`-W error`):** [`verify_london_dispersion.py`](./verify_london_dispersion.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=fa09e74ec9867a5f33b7b7ce4e1f9f3dd8d3191c4b978532a464a9faac32b932`
- **Lean 4.36.0 Module:** [`lean/LondonDispersionMultipolar.lean`](./lean/LondonDispersionMultipolar.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies traceless Cartesian dipole tensors (T_xx in [6, 37, 78]), positive MP2 spin-pair numerator (E=-22669/29400), and HOMO-LUMO gap floor (9/5).

- Verified 3 exact-Q suites covering traceless dipole-dipole interaction tensors, MP2 symmetrized spin decomposition (E=-22669/29400), and orbital gap >= 9/5
- Formalized 20 Init-only Lean 4.36.0 theorems including mp2PairSum_decomp, orbGap_pos, and quadPoleTrace_zero_of_norm2 (ALL_ZERO_BAD)

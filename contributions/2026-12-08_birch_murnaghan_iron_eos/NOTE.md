# Capturing many-body electronic correlations in the equations of state of iron at Earth's mantle conditions (`arXiv:2612.11562`)

- **Cycle:** `#1991` | **Contrib:** `#18502` | **Sweep:** `#19998`
- **Opportunity ID:** `OPP-2026-12-08-20028`
- **Domain:** `Condensed Matter & Planetary Equations of State (cond-mat.mtrl-sci)`
- **Python Verifier (`-W error`):** [`verify_birch_murnaghan_iron_eos.py`](./verify_birch_murnaghan_iron_eos.py) — `CHECKS=28`, `OVERALL: ALL PASS`, `CERT_SHA256=3a47bb8bd6f9073574ef9643811eebf48127848868bdcb3cb07e7e1ef9e7af6e`
- **Lean 4.36.0 Module:** [`lean/BirchMurnaghanIronEos.lean`](./lean/BirchMurnaghanIronEos.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Certifies 3rd-order Birch-Murnaghan EOS P(V) = -(dF/dV)_T exact differentiation, B_T(V0) = B0, and DFT+gGA double-counting potential Sigma_DC = U(n_d^0 - 1/2).

- Verified 28 exact-Q BM3 finite-strain Helmholtz derivatives, bulk modulus identities, and DFT+gGA linear FLL double-counting slopes
- Formalized 20 Init-only Lean 4.36.0 theorems including bm3_equilibrium_pressure_zero, bm3_pressure_pos_compressed, and doubleCountPot2_half_filling (ALL_ZERO_BAD)

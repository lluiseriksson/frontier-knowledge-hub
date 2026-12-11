# Antiphase symmetry and information limits of Floquet Majorana conductance sums in quantum-dot chains (`arXiv:2612.17259`)

- **Cycle:** `#3517` | **Contrib:** `#27272` | **Sweep:** `#30423`
- **Opportunity ID:** `OPP-2026-12-11-30328`
- **Domain:** `Mesoscale and Nanoscale Physics (cond-mat.mes-hall); Superconductivity (cond-mat.supr-con)`
- **Python Verifier (`-W error`):** [`verify_floquet_majorana_antiphase_limits.py`](./verify_floquet_majorana_antiphase_limits.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b99e34f21c6c77a24e026d28c2c6f8b5e6cfcf522dbe05d92ced9f2a26a46e66`
- **Lean 4.36.0 Module:** [`FloquetMajoranaAntiphaseLimits.lean`](./FloquetMajoranaAntiphaseLimits.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies antiphase Floquet Kitaev-chain BdG bond block tr(B_j)=0 & det(B_j) = gamma_S^2 - t_c^2 (eq:bond-bdg-block), time-glide antiphase site alternation, topological sectors (nu_0, nu_pi) = (-1, 0), and bounded normalized sideband distance D_{G,g} <= 1.

- Verified 3 exact-Q Floquet-Majorana suites confirming BdG trace/determinant phase boundary, antiphase drive cancellation, and sideband L1/L2 normalization
- Formalized 20 Init-only Lean 4.36.0 theorems including bdg_block_det_diff_squares, antiphase_adjacent_cancel, and symmetric_bias_voltage_double (ALL_ZERO_BAD)

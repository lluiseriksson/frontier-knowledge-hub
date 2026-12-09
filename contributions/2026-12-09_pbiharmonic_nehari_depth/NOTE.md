# Finite-time blow-up for a dissipative p-biharmonic wave equation with logarithmic nonlinearity at arbitrary positive initial energy (`arXiv:2612.10850`)

- **Cycle:** `#2390` | **Contrib:** `#20516` | **Sweep:** `#22622`
- **Opportunity ID:** `OPP-2026-12-09-22212`
- **Domain:** `Dissipative p-Biharmonic Wave Equation & Nehari Depth (math.AP)`
- **Python Verifier (`-W error`):** [`verify_pbiharmonic_nehari_depth.py`](./verify_pbiharmonic_nehari_depth.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=8d8730f50a27a55ee682e4c539f1414a6a009f8fe0a82ff260ad4e016286975b`
- **Lean 4.36.0 Module:** [`lean/PbiharmonicNehariDepth.lean`](./lean/PbiharmonicNehariDepth.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Nehari potential coercive depth decomposition J(u) >= ((q-p)/(p*q))||Delta u||_p^p + ||u||_q^q/q^2 and high-energy blow-up criterion.

- Verified 3 exact-Q Nehari depth decomposition, arbitrary-positive-energy blow-up gap, and Sobolev exponent window checks
- Formalized 20 Init-only Lean 4.36.0 theorems including coerciveDepth_nonneg, nehariScaled_ge_coercive, and blowupInitGap_pos_of_lt (ALL_ZERO_BAD)

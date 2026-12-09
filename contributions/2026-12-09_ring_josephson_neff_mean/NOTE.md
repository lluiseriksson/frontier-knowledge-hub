# Disentangling geometric contributions to critical current oscillations in ring-shaped Josephson junction arrays (`arXiv:2612.10985`)

- **Cycle:** `#2333` | **Contrib:** `#19679` | **Sweep:** `#21675`
- **Opportunity ID:** `OPP-2026-12-09-21705`
- **Domain:** `Josephson Ring Arrays & Harmonic Periodicity (cond-mat.supr-con)`
- **Python Verifier (`-W error`):** [`verify_ring_josephson_neff_mean.py`](./verify_ring_josephson_neff_mean.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a875fbc5fd9fef7e25ab6f55c32e61a651eddd045fbb8da365bdb346340e221f`
- **Lean 4.36.0 Module:** [`lean/RingJosephsonNeffMean.lean`](./lean/RingJosephsonNeffMean.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Josephson ring effective count harmonic mean N_eff^2 in [min(N1^2, N2^2), max(N1^2, N2^2)] and SQUID Kirchhoff bound |I| <= 2*I_c.

- Verified 3 exact-Q ring Josephson array periods confirming generalized harmonic mean squeezing and Kirchhoff sum bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including neff_between_squares, neff_harm_le_geom, and squidCur_le_two_ic (ALL_ZERO_BAD)

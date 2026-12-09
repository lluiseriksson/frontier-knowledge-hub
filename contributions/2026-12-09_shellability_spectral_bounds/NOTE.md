# Shellability and the feasibility of local spectral bounds (`arXiv:2612.10112`)

- **Cycle:** `#2691` | **Contrib:** `#22296` | **Sweep:** `#24702`
- **Opportunity ID:** `OPP-2026-12-09-24607`
- **Domain:** `Combinatorics, Simplicial Complexes & Local Spectral Walks (math.CO)`
- **Python Verifier (`-W error`):** [`verify_shellability_spectral_bounds.py`](./verify_shellability_spectral_bounds.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a19a5d77ae5093087623b4e7417e28408457e424387f706b6e2a84406fb7f21f`
- **Lean 4.36.0 Module:** [`lean/ShellabilitySpectralBounds.lean`](./lean/ShellabilitySpectralBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 3-edge link eigenvalue lambda_2^2 = a/(a+b) * c/(b+c), 3-cell quadratic discriminant, and weighted link Rayleigh quotient 1 - lambda_2.

- Verified 3 exact-Q 3-edge link spectral eigenvalue identities, 3-cell discriminants, and K_3 walk Rayleigh spectral gap 3/2
- Formalized 20 Init-only Lean 4.36.0 theorems including three_edge_lt_one, three_cell_disc_pos, and rayleigh_shift_invariant (ALL_ZERO_BAD)

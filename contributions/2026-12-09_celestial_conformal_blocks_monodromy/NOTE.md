# Celestial conformal blocks of massless scalars II: nontrivial monodromy and spin (`arXiv:2612.09877`)

- **Cycle:** `#2798` | **Contrib:** `#23188` | **Sweep:** `#25699`
- **Opportunity ID:** `OPP-2026-12-09-25604`
- **Domain:** `Conformal Field Theory & Special Functions, Celestial Blocks (hep-th)`
- **Python Verifier (`-W error`):** [`verify_celestial_blocks.py`](./verify_celestial_blocks.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=99757d83b1357fa4a3ef272416faad0f1911f87a27d7231c7d4c1b5171728bd8`
- **Lean 4.36.0 Module:** [`lean/CelestialConformalBlocks.lean`](./lean/CelestialConformalBlocks.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 6-element S_3 anharmonic crossing orbit (j-invariant 6859/900), Chu-Vandermonde 2F1 identities ([7/10, 11/20, 11/24]), and channel balance.

- Verified 3 exact-Q suites covering S_3 anharmonic orbit invariant 6859/900, Chu-Vandermonde 2F1(-n,b;c;1) identities, and I_s+I_t+I_u channel balance
- Formalized 20 Init-only Lean 4.36.0 theorems including crossFlip_involutive, anharmNum_crossFlip_inv, and poch2_chu2_identity (ALL_ZERO_BAD)

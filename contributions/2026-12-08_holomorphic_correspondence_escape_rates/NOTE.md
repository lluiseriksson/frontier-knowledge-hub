# Dynamics of Holomorphic Correspondences with Holes (`arXiv:2612.10956`)

- **Cycle:** `#1933` | **Contrib:** `#18444` | **Sweep:** `#19940`
- **Opportunity ID:** `OPP-2026-12-08-19970`
- **Domain:** `Complex Dynamics & Holomorphic Correspondences (math.DS)`
- **Python Verifier (`-W error`):** [`verify_holomorphic_correspondence_escape_rates.py`](./verify_holomorphic_correspondence_escape_rates.py) — `CHECKS=45`, `OVERALL: ALL PASS`, `CERT_SHA256=29aab85b819b2fea6ed32f7b2095e341e05c6e46e342d0abcec2766b7ece8072`
- **Lean 4.36.0 Module:** [`lean/HolomorphicCorrespondenceEscapeRates.lean`](./lean/HolomorphicCorrespondenceEscapeRates.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves nested survivor set invariance W_n(H), monotonicity of escape rates rho(H_1) <= rho(H_2), and exact dyadic Dinh-Sibony annulus measures (j-i)/2^q.

- Verified 45 exact-Q set-dynamics survivor chains, union-vs-inductive equivalence, and exact dyadic log-annulus partitions on J_{G_{(2,2)}}
- Formalized 20 Init-only Lean 4.36.0 theorems for dyadic_annulus_additivity, survivorInit_anti_mono, and escape power inequalities (ALL_ZERO_BAD)

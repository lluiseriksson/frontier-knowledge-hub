# On p-th Order Vanishing Peirce Polynomials (`arXiv:2612.11387`)

- **Cycle:** `#1837` | **Contrib:** `#18348` | **Sweep:** `#19844`
- **Opportunity ID:** `OPP-2026-12-08-19874`
- **Domain:** `Nonassociative Algebra & PI Theory (math.AC, math.RA)`
- **Python Verifier (`-W error`):** [`verify_vanishing_peirce_polynomials.py`](./verify_vanishing_peirce_polynomials.py) — `CHECKS=8`, `OVERALL: ALL PASS`, `CERT_SHA256=bc49d82a64cc87a5f2f07e25e746c356a96b2a18af8dd45041e0fe0b0cb9ce43`
- **Lean 4.36.0 Module:** [`lean/VanishingPeircePolynomials.lean`](./lean/VanishingPeircePolynomials.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves zero-sum scalar laws sum alpha_k = 0 for homogeneous algebra identities and p-th order linearization operators L_{x_i}^p(f) dropping degree by p.

- Verified exact multi-variable linearizations f -> L_{x_1}^p(f) dropping deg(x_1) -> deg(x_1) - p while fixing other degrees and preserving fresh-variable linearity
- Formalized 20 Init-only Lean 4.36.0 theorems for linearization degree-drop recurrence, scalar-invariant zero sums, and variable count monotonicity (ALL_ZERO_BAD)

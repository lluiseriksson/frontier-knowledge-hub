# Sweep #19844 — On p-th Order Vanishing Peirce Polynomials (`arXiv:2612.11387`, Cycle #1837)

- **Date:** 2026-12-08
- **Paper:** *On p-th Order Vanishing Peirce Polynomials*, `arXiv:2612.11387` (`Nonassociative Algebra & PI Theory (math.AC, math.RA)`)
- **Contribution:** [#18348 — `contributions/2026-12-08_vanishing_peirce_polynomials/NOTE.md`](../contributions/2026-12-08_vanishing_peirce_polynomials/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19874` | **Verifier SHA-256:** `bc49d82a64cc87a5f2f07e25e746c356a96b2a18af8dd45041e0fe0b0cb9ce43`
- **Verification:** **CLEAN PASS** — `python -W error verify_vanishing_peirce_polynomials.py` -> `CHECKS=8`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true VanishingPeircePolynomials.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact multi-variable linearizations f -> L_{x_1}^p(f) dropping deg(x_1) -> deg(x_1) - p while fixing other degrees and preserving fresh-variable linearity
- Formalized 20 Init-only Lean 4.36.0 theorems for linearization degree-drop recurrence, scalar-invariant zero sums, and variable count monotonicity (ALL_ZERO_BAD)

# Sweep #11906 — Localisation Theorem for Connective K-Theory of Exact Infinity-Categories (`arXiv:2510.07170`, Cycle #1019)

- **Date:** 2026-12-06
- **Paper:** *Localisation theorems for the connective K-theory of exact categories*, `arXiv:2510.07170` (`Algebraic K-Theory, Exact Infinity-Categories & Localisation Theorems`)
- **Contribution:** [#11175 — `contributions/2026-12-06_winges_localisation_exact_k_theory/NOTE.md`](../contributions/2026-12-06_winges_localisation_exact_k_theory/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11936` | **Lemma ID:** `LEM-2026-12-06-333316378`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_winges_localisation_exact_k_theory.py`, `-W error`, 108 checks: exact Segal-Waldhausen S_dot simplicial face identities & strongly left filtering fg Z-module checks) + Lean 4.36.0 (`WingesLocalisationExactKTheory.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `7702a2bd7da6faef2bf63beaee915b96aa5a7666d20cac166b174e5aa1e9fc2d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Unified Exact Infinity-Category Localisation: generalizes Quillen's abelian and Schlichting's s-filtering localisation theorems via strongly left filtering subcategories.
- Waldhausen Generic Cofibre & Heart Applications: derives Verdier localisation and Barwick's theorem of the heart as direct corollaries.

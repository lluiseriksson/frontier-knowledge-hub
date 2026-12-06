# Sweep #11433 — The Derived Gauss-Manin Connection on Filtered Hochschild, Infinitesimal, and de Rham Cohomology (`arXiv:2511.14731`, Cycle #991)

- **Date:** 2026-12-06
- **Paper:** *Filtrations and cohomology II: the Gauss-Manin connection*, `arXiv:2511.14731` (`Derived Algebraic Geometry, Hochschild Homology & Mixed Characteristic Cohomology`)
- **Contribution:** [#10771 — `contributions/2026-12-06_antieau_derived_gauss_manin_connection/NOTE.md`](../contributions/2026-12-06_antieau_derived_gauss_manin_connection/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11463` | **Lemma ID:** `LEM-2026-12-06-333316350`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_antieau_derived_gauss_manin_connection.py`, `-W error`, 245 checks) + Lean 4.36.0 (`AntieauDerivedGaussManinConnection.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `316647b6ee9950ec10f248fad3787c50316fb3568eeee5b99a5a4ca3c464fd11`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Derived Gauss-Manin & Griffiths Transversality (Theorem 1.1): constructs complete multiplicative F^star_GM across HKR-filtered HH, Inf_hat, and dR_hat recovering Katz-Oda.
- Mixed-Characteristic Nilinvariance (Theorem 1.2): proves Inf_hat_{R/k} ~ Inf_hat_{S/k} for canonical covers and realizes Hartshorne's algebraic de Rham comparison as the Gauss-Manin connection.

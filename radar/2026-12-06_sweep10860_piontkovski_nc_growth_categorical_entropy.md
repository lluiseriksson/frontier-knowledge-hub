# Sweep #10860 — Serre-Twist Categorical Entropy h_t(S) = h(A) & Polynomial Entropy h^pol_t(S) = GKdim(A) - 1 (`arXiv:2604.13373`, Cycle #863)

- **Date:** 2026-12-06
- **Paper:** *Growth in noncommutative algebras and entropy in derived categories*, `arXiv:2604.13373` (`Noncommutative Algebraic Geometry, Categorical Entropy & Gelfand-Kirillov Dimension`)
- **Contribution:** [#10311 — `contributions/2026-12-06_piontkovski_nc_growth_categorical_entropy/NOTE.md`](../contributions/2026-12-06_piontkovski_nc_growth_categorical_entropy/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10890` | **Lemma ID:** `LEM-2026-12-06-333316222`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_piontkovski_nc_growth_categorical_entropy.py`, `-W error`, 118 exact AS-regular-GKdim/quiver-entropy/monomial-cycle checks, sha256 `5d5affe13b0b89ad4419af85bc30af473ed32a4039795fdea85699a7295b18f6`) + Lean 4.36.0 (`PiontkovskiNcGrowthCategoricalEntropy.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `5d5affe13b0b89ad4419af85bc30af473ed32a4039795fdea85699a7295b18f6`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Derived categorical entropy theorem (Theorem th: intro: AS-reg): h_t(S) = h(A) on D^b(qgr(A)) for graded coherent connected regular algebras.
- Artin-Schelter polynomial entropy: h_t^{pol}(S) = GKdim(A) - 1 agrees with smooth projective varieties, extending to preprojective algebras Pi_k Q.
- Monomial separation: finitely presented monomial algebras of polynomial growth satisfy h_t^{pol}(S) = 0 despite positive GKdim.

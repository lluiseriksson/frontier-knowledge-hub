# Sweep #10911 — Splitting Principle, Genuine Lambda-Ring Structure & Equivariant Adams Operations in Differential K-Theory (`arXiv:2602.03450`, Cycle #914)

- **Date:** 2026-12-06
- **Paper:** *lambda-ring structure in differential K-theory*, `arXiv:2602.03450` (`Differential K-Theory, Lambda-Rings & Equivariant Adams Operations`)
- **Contribution:** [#10362 — `contributions/2026-12-06_liu_ma_differential_k_lambda_ring/NOTE.md`](../contributions/2026-12-06_liu_ma_differential_k_lambda_ring/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10941` | **Lemma ID:** `LEM-2026-12-06-333316273`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_liu_ma_differential_k_lambda_ring.py`, `-W error`, 39 exact multivariate lambda-ring multiplication, Newton-Girard, and Adams composition checks, sha256 `1a19cbba925c65401dfc28ee3a61c01930017408a7247159776b322af81e4b59`) + Lean 4.36.0 (`LiuMaDifferentialKLambdaRing.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `1a19cbba925c65401dfc28ee3a61c01930017408a7247159776b322af81e4b59`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Differential splitting principle & genuine lambda-ring (Theorems prop:2.2, thm:1.09): resolves torsion obstacles to upgrade the Liu-Ma pre-lambda-structure on differential K^0 to a full lambda-ring.
- Explicit Bunke Adams operations & G-equivariance (Sections 4-5): constructs explicit Adams operations via lambda-polynomials and extends both theorems to compact Lie groups.

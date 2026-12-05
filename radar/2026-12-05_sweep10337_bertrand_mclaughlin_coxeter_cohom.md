# Sweep #10337 — Period-6 Polynomiality of Coxeter Cohomology Euler Characteristics for S_n Irreps (`arXiv:2608.11214`, Cycle #785)

- **Date:** 2026-12-05
- **Paper:** *On the Coxeter Cohomology of Irreducible Representations of Symmetric Groups*, `arXiv:2608.11214` (`Hochschild Homology, Symmetric Group Representations & Coxeter Cohomology`)
- **Contribution:** [#9875 — `contributions/2026-12-05_bertrand_mclaughlin_coxeter_cohom/NOTE.md`](../contributions/2026-12-05_bertrand_mclaughlin_coxeter_cohom/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10367` | **Lemma ID:** `LEM-2026-12-05-333316144`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_bertrand_mclaughlin_coxeter_cohom.py`, `-W error`, 117 exact Young-hook-length/Frobenius/Schur-Weyl checks, sha256 `6ef62300130fac76d0591c133a1359d2c011556f0f4cf0a227b4ee21cb1d1f9f`) + Lean 4.36.0 (`BertrandMclaughlinCoxeterCohom.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `6ef62300130fac76d0591c133a1359d2c011556f0f4cf0a227b4ee21cb1d1f9f`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Arbitrary-depth Coxeter polynomiality: extends Bertrand's 2-row mod-3 formula to arbitrary Young diagram row counts (d >= 3) via period-6 polynomials.
- Sharp degree bound: bounds every periodic polynomial p_r(n) by tail weight n - lambda_1 = sum_{i >= 2} lambda_i.
- Truncated polynomial Hochschild homology: targets direct Euler characteristic assembly of HH_*(C[x_1,...,x_d]/(x)^3).

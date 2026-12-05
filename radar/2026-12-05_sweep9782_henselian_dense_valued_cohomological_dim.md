# Sweep #9782 — Kato Filtration & Cohomological Dimension of Henselian Dense Valued Fields (`arXiv:2610.37961`, Cycle #675)

- **Date:** 2026-12-05
- **Paper:** *On the cohomological dimension of Henselian valued fields*, `arXiv:2610.37961` (`Valuation Theory & Galois Cohomology / Arithmetic Geometry`)
- **Contribution:** [#9398 — `contributions/2026-12-05_henselian_dense_valued_cohomological_dim/NOTE.md`](../contributions/2026-12-05_henselian_dense_valued_cohomological_dim/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9812` | **Lemma ID:** `LEM-2026-12-05-333316034`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_henselian_dense_valued_cohomological_dim.py`, `-W error`, 2109 exact Vandermonde/ramification/p-dim checks, sha256 `83115b27c7d224e3dee7c51048c918116a0e3a4b4585a44d379bdedba4649199`) + Lean 4.36.0 (`HenselianDenseValuedCohomologicalDim.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `83115b27c7d224e3dee7c51048c918116a0e3a4b4585a44d379bdedba4649199`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Non-discrete Kato theorem without Cohen rings (`Theorem isom Kato`): uses density of `Gamma` in `R` to pick `gamma_infty in p*Gamma` strictly below `e = p*v(p)/(p-1)` as the duality pairing target, replacing Kato's Cohen-ring reduction on non-Noetherian valuation rings via Suslin-Joukhovitski norm varieties.
Transfinite pseudo-Cauchy limit theorem (`Theorem th invisible terms`): rules out limit-escaping classes `a in cap_{gamma < gamma_infty} u_q^gamma(K) \ u_q^{gamma_infty}(K)` whenever `(K, v)` is Kaplansky maximally complete.
Exact Kato `p`-dimension equality (`Theorem thm cd`): proves `dim_p(K) >= dim_{F_p}(Gamma / p*Gamma) + dim_p(k)` in general and equality under maximal completeness (including perfectoid `p`-divisible fields where `Gamma / p*Gamma = 0`).
Sharp counterexample (`Remark cyclotomic`): confirms maximality is indispensable via `Q_p(mu_{p^infty})`, which has `dim_{F_p}(Gamma / p*Gamma) = dim_p(k) = 0` yet `dim_p(K) = 1`.

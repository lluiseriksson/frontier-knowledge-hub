# Sweep #11413 — Associative Log Rings via Log Crossed Modules, Enveloping Algebras & Log Hochschild H^2 (`arXiv:2611.23064`, Cycle #971)

- **Date:** 2026-12-06
- **Paper:** *Associative log rings and their bimodules*, `arXiv:2611.23064` (`Logarithmic Geometry, Noncommutative Algebra & Hochschild Cohomology`)
- **Contribution:** [#10751 — `contributions/2026-12-06_van_der_horst_lundemo_associative_log_rings/NOTE.md`](../contributions/2026-12-06_van_der_horst_lundemo_associative_log_rings/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11443` | **Lemma ID:** `LEM-2026-12-06-333316330`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_van_der_horst_lundemo_associative_log_rings.py`, `-W error`, 208 exact permutation & Ad(M_2(Z/pZ)) log crossed module, equivariance & Peiffer checks, sha256 `a50b55e97ff9002b63f0a7f7c358fb4e17ec9dee181bdd3162009b21e0796af8`) + Lean 4.36.0 (`VanDerHorstLundemoAssociativeLogRings.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `a50b55e97ff9002b63f0a7f7c358fb4e17ec9dee181bdd3162009b21e0796af8`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Log Crossed Modules & Peiffer Control (Definition 1.2): generalizes pre-log rings to non-commutative rings via crossed monoids phi : M -> G, covering Ad(A) -> Aut(A) and log differential operators.
- Quillen Abelianization & Log Hochschild H^2 (Theorems 1.3-1.5): proves Ab(Log^{ex}_{/(A,M)}) depends on (M, phi) via (A,M)^e and classifies exact square-zero extensions via Ext^2_{(A,M)^e}(A, J).

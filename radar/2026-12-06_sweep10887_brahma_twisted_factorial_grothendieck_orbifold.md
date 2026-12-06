# Sweep #10887 — Twisted Factorial Grothendieck Basis & Equivariant K-Theory Structure Constants for Weighted Grassmannians (`arXiv:2604.07352`, Cycle #890)

- **Date:** 2026-12-06
- **Paper:** *Twisted factorial Grothendieck polynomials and equivariant K-theory of weighted Grassmann orbifolds*, `arXiv:2604.07352` (`Equivariant Orbifold K-Theory, Twisted Grothendieck Polynomials & Schubert Calculus`)
- **Contribution:** [#10338 — `contributions/2026-12-06_brahma_twisted_factorial_grothendieck_orbifold/NOTE.md`](../contributions/2026-12-06_brahma_twisted_factorial_grothendieck_orbifold/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10917` | **Lemma ID:** `LEM-2026-12-06-333316249`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_brahma_twisted_factorial_grothendieck_orbifold.py`, `-W error`, 575 exact Schubert-rectangle P(d,n) duality and K-theory formal group law checks, sha256 `f1ca89c0504a4d07f73ef17c994226f4826f5fa5779729befd5786f0b2e5dfe4`) + Lean 4.36.0 (`BrahmaTwistedFactorialGrothendieckOrbifold.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `f1ca89c0504a4d07f73ef17c994226f4826f5fa5779729befd5786f0b2e5dfe4`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Surjective Schubert basis homomorphism (Theorem A / thm_alg_mor): maps twisted factorial Grothendieck polynomials G_lambda^c to Schubert classes c S_lambda for lambda in P(d,n).
- Torus fixed-point localization (Theorem B / cor_alg_mor): gives closed formulas for restricting weighted Schubert classes to fixed points.
- Weighted Chevalley rule & structure constants: computes Schubert multiplication structure constants over both T_c-equivariant and ordinary integer K-theory.

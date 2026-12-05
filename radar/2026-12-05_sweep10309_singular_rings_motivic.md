# Sweep #10309 — Integral Motivic Cohomology of Finite Chain Rings & Truncated Polynomials (`arXiv:2608.05220`, Cycle #757)

- **Date:** 2026-12-05
- **Paper:** *On the motivic cohomology of some singular rings*, `arXiv:2608.05220` (`Non-A^1-Invariant Motivic Cohomology & K-Theory of Singular Rings`)
- **Contribution:** [#9847 — `contributions/2026-12-05_singular_rings_motivic/NOTE.md`](../contributions/2026-12-05_singular_rings_motivic/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10339` | **Lemma ID:** `LEM-2026-12-05-333316116`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_singular_rings_motivic.py`, `-W error`, 232 exact finite-chain-syn/Euler-de-Rham/Quillen-shift checks, sha256 `317ef6ab99489216071f564b232345e988a70692b9fc739701bc39bc41f9ed44`) + Lean 4.36.0 (`SingularRingsMotivic.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `317ef6ab99489216071f564b232345e988a70692b9fc739701bc39bc41f9ed44`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Finite chain rings (`Lemma lemmafinitechainringsdecomposition`): isolates syntomic vs prime-to-p motivic pieces recovering Antieau-Krause-Nikolaus v_1-nilpotence bounds.
- Truncated polynomials (`Theorem theoremtruncatedpolynomialmain`): upgrades Soule-Staffeldt's relative K_n(R[x]/(x^e), (x); Q) calculation via derived de Rham cohomology.
- Five-family survey: unifies chain rings, truncated polynomials, semiperfect algebras, henselian valuation rings, and C*-algebras C(X; C).

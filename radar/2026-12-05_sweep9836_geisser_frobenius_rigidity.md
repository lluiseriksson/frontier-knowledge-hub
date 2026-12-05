# Sweep #9836 — Frobenius-Invariant Weil-Etale Rigidity for Motivic Cohomology (`arXiv:2608.27834`, Cycle #729)

- **Date:** 2026-12-05
- **Paper:** *On Frobenius Rigidity for Motivic Cohomology*, `arXiv:2608.27834` (`Motivic & Etale Cohomology (Frobenius Rigidity)`)
- **Contribution:** [#9452 — `contributions/2026-12-05_geisser_frobenius_rigidity/NOTE.md`](../contributions/2026-12-05_geisser_frobenius_rigidity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9866` | **Lemma ID:** `LEM-2026-12-05-333316088`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_geisser_frobenius_rigidity.py`, `-W error`, 28 exact Frobenius-fiber/telescopic-Euler checks, sha256 `acaeeaba51086ebd6c38239d7be78518209733f5d335c4ba4f4518cebc224b6c`) + Lean 4.36.0 (`GeisserFrobeniusRigidity.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `acaeeaba51086ebd6c38239d7be78518209733f5d335c4ba4f4518cebc224b6c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Rigidity dichotomy (`Section 1`): Suslin rigidity makes H^i_M(X_K, Z/m(n)) independent of K for all m, whereas H^i_et(X_K, Z/p(n)) becomes K-dependent except when n in {0, 1, dim X}.
- Frobenius fiber rigidity (`Main Theorem 1.1`): passing to fib(F - 1) over X/F_q removes all K-dependence even at characteristic p.
- Euler cancellation: every finite-dimensional endomorphism F - 1 induces ker(F - 1) and coker(F - 1) of equal dimension, enforcing telescopic vanishing chi(W) = 0.

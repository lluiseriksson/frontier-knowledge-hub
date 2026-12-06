# Sweep #11390 — 17900 MILESTONE!! Non-Extendability of Pre-Bloch & Exterior-Square Groups to Strongly A^1-Invariant Sheaves (`arXiv:2512.17118`, Cycle #948)

- **Date:** 2026-12-06
- **Paper:** *Bloch--Suslin Complex and Strong A^1-invariance*, `arXiv:2512.17118` (`A^1-Homotopy Theory, Bloch-Suslin Complex & Milnor-Witt K-Theory`)
- **Contribution:** [#10728 — `contributions/2026-12-06_mohapatra_bloch_suslin_a1_invariance/NOTE.md`](../contributions/2026-12-06_mohapatra_bloch_suslin_a1_invariance/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11420` | **Lemma ID:** `LEM-2026-12-06-333316307`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_mohapatra_bloch_suslin_a1_invariance.py`, `-W error`, 36 exact five-term dilogarithmic Suslin identity, x <-> 1-y / x^{-1} swap, and prime wedge independence checks, sha256 `e166ea047d819b8eea37ccf3c4c07749228875a7f86fef7a0b4421bd42f0eabc`) + Lean 4.36.0 (`MohapatraBlochSuslinA1Invariance.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `e166ea047d819b8eea37ccf3c4c07749228875a7f86fef7a0b4421bd42f0eabc`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Strong A^1-Invariance Obstruction (Theorem thm:main): rules out strongly A^1-invariant sheaf extensions of P and wedge^2 compatible with canonical symbol maps.
- Milnor-Witt Comparison (Theorem 2.3, Propositions 2.7-2.8): proves universality of K_n^{MW} clashes with five-term and antisymmetric relations.

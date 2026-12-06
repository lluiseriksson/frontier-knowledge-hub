# Sweep #10864 — Improved Injective Stability (d+1, d, d-1) for Relative K_1Sp(R, I) & Relative Vorst Theorem (`arXiv:2604.09476`, Cycle #867)

- **Date:** 2026-12-06
- **Paper:** *Improved injective stability for relative K_1Sp-groups*, `arXiv:2604.09476` (`Relative Symplectic K-Theory, Vaserstein Injective Stability & Karoubi Periodicity`)
- **Contribution:** [#10315 — `contributions/2026-12-06_banerjee_chakraborty_relative_k1sp_stability/NOTE.md`](../contributions/2026-12-06_banerjee_chakraborty_relative_k1sp_stability/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10894` | **Lemma ID:** `LEM-2026-12-06-333316226`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_banerjee_chakraborty_relative_k1sp_stability.py`, `-W error`, 56 exact relative symplectic matrix/transvection/excision and bound checks, sha256 `1b6ed31779e6c6be916f8044757040de0d006a651fee456ac9e2d0b0072257e4`) + Lean 4.36.0 (`BanerjeeChakrabortyRelativeK1spStability.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `1b6ed31779e6c6be916f8044757040de0d006a651fee456ac9e2d0b0072257e4`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Improved relative K_1Sp stability (Theorem mt): sharpens injective stability of K_1Sp(R, I) and K_1Sp(R[T^{+-1}], I[T^{+-1}]) to d+1, d, and d-1 under arithmetic hypotheses.
- Relative Vorst & Karoubi periodicity (Theorem rvthorem): establishes S(n, R[X], I[X]) = E(n, R[X], I[X]) for n >= 3 (linear) and n >= 6 (symplectic) and introduces W_E(R, I).
- Symplectic completion & 4-folds (Theorem sc): proves Um_{d+1}(R, I) = e_1 Sp_phi(R, I) and criteria for freeness of stably free modules on smooth real 4-folds with X(R) = empty.

# Sweep #11392 — Obstruction to Positive Scalar Curvature & Ricci-Flatness on Spin Surgeries Under Rational Strong Novikov (`arXiv:2512.16535`, Cycle #950)

- **Date:** 2026-12-06
- **Paper:** *Non-negative scalar curvature on spin surgeries and Novikov conjecture*, `arXiv:2512.16535` (`Scalar Curvature, Higher Index Theory & Novikov Conjecture`)
- **Contribution:** [#10730 — `contributions/2026-12-06_wang_spin_surgeries_novikov_scalar_curvature/NOTE.md`](../contributions/2026-12-06_wang_spin_surgeries_novikov_scalar_curvature/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11422` | **Lemma ID:** `LEM-2026-12-06-333316309`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_wang_spin_surgeries_novikov_scalar_curvature.py`, `-W error`, 625 exact non-commuting 4x4 K_0 higher-index projection P = W e_11 W^{-1} idempotence P^2=P checks, sha256 `a36519fcdaa2318c29af58bb2603d3d850d41013a194e9e35f7303b81a9351ce`) + Lean 4.36.0 (`WangSpinSurgeriesNovikovScalarCurvature.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `a36519fcdaa2318c29af58bb2603d3d850d41013a194e9e35f7303b81a9351ce`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Connected Sum & Punctured Obstruction (Theorem thm:connectedSum, Corollary coro:remove): rules out complete PSC and forces Ricci-flatness on M # N and M \ Omega without bounded geometry.
- Spin Surgery Index Transfer (Theorem thm:main): uses Xie-Yu relative higher index theory in K_*(C^*_r(pi_1(M))) when pi_1(Omega) -> pi_1(M) is trivial.

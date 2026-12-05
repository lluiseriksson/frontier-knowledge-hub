# Sweep #9306 — Gersten Injectivity with Invertible Z/N Coefficients & Continuous l-adic Derived-Limit Failure (`arXiv:2611.36727`, Cycle #653)

- **Date:** 2026-12-05
- **Paper:** *Gersten injectivity with invertible finite coefficients*, `arXiv:2611.36727` (`Algebraic K-Theory & Etale Cohomology / Mixed-Characteristic Local Rings`)
- **Contribution:** [#8972 — `contributions/2026-12-05_gersten_injectivity_invertible_coeffs/NOTE.md`](../contributions/2026-12-05_gersten_injectivity_invertible_coeffs/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9336` | **Lemma ID:** `LEM-2026-12-05-333316012`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_gersten_injectivity_invertible_coeffs.py`, `-W error`, 345 exact CRT/Postnikov/transfer checks, sha256 `69e59661c87d33d566743c927e17ca6f872ba3806b0331dfa917237ba0fb89c3`) + Lean 4.36.0 (`GerstenInjectivityInvertibleCoeffs.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `69e59661c87d33d566743c927e17ca6f872ba3806b0331dfa917237ba0fb89c3`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Mixed-characteristic finite Gersten injectivity (`thm:gersten-injectivity`): `K_n(R; Z/N) -> K_n(F; Z/N)` is injective for every noetherian regular local ring `R` (`N >= 2` in `R^*`) and all `n in Z`, forcing `ker(K_n(R) -> K_n(F)) subset N K_n(R)` without smoothness hypotheses.
Filtered slice-etale Postnikov isomorphism (`eq:intro-comparison`, `eq:intro-graded`): `K_n^{cn}(A; Z/N) ~ pi_n RGamma_et(A, tau_{<= 2n} K^{et}_{A,N})` via `Fil_{lis}^j` whose grade-`j` cofiber has homotopy strictly below `j <= n` (`2j - q <= j - 1 < n`).
Double-Sylow prime-to-`ell` multisection transfer (`thm:generic-path-return`): reducing Galois data to `ell`-Sylow `G_ell` and lifting to `H -> G_ell` compactifies the lifting stack of relative dimension `|H|^2` and produces a regular finite locally free cover `T -> R` of rank `r` coprime to `ell` (`tr * res = r` invertible mod `ell^nu`).
Derived-limit continuous failure (`eq:intro-continuous-kernel`): for every prime `ell`, an excellent DVR `R supset Q` with `trdeg_Q(F) = 2` exhibits a nontrivial `R^1 lim` kernel `Z_ell` in `H^2_cont(R, Z_ell(j))` for all `j != 1` (and `0` for `j = 1`), despite finite-level injectivity.

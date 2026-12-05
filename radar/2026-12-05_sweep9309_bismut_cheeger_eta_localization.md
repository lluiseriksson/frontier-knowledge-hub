# Sweep #9309 — Torus-Equivariant Bismut-Cheeger Eta-Form Localization & Differential K-Theory (`arXiv:2611.39671`, Cycle #656)

- **Date:** 2026-12-05
- **Paper:** *Localization formula for Bismut-Cheeger eta-forms*, `arXiv:2611.39671` (`Global Analysis & Index Theory / Equivariant Differential K-Theory`)
- **Contribution:** [#8975 — `contributions/2026-12-05_bismut_cheeger_eta_localization/NOTE.md`](../contributions/2026-12-05_bismut_cheeger_eta_localization/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9339` | **Lemma ID:** `LEM-2026-12-05-333316015`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_bismut_cheeger_eta_localization.py`, `-W error`, 39 exact Laurent-character/Koszul/spin^c checks, sha256 `55ca427d1a690ca9ed685ab13d962eafbc2e722f60718906bb53ab613ac5d287`) + Lean 4.36.0 (`BismutCheegerEtaLocalization.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `55ca427d1a690ca9ed685ab13d962eafbc2e722f60718906bb53ab613ac5d287`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Equivariant family index localization (`thm:0.02`): in `K_{T^m}^*(B)_{I(g)}` away from codimension->=1 exceptional subtori `A_T`, `ind(D(F)) = sum_alpha ind(D(F_alpha)) / chi_alpha` cleanly.
Denominator-clearing null index (`eq:0.06`, `eq:0.07a`): multiplying by `chi_0 * chi'` lifts the localized equality globally into `K_{T^m}^*(B)` so `F_M + (F_M^T)^{op}` carries zero index and admits smoothing perturbations `A`.
Bismut-Cheeger `eta`-form localization (`thm:0.03a`, `thm:0.03`): under either bundle or perturbation hypotheses, `tilde eta_g(F) - sum tilde eta_g(F_alpha) / chi_alpha(g) = ch(f)(g)/h(g)` modulo `Im d`, specializing at `B = pt, m = 1` to reduced `eta`-invariant localization.
Fixed-point-free vanishing (`thm:0.7`): when `W^T` is empty, a single annihilator character `chi` forces `ind(D(M_chi x_B F)) = 0` so `tilde eta_g(M_chi x_B F, A) / chi(g)` evaluates rationally.

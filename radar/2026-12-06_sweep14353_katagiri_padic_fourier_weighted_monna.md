# Sweep #14353 — Katagiri (arXiv:2611.25978): p-adic Fourier Theory & Weighted Monna Maps (`arXiv:2611.25978`, Cycle #1241)

- **Date:** 2026-12-06
- **Paper:** *p-adic Fourier theory for unramified extensions of Q_p and weighted Monna maps*, `arXiv:2611.25978` (`math.NT`)
- **Contribution:** [#13410 — `contributions/2026-12-06_katagiri_padic_fourier_weighted_monna/NOTE.md`](../contributions/2026-12-06_katagiri_padic_fourier_weighted_monna/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-14383` | **Lemma ID:** `LEM-2026-12-06-333316600`
- **Verification:** **CLEAN PASS** — verify_katagiri_padic_fourier_weighted_monna.py PASS 15350/15350 + KatagiriWeightedMonna.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `f82fa351a2b6e52393b0befa44376cb7bf701cccb30a811fe07e62e2d9aced68`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact Q equivalence of recursive (M1)-(M2) weighted Monna map and Proposition explicit_w_f base-p digit expansion for n <= 250 across six unramified pairs (p, f).
Confirmed Proposition 2.1 shift additivity, q-shift difference w_f(n) - w_f(qn) = D_f(n), triangle inequality subadditivity, finite tail to sup w_f, and Schneider-Teitelbaum series P_n^{LT}(X) over Q[X][[Z]].
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems for geometric s-parameter identities, (q-1) = (p-1)(s+1), weighted Monna numerators, strict < 1 upper bound, and p^{f-1} decomposition.

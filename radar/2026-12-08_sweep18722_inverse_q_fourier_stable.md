# Sweep #18722 — Mellin-Barnes Inverse q-Fourier Operator & (q, alpha)-Stable Admissibility (`arXiv:2612.09740`, Cycle #1605)

- **Date:** 2026-12-08
- **Paper:** *An inverse q-Fourier transform and the symmetric (q, alpha)-stable distribution*, `arXiv:2612.09740` (`Harmonic Analysis, Special Functions & Nonextensive Probability (math-ph, math.PR)`)
- **Contribution:** [#17455 — `contributions/2026-12-08_inverse_q_fourier_stable/NOTE.md`](../contributions/2026-12-08_inverse_q_fourier_stable/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18752` | **Lemma ID:** `LEM-2026-12-08-333316964`
- **Verification:** **CLEAN PASS** — python -W error verify_inverse_q_fourier_stable.py -> CHECKS=191/191, OVERALL: ALL PASS; lean -DwarningAsError=true InverseQFourierStable.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `c79a2b5883ad87307ef7ccbab9df1b23985e512bdd2d185a4bc6d9cf73a31c42`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Q verification across (q, alpha) in (1,2)x(0,2) proving tail decay mu = (1+alpha)/(1+alpha*(q-1)) satisfies 1 < mu < 1+alpha and positive u(x) growth exponent (2-q)/(1+alpha*(q-1)) > 0
Exact verification of Theorem theorem:admissibility boundary alpha > q - 1 eliminating central divergence at s=0 and contour strip condition max(0, 1 - alpha/(q-1)) < c < 1
Exact Mellin operator shift identity (s + (2-q)/(q-1)) == s + 1/(q-1) - 1 and monotonic coordinate inversion x(u) = 2u/(2-u) on finite endpoint intervals

# Sweep #19325 — High-Order Stroboscopic Averaging Bifurcations and Neimark-Sacker Invariant Tori (`arXiv:2612.11661`, Cycle #1763)

- **Date:** 2026-12-08
- **Paper:** *High-Order Stroboscopic Averaging Bifurcations and Neimark-Sacker Invariant Tori*, `arXiv:2612.11661` (`Dynamical Systems & Bifurcation Theory (math.DS)`)
- **Contribution:** [#17934 — `contributions/2026-12-08_stroboscopic_averaging_hopf_bifurcations/NOTE.md`](../contributions/2026-12-08_stroboscopic_averaging_hopf_bifurcations/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19355` | **Verifier SHA-256:** `4dfd43544105f7a581417ad769bed5b4a58ec24e204e3a19c43ee960ca61a02a`
- **Verification:** **CLEAN PASS** — `python -W error verify_stroboscopic_averaging_hopf_bifurcations.py` -> `CHECKS=48`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true StroboscopicAveragingHopfBifurcations.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Poincare eigenvalue squared-modulus expansion |1 + eps^l(alpha + i beta)|^2 = 1 + 2 eps^l alpha + eps^{2l}(alpha^2 + beta^2) > 1 on pure imaginary crossings
- Checked topological equivalence between +y^{d+1} and -y^{d+1} unfoldings under odd-d sign reflection (d in {1,3,5}) and truncation order m = min(l, k+1)
- Formalized 20 Init-only Lean 4.36.0 theorems for modulus expansions, pure-imaginary strict instability, truncation order caps, and odd-d conjugacy (ALL_ZERO_BAD)

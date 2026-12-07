# Sweep #14806 — Geldhauser-Lavrenov-Petrov-Sechin (arXiv:2409.14099): Morava J-Invariant & K(n)^*(SO_m) (`arXiv:2409.14099`, Cycle #1249)

- **Date:** 2026-12-07
- **Paper:** *Morava J-invariant*, `arXiv:2409.14099` (`math.KT`)
- **Contribution:** [#13843 — `contributions/2026-12-07_geldhauser_lavrenov_petrov_sechin_morava_j_invariant/NOTE.md`](../contributions/2026-12-07_geldhauser_lavrenov_petrov_sechin_morava_j_invariant/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-14836` | **Lemma ID:** `LEM-2026-12-07-333316608`
- **Verification:** **CLEAN PASS** — verify_geldhauser_lavrenov_petrov_sechin_morava_j_invariant.py PASS 113/113 + GeldhauserMoravaJInvariant.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `c946f3fd2f680d18a63cd02bd21e789a7d9c5c5ed0b90c5dd6016344161f36cc`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact F_2[v_n^{+-1}]-Hopf algebra homomorphism compatibility Delta(e_i)^2 = Delta(e_{2i}) and coassociativity across n=1,2,3 and both intermediate (2^n < m <= 2^{n+1}) and stable regimes.
Confirmed exact vanishing of reduced non-primitive v_n terms when m <= 2^n and rank-factorization identity for generic maximal orthogonal Grassmannians across n=1..4.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems for s stabilization at 2^{n+1}-1, Chow bound floor((m-1)/2) <= 2^{n-1}-1, Grassmannian rank exponent identity, odd parity of <2k>, and char-2 Frobenius.

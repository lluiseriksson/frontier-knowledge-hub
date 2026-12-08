# Sweep #18189 — Ising Half-Chain Tsirelson Bound Deficit (`arXiv:2612.06468`, Cycle #1517)

- **Date:** 2026-12-08
- **Paper:** *Approaching Tsirelson's Bound on Ising Half-Chains Near Criticality*, `arXiv:2612.06468` (`Quantum Many-Body / Bell Nonlocality & CFT (quant-ph, math-ph)`)
- **Contribution:** [#17017 — `contributions/2026-12-08_ising_half_chain_tsirelson_deficit/NOTE.md`](../contributions/2026-12-08_ising_half_chain_tsirelson_deficit/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18219` | **Lemma ID:** `LEM-2026-12-08-333316876`
- **Verification:** **CLEAN PASS** — python -W error verify_ising_half_chain_tsirelson_deficit.py -> CHECKS=295/295, OVERALL: ALL PASS; lean -DwarningAsError=true IsingHalfChainTsirelsonDeficit.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `3093d637d056708170733a44c72da73e4b49e1403ede5368554405edf5370e8f`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Q(sqrt(2)) verification of rationalized Schmidt-pair CHSH deficit D(p,r) = 2(p-r)^2 / (sqrt(2)*w + sqrt(w^2+4pr)) and norm identity 8w^2 - 4(w^2+4pr) = 4(p-r)^2
Alternating sorted-Schmidt telescoping sum(p_{2i-1}-p_{2i}) <= p_1 bounding d_sort between D(p_1, p_2) and (2*sqrt(2)-2)*p_1
Exact verification up to degree 40 of Euler pentagonal mod-2 congruence phi(t)*Theta(t) === (1-t)^{-1} (mod 2) and c=1/2 CFT scaling 1/24

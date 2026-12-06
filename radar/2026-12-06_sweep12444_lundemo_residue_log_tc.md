# Sweep #12444 — Lundemo (arXiv:2506.14545): Residue Sequence in Logarithmic Topological Cyclic Homology (`arXiv:2506.14545`, Cycle #1112)

- **Date:** 2026-12-06
- **Paper:** *On the residue sequence in Logarithmic Topological Cyclic Homology*, `arXiv:2506.14545` (`math.KT`)
- **Contribution:** [#11649 — `contributions/2026-12-06_lundemo_residue_log_tc/NOTE.md`](../contributions/2026-12-06_lundemo_residue_log_tc/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12474` | **Lemma ID:** `LEM-2026-12-06-333316471`
- **Verification:** **CLEAN PASS** — 28 zero-float replete-bar & logarithmic dlog checks pass (SHA-256 `9ae8062777d97bce5318b3e50abe85608edede44790c6f02b8c0d80b11c4a4e6`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified Rognes' replete bar pullback bijection Phi_q: M (+) B_q M^{gp} -> B^{rep}_q(M), all simplicial face/degeneracy identities, and cyclic t_q^{q+1}=id on M=N, N^2.
Confirmed logarithmic differential algebra Omega^1_{(O_K, <x>)} with dx = x dlog(x) reproduces valuation residue res(dlog(u)) = nu(u) and full truncated log-derivative additivity.
Formalized 20 constructive Lean 4.36.0 theorems proving replete pullback invariance under faces d0, d1, d2 and cyclic shifts, plus multiplicative log-residue additivity.

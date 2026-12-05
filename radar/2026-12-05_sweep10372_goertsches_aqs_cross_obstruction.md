# Sweep #10372 — Complete Classification of Almost Quaternionic Structures on Compact Rank One Symmetric Spaces (`arXiv:2606.12659`, Cycle #820)

- **Date:** 2026-12-05
- **Paper:** *Almost quaternionic structures on compact rank one symmetric spaces*, `arXiv:2606.12659` (`Quaternionic Geometry, Twistor Chern Classes & K-Theory Obstructions`)
- **Contribution:** [#9910 — `contributions/2026-12-05_goertsches_aqs_cross_obstruction/NOTE.md`](../contributions/2026-12-05_goertsches_aqs_cross_obstruction/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10402` | **Lemma ID:** `LEM-2026-12-05-333316179`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_goertsches_aqs_cross_obstruction.py`, `-W error`, 527 exact Pontryagin-Chern/OP^2/2adic-Hensel-K-theory checks, sha256 `c6e47ec4f2f56a1f8a779e88240dcac5239c9beb57b77c906989d0fca264f0b3`) + Lean 4.36.0 (`GoertschesAqsCrossObstruction.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `c6e47ec4f2f56a1f8a779e88240dcac5239c9beb57b77c906989d0fca264f0b3`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Twistor isomorphism V tensor Hbar = H: derives c_1(H) = n c_1(V), c_1(Z) = (n+1) c_1(V), and a short proof that all 8k-dimensional almost quaternionic manifolds are spin.
- Cayley plane & sphere obstructions: yields c_8(H) = 15 u^2 != chi(OP^2) = 3 and c_{2n}(H) = 0 != chi(S^{4n}) = 2.
- Complex projective space K-theory obstruction: combines TM tensor C = E tensor F with Wu mod-2 vanishing and 2-adic Hensel splitting mod 2^{4n+3} to prove eps(W) = -8(n+1) != 0 vs eps(F) = 0.

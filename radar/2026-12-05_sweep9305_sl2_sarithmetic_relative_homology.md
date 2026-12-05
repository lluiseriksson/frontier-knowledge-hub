# Sweep #9305 — S-Arithmetic SL_2 Relative Homology, Non-Projective Steinberg Dimension s-1 & Cusp Correction (`arXiv:2611.36541`, Cycle #652)

- **Date:** 2026-12-05
- **Paper:** *Relative homology of S-arithmetic subgroups of SL_2 in positive characteristic*, `arXiv:2611.36541` (`Group Cohomology & Arithmetic Groups / Bruhat-Tits Buildings`)
- **Contribution:** [#8971 — `contributions/2026-12-05_sl2_sarithmetic_relative_homology/NOTE.md`](../contributions/2026-12-05_sl2_sarithmetic_relative_homology/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9335` | **Lemma ID:** `LEM-2026-12-05-333316011`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_sl2_sarithmetic_relative_homology.py`, `-W error`, 82 exact checks, sha256 `80d748ba70819ac03f551b00d03f8fd8c8f0d4ad73972da54634d641595c389e`) + Lean 4.36.0 (`Sl2SarithmeticRelativeHomology.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `80d748ba70819ac03f551b00d03f8fd8c8f0d4ad73972da54634d641595c389e`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Steinberg resolution length `s - 1` (`main theorem intro pd`, `main teo HD`): in contrast with Serre's `s = 1` case where `St` is projective, over a product of `s` Bruhat-Tits trees `pd_{R[G]}(St) = fd_{R[G]}(St) = s - 1` and `hd_R(G) = rhd_R(G, G_sigma) = s` when `p in R^*`.
Contractible stabilizer nerve (`main theorem intro chi`): every nontrivial `p`-torsion stabilizer fixes a unique direction in `P^1(k)` and sector chamber `Q(v, D_v)`, making components of `X_inf` contractible and proving `chi(G) = sum_{i=0}^s (-1)^i l_i` cleanly from free orbits.
Cusp Euler identity (`main theorem intro euler`): over a PID `D`, `H_i(G mod G_sigma, M) = 0` for `i = 0` and `i > s`, with alternating rank `sum_{i=1}^s (-1)^i rk_D H_i(G mod G_sigma, M) = chi(G) * rk_D(M)`.
Unipotent cusp discrepancy (`main thm euler-unipotent for U`): for `s >= 2` and `p in D^*`, maximal unipotent relative homology carries the negative coinvariant offset `- sum_{sigma in Sigma_0} rk_D(M_{U_sigma})` (`-h` cusps for trivial coefficients), refuting Serre's Conjecture B(c).

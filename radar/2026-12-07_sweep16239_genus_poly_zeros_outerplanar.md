# Sweep #16239 — Outerplanar Genus Polynomials & Unstable Complex Root Witness (`arXiv:2612.07021`, Cycle #1347)

- **Date:** 2026-12-07
- **Paper:** *Density of Zeros of Genus Polynomials in the Complex Plane*, `arXiv:2612.07021` (`math.CO`)
- **Contribution:** [#15192 — `contributions/2026-12-07_genus_poly_zeros_outerplanar/NOTE.md`](../contributions/2026-12-07_genus_poly_zeros_outerplanar/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16269` | **Lemma ID:** `LEM-2026-12-07-333316706`
- **Verification:** **CLEAN PASS** — 23/23 exact tree-DP, prop:genus-Tsr, and Z[i] logarithmic-derivative instability checks pass (SHA-256 `d2ded6a0aeb48c3a009586e5d45dc6a7b6ac3cf76e5e2d97958bbf044ff6214a`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified Z_{P_4}(x) = 1+5x+2x^2, g_{G_{P_4}}(x) = 8+40x+16x^2 (prop:tree-correspondence), and exact agreement between O(n^2) tree DP and brute-force subforest matching across 9 trees.
- Verified Proposition prop:genus-Tsr closed form Z_{T_{s,r}}(x) = (1-x)(1+2qx)^s + 2^s x(1+qx)^s across 12 (s,r) pairs.
- Verified Theorem thm:stable in exact Gaussian integers Z[i]: Q(2i)=1376242+126746i, Q'(2i)=-3390715+13231068i, Re(Q'(2i)/Q(2i)) numerator = -2989459448302 < 0 forcing a root in Re(zeta)>0.

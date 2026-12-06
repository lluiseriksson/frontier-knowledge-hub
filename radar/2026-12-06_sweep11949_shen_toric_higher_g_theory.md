# Sweep #11949 — Higher G-Theory of Simplicial Toric Varieties and Vanishing of A^2 (`arXiv:2508.16493`, Cycle #1062)

- **Date:** 2026-12-06
- **Paper:** *Higher G-theory of simplicial toric varieties*, `arXiv:2508.16493` (`Algebraic K-Theory, Toric Geometry & Chow Groups`)
- **Contribution:** [#11218 — `contributions/2026-12-06_shen_toric_higher_g_theory/NOTE.md`](../contributions/2026-12-06_shen_toric_higher_g_theory/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11979` | **Lemma ID:** `LEM-2026-12-06-333316421`
- **Verification:** **CLEAN PASS** — 193 zero-float exact-Q/Z checks pass (SHA-256 `c59a8e7a42fb72172e9177dcadeca0d796dfc4dda3b73d62adcd6bce8349c371`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Exact Cyclic Torsion & Floor-Sum Identity (Sec. 2): GL(2,Z) Bezout matrix reduces dual cones to Spec(k[x,xy,...,xy^b]) whose localization boundary hits b in G_0(k), giving Z/delta Z torsion in all even G_n.
- Weighted Projective Spaces & Simplicial Betti Rank (Secs. 3-4): proves G_n(P(a_0,...,a_d)) ~= G_n(k)^{oplus(d+1)} over arbitrary fields and identifies dim_Q G_0 otimes Q with sum b_{2k}.

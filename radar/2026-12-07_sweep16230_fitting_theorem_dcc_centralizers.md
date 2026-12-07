# Sweep #16230 — Fitting Theorem & Alternating p-Groups with Centralizer DCC (`arXiv:2612.07491`, Cycle #1338)

- **Date:** 2026-12-07
- **Paper:** *A Fitting Theorem for Groups with a DCC on Centralizers*, `arXiv:2612.07491` (`math.GR/math.LO`)
- **Contribution:** [#15183 — `contributions/2026-12-07_fitting_theorem_dcc_centralizers/NOTE.md`](../contributions/2026-12-07_fitting_theorem_dcc_centralizers/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16260` | **Lemma ID:** `LEM-2026-12-07-333316697`
- **Verification:** **CLEAN PASS** — 3072/3072 exact modular group, commutator, property (*), and S_4 Fitting checks pass (SHA-256 `e0fa4ecbafe4a45c1a002c3ff90c8de20a1d8c2b5215c1e05fbee311e2851324`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified finite rank-k truncations of Example example-mctilde for (p,k) in {(3,2),(5,2),(3,3)}: group associativity, Z(A)=W, class-2 nilpotency [[g,h],x]=1, and property (*) alpha(a,b)=0 <=> b in F_p*a.
- Verified centralizer descending chain indices 81 -> 3 -> 1 (ratios 27, 3) on finite rank-2 p=3 central extension.
- Verified Fitting subgroup Fit(S_4) = V_4 (normal abelian vs non-nilpotent A_4 with [A_4,A_4]=V_4) and finite uniform centralizer symmetry.

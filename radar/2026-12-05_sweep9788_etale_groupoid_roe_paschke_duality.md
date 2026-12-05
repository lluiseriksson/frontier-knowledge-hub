# Sweep #9788 — Roe Algebras and Coarse Index Maps for Proper Etale Groupoid Actions (`arXiv:2610.29879`, Cycle #681)

- **Date:** 2026-12-05
- **Paper:** *Roe algebras and coarse index maps for spaces with proper actions of etale groupoids. II*, `arXiv:2610.29879` (`Noncommutative Geometry & Operator K-Theory / Etale Groupoid Roe Algebras`)
- **Contribution:** [#9404 — `contributions/2026-12-05_etale_groupoid_roe_paschke_duality/NOTE.md`](../contributions/2026-12-05_etale_groupoid_roe_paschke_duality/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9818` | **Lemma ID:** `LEM-2026-12-05-333316040`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_etale_groupoid_roe_paschke_duality.py`, `-W error`, 65 exact cutoff-proj/Paschke/Rips checks, sha256 `649e03436d68a20a37259e8210323322ef5c58d912683b7512ad7e98f327b6e9`) + Lean 4.36.0 (`EtaleGroupoidRoePaschkeDuality.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `649e03436d68a20a37259e8210323322ef5c58d912683b7512ad7e98f327b6e9`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Reduced crossed product & Roe corner isomorphism (`Theorem`): identifies `C_G^*(L^2(G, E)) ~ K(E) x_r G ~ K(E x_r G)` and uses cutoff isometries `V_c` to lift Kasparov operator averaging `T' = V_c^* tilde(T) V_c`.
Commuting Paschke-Higson duality square (`thm:main PH square`): bypasses dual Roe algebra non-functoriality by routing `K_{*+1}(D_G^*/C_G^*) -> K_*(C_G^*) -> K_*(A x_r G)` through `L^2(G, E)` Kasparov product with `Theta_E`.
Non-metric groupoid Rips coarse invariance: extends Rips coarsening `KC_*(|Delta^0|) -> KC_*(|Delta|)` directly to proper `G`-simplicial complexes solely from groupoid coarse entourages.

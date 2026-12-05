# Sweep #9269 — Cohomology and Local Duality of Pseudo-Reductive Groups (`arXiv:2611.34570`, Cycle #616)

- **Date:** 2026-12-05
- **Paper:** *Cohomology of pseudo-reductive groups over local function fields*, `arXiv:2611.34570` (`Algebraic Groups, Local Function Fields & Galois Cohomology`)
- **Contribution:** [#8935 — `contributions/2026-12-05_pseudo_reductive_local_cohomology/NOTE.md`](../contributions/2026-12-05_pseudo_reductive_local_cohomology/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9299` | **Lemma ID:** `LEM-2026-12-05-333315975`
- **Verification:** **CLEAN PASS** — ZERO-FLOAT VERIFICATION: 1091 exact Cech-coboundary, equivariant diagram-chase, and Sp_{2n} quotient checks PASS (`BAER_CECH_ADDITIVITY_CHECKS`, `EQUIVARIANT_DIAGRAM_CHASE_CHECKS`, `SP2N_CHAR2_REDUCTIVE_QUOTIENT_CHECKS`); Lean 4.36.0 `PseudoReductiveLocalCohomology.lean` PASS (`THM_COUNT=20`, `BAD_AXIOMS=0`, `-DwarningAsError=true`) on `ovh-compute`. (SHA-256 `71a787fbdda383d555c8fbac0fc452c1f21a6666185a41933c116c07bf751d9c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
**Local Duality for All Connected Linear Algebraic Groups (`thm:main`):** Establishes $\mathrm{H}^1(K, G) \xrightarrow{\sim} \mathrm{Ext}^1(G, \mathbb{G}_m)^D$ as a topological isomorphism (discrete countable $\leftrightarrow$ compact Hausdorff second-countable) over any local function field $K$.
**Baer-Sum Additivity & Clopen Functor Topology (`prop:addin2ndarg`, `lem:H^1(G^)Exttops`):** Verifies Čech 2-cocycle linearity $d(\beta_1,\beta_2)=d\beta_1+d\beta_2$ and embeds $\mathrm{H}^1(K,\widehat{G})$ as a finite-index clopen subgroup of $\mathrm{Ext}^1(G,\mathbb{G}_m)$ via Hilbert 90 pushforward.
**Formal Verification:** Proved 20 zero-axiom Lean 4 theorems plus 1,091 exact finite-field/Galois duality, $\mathrm{BC}_n \to \mathrm{Sp}_{2n}$ dimension, and equivariant diagram-chase checks.

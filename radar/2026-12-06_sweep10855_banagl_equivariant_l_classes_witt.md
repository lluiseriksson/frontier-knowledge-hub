# Sweep #10855 — Atiyah-Singer-Zagier Equivariant L-Classes L_*(g,X) & Orbit-Space Averaging for Witt Pseudomanifolds (`arXiv:2604.14913`, Cycle #858)

- **Date:** 2026-12-06
- **Paper:** *Equivariant L-Classes of Atiyah-Singer-Zagier Type for Singular Spaces*, `arXiv:2604.14913` (`Stratified Topology, Intersection Homology, Witt Spaces & Equivariant L-Classes`)
- **Contribution:** [#10306 — `contributions/2026-12-06_banagl_equivariant_l_classes_witt/NOTE.md`](../contributions/2026-12-06_banagl_equivariant_l_classes_witt/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10885` | **Lemma ID:** `LEM-2026-12-06-333316217`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_banagl_equivariant_l_classes_witt.py`, `-W error`, 126 exact G-signature/Reynolds-transfer/Hirzebruch-L checks, sha256 `f8786677c80da5860e885d2297ca4c82d27d006197bd435c9291b6c09b557b47`) + Lean 4.36.0 (`BanaglEquivariantLClassesWitt.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `f8786677c80da5860e885d2297ca4c82d27d006197bd435c9291b6c09b557b47`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Orbit-space Witt permanence (Corollary cor.orbitspaceiswitt): X/G of any oriented Witt G-pseudomanifold is Witt.
- Intersection Dold-Thom transfer (Propositions prop.updownmultbydegree, prop.downupsumofgstar): pi_* o pi_! = |G| and pi_! o pi_* = sum_{g in G} g_*.
- Equivariant L-class averaging (Theorem thm.lclassorbitspace): L_*(X/G) = (1/|G|) sum_{g in G} pi_* L_*(g,X) generalizing Zagier's formula to singular spaces.

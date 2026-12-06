# Sweep #11932 — Cohen-Lyndon Proper Excision and Baum-Connes with Finite Wreath Products (`arXiv:2509.15070`, Cycle #1045)

- **Date:** 2026-12-06
- **Paper:** *Dehn fillings, equivariant homology, and the Baum--Connes conjecture*, `arXiv:2509.15070` (`Operator Algebras, Geometric Group Theory & Equivariant K-Homology`)
- **Contribution:** [#11201 — `contributions/2026-12-06_nishikawa_petrosyan_dehn_baum_connes/NOTE.md`](../contributions/2026-12-06_nishikawa_petrosyan_dehn_baum_connes/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11962` | **Lemma ID:** `LEM-2026-12-06-333316404`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_nishikawa_petrosyan_dehn_baum_connes.py`, `-W error`, 224 checks: D_6 wr S_3 wreath length metric, F-conjugation isometry & Cohen-Lyndon pushout Euler checks) + Lean 4.36.0 (`NishikawaPetrosyanDehnBaumConnes.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `a024e2fe71c0f2656d10130d86f37feb68a62716cd4ea7b0da8caa77753346cb`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Proper Dehn Filling Excision (Thm. intro_thm_CLP_diagram): constructs Ebar(G/<<N>>) matching algebraic K, KH, L, and analytic K-homology exact sequences to compute K_*(C_r^*) for C(7) and C'(1/4)-T(4) groups.
- Finite Wreath BCC & Rank-1 Lattices (Thms. intro_thm_gamma_wr & intro_thm. BCC permanence): upgrades Lafforgue's hyperbolic theorem to finite wreath products via additive length tilde{l}, yielding BCC-wr for all real rank-1 Lie lattices.

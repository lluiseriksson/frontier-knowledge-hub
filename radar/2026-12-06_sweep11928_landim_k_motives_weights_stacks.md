# Sweep #11928 — Chow Weight Structures on Geometric K-Motives over Tame Quotient Stacks and Springer Decomposition (`arXiv:2509.18281`, Cycle #1041)

- **Date:** 2026-12-06
- **Paper:** *Weights for K-motives on stacks*, `arXiv:2509.18281` (`Motivic Homotopy Theory, Algebraic Stacks & Geometric Representation Theory`)
- **Contribution:** [#11197 — `contributions/2026-12-06_landim_k_motives_weights_stacks/NOTE.md`](../contributions/2026-12-06_landim_k_motives_weights_stacks/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11958` | **Lemma ID:** `LEM-2026-12-06-333316400`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_landim_k_motives_weights_stacks.py`, `-W error`, 8533 checks: S_3/S_4/S_5 Weyl double-coset W_{L'} \ W / W_L Mackey decompositions & Bondarko weight shift orthogonality) + Lean 4.36.0 (`LandimKMotivesWeightsStacks.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `ad1f5527b5637a0e21ded02426a895cab95620345d102edd4471c6297d7950b5`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Six-Functor Weight Structure on Stacks (Thm. thm:weight_res & Lem. lemma:gm_resol): establishes connective mapping spectra K(Coh(Y x_X Y')) and equivariant resolution in char 0 so f^*, f_! are left weight exact and f_*, f^! are right weight exact.
- Nilpotent Cone Springer Orthogonality (Sec. 4 Thm.): combines Bott periodicity with Braden hyperbolic localization to make parabolic induction/restriction weight exact on hearts and split DK_gm(N_G/(G x G_m)) across Levi conjugacy classes.

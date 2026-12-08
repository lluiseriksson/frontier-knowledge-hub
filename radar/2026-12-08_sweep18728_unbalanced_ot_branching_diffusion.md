# Sweep #18728 — Ulam-Harris Branching Metric Space (E, d_E), Mass Balance & Kantorovich Duality (`arXiv:2612.09735`, Cycle #1611)

- **Date:** 2026-12-08
- **Paper:** *Unbalanced optimal transport via branching diffusion processes*, `arXiv:2612.09735` (`Stochastic Analysis, Unbalanced Optimal Transport & Martingales (math.PR, math.OC)`)
- **Contribution:** [#17461 — `contributions/2026-12-08_unbalanced_ot_branching_diffusion/NOTE.md`](../contributions/2026-12-08_unbalanced_ot_branching_diffusion/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18758` | **Lemma ID:** `LEM-2026-12-08-333316970`
- **Verification:** **CLEAN PASS** — python -W error verify_unbalanced_ot_branching_diffusion.py -> CHECKS=116/116, OVERALL: ALL PASS; lean -DwarningAsError=true UnbalancedOtBranchingDiffusion.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `fbd6094da291291125d66bf6dfd3cc011aaa2a4927acc34ee05deb5ad55f65e3`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exhaustive exact Q metric verification of prefix-free Ulam-Harris-Neveu antichain configuration space (E, d_E) proving all 64 triangle inequalities, symmetry, and zero-distance laws
Exact offspring mass-balance verification proving mean offspring E[L]=1 recovers conservative balanced OT identically while p_0 vs l >= 2 sets Fokker-Planck source polarity
Exact signed Jordan-decomposition linearity and total variation |mu^+| + |mu^-| bounds supporting extended-real dual attainment

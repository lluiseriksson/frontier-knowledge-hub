# Sweep #13406 — Li (arXiv:2504.04817): Robustness of Topological Phases on Aperiodic Lattices via Roe C*-Algebras (`arXiv:2504.04817`, Cycle #1184)

- **Date:** 2026-12-06
- **Paper:** *Robustness of topological phases on aperiodic lattices*, `arXiv:2504.04817` (`math.OA`)
- **Contribution:** [#12518 — `contributions/2026-12-06_li_robustness_topological_phases_aperiodic/NOTE.md`](../contributions/2026-12-06_li_robustness_topological_phases_aperiodic/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13436` | **Lemma ID:** `LEM-2026-12-06-333316543`
- **Verification:** **CLEAN PASS** — verify_li_robustness_topological_phases_aperiodic.py PASS 619/619 + LiTopologicalPhasesAperiodic.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `8cc5009f20c36c68aa1dd093843eb9687e25f2aaf5f7e2f26101326615db0a15`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact 8-periodic KO_{n-d}(R) signature partitions (Z at 0,4 mod 8; Z/2 at 1,2 mod 8; 0 at 3,5,6,7 mod 8) under Clifford Kasparov index pairings.
Checked product Delone set covering/packing inequalities (r_x <= R_x^2 = R_p^2 + R_q^2) and Eilenberg swindle telescoping cancellation proving K_*(C*_Roe(omega x l_+-)) = 0.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems proving Bott 8-periodicity, disjointness of Z and Z/2 Clifford regimes, product Delone monotonicity, and flasque shift injectivity.

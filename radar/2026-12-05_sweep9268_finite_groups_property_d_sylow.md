# Sweep #9268 — Finite Groups with No Two Normal Subgroups of Equal Order (Property D) (`arXiv:2611.36043`, Cycle #615)

- **Date:** 2026-12-05
- **Paper:** *Finite groups with no two normal subgroups of the same order*, `arXiv:2611.36043` (`Finite Group Theory, Normal Subgroup Lattices & Frobenius Groups`)
- **Contribution:** [#8934 — `contributions/2026-12-05_finite_groups_property_d_sylow/NOTE.md`](../contributions/2026-12-05_finite_groups_property_d_sylow/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9298` | **Lemma ID:** `LEM-2026-12-05-333315974`
- **Verification:** **CLEAN PASS** — ZERO-FLOAT VERIFICATION: 221 exact normal-subgroup-lattice, Frobenius, Z2xA5, and squarefree obstruction checks PASS (`FROBENIUS_MINIMAL_NORMAL_CHECKS`, `Z2_CROSS_A5_PROPERTY_D`, `NONSOLVABLE_SMALLGROUPS_LT200`, `SQUAREFREE_OBSTRUCTION_CHECKS`); Lean 4.36.0 `FiniteGroupsPropertyDSylow.lean` PASS (`THM_COUNT=20`, `BAD_AXIOMS=0`, `-DwarningAsError=true`) on `ovh-compute`. (SHA-256 `751e0053f84d9d113d9bc57646e193dc7f8ce8e612f30773c1452a9c80be1211`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
**Squarefree & Supersolvable Characterizations (`thm:supersolvable`, `sec:conclusion`):** Every group of order $n$ satisfies Property $\mathcal D$ iff $n$ is squarefree; a supersolvable group satisfies $\mathcal D$ iff every Sylow subgroup is cyclic.
**Minimal-Normal Lifting Outside Hall Extensions & Frobenius Families (`thm:minimal-normal`, `thm:frobenius`):** $\mathbb Z_2 \times A_5$ satisfies Property $\mathcal D$ via normal-order signature $\{1, 2, 60, 120\}$ without Hall divisors, alongside infinite Frobenius / $\mathrm{AGL}(1,q)$ families ($A_4, \mathbb Z_3^2\rtimes\mathbb Z_4, \mathbb F_8\rtimes\mathbb Z_7, \dots$) and all $88$ non-supersolvable Property-$\mathcal D$ groups below order $200$.
**Formal Verification:** Proved 20 zero-axiom Lean 4 theorems plus 221 exact permutation, conjugacy-class, and squarefree-obstruction checks.

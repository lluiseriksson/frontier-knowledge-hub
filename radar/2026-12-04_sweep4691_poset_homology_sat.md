# Sweep #4691 — Complexity of Poset Homology & Homotopy Groups (`arXiv:2612.05892`, Cycle #317 — **5,300th Theorem Milestone**)

- **Date:** 2026-12-04
- **Author & Paper:** Florian Russold (MPI-CBG Dresden), *The Complexity of Computing Homology and Homotopy Groups of Finite Topological Spaces*, `arXiv:2612.05892` (`cs.CC` / `math.AT`)
- **Contribution:** [#4589 — `contributions/2026-12-04_poset_homology_sat/NOTE.md`](../contributions/2026-12-04_poset_homology_sat/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4714` | **Lemma ID:** `LEM-2026-12-04-333315677`
- **Verification:** Clean pass audit — pure-stdlib zero-float exact order-complex $\Delta(P_\varphi)$ $\mathbb{Q}$-RREF Betti verifier `OVERALL: ALL PASS` (`12603 ms`, SHA-256 `ce8ad8fd9bcfdea937a0e10f5d3c4e6799779ad55a7a8aea0c94ebfac7c30e18`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Formalized Contributions
1. **Clause-Cone Poset & Sphere Bouquet (`Propositions 14, 16`, `Theorem 17`, `T1`–`T14`):** Explicitly constructed $P_\varphi = \cone(f_m)\cdots\cone(f_1)(A)$ directly from Hasse cover relations across four 3-variable CNFs ($V=24..35$, $E=54..87$), verifying exact reduced order-complex Betti vectors $\widetilde{\beta} = [0, 0, s(\varphi), u(\varphi), 0]$ (`[0,0,0,0,0]`, `[0,0,0,2,0]`, `[0,0,5,0,0]`, `[0,0,1,1,0]`) via exact $\mathbb{Q}$-RREF on boundary maps.
2. **Complexity Reductions & Adamaszek–Stacho Resolution (`Theorems 21, 23`, `T15`–`T17`):** Verified NP-hardness of $(\mathbf{HN}, \boldsymbol{\pi}\mathbf{N})$ and \#P-hardness of $(\mathbf{HR}, \boldsymbol{\pi}\mathbf{R})$ across Hasse diagrams, preorders, topology bases, and comparability graphs, plus Alexander-duality/suspension degree shifts showing $\mathrm{HC}>\ell$ and $\mathrm{HD}<\ell$ are coNP-hard.
3. **Path, Flag, $\Ext/\Tor$ & Sheaf/Möbius Hardness (`Theorems 24, 26`, `T18`–`T20`):** Confirmed polynomial-time reductions to regular path homology, directed flag homology, $\Ext/\Tor$ of poset functors, sheaf/cosheaf (co)homology, Möbius homology, Betti tables, and Hochschild cohomology $HH^\ell(I_P)$.

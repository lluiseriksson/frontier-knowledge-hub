# Structure Theorems for the Heart of LCA (Braunling–Ren, `arXiv:2512.03338`)

- **Cycle:** `975`
- **Date:** `2026-12-06`
- **Paper:** *Structure theorems for the heart of LCA* (`heartyNovoCatREDUCED.tex`)
- **Authors:** Oliver Braunling, Fei Ren
- **ArXiv:** `2512.03338` (`math.CT`, `math.GR`, `math.KT`)
- **Primary Lemma:** `braunling_ren_structure_heart_lca`
- **Verification:** `OVH Python (verify_braunling_ren_structure_heart_lca.py, -W error) + Lean 4.36.0 (BraunlingRenStructureHeartLca.lean, 20 theorems, -DwarningAsError=true, 0 omega, 0 bad axioms)`

## Key Theorems
1. **Main Extension & Ghost Decomposition (`Theorem thma_main`):**
   Every object $X$ in the heart $\mathcal{LH}(\mathsf{LCA})$ of the canonical abelian envelope of locally compact abelian groups fits into a unique short exact extension
   $$0 \longrightarrow A \longrightarrow X \longrightarrow B \longrightarrow 0$$
   with classical $B \in \mathsf{LCA}$ and non-classical ghost part $A \in \mathsf{Ghost}$.
2. **Exact Characterization of Ghost Objects via Hausdorff Pre-compact Subgroups (`PGA[S_Lattice^{-1}]`):**
   Let $\mathsf{PGA}$ denote Hausdorff topological abelian groups isomorphic to (not necessarily closed) subgroups of connected LCA groups (such as $\mathbb{Q}[\sqrt{2}] \subset \mathbb{R}$, $\mathbb{Z} \subset \mathbb{Z}_p$, or irrational torus geodesics), and let $S_{\mathrm{Lattice}}$ be the multiplicative system of continuous *lattice isogenies* (morphisms whose kernel and cokernel are discrete finitely generated abelian groups). Then $\mathsf{Ghost}$ is quasi-abelian and there is an exact equivalence of categories:
   $$\mathsf{Ghost} \xrightarrow{\;\sim\;} \mathsf{PGA}[S_{\mathrm{Lattice}}^{-1}].$$
   In particular, finitely generated discrete groups map to $0$, while $\mathbb{Q}_p$ and adèles lie outside $\mathsf{PGA}$.

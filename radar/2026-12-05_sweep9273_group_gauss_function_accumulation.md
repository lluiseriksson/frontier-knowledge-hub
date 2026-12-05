# Sweep #9273 — Accumulation Points & Cantor-Bendixson Rank of the Group-Theoretical Gauss Function (`arXiv:2611.36760`, Cycle #620)

- **Date:** 2026-12-05
- **Paper:** *Accumulation points and small values of the group-theoretical Gauss function*, `arXiv:2611.36760` (`Finite Group Theory, Subgroup Lattices & Topological Accumulation`)
- **Contribution:** [#8939 — `contributions/2026-12-05_group_gauss_function_accumulation/NOTE.md`](../contributions/2026-12-05_group_gauss_function_accumulation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9303` | **Lemma ID:** `LEM-2026-12-05-333315979`
- **Verification:** **CLEAN PASS** — ZERO-FLOAT VERIFICATION: 61 exact rational subgroup-automorphism, modular p-group, errata Table 1, and Cantor-Bendixson witness checks PASS (`RANK2_ELEM_MODULAR_FORMULAS`, `ERRATA_AND_CB_RANK_WITNESSES`); Lean 4.36.0 `GroupGaussFunctionAccumulation.lean` PASS (`THM_COUNT=20`, `BAD_AXIOMS=0`, `-DwarningAsError=true`) on `ovh-compute`. (SHA-256 `115afc606141d07d4fb747359336ea5c546b881e642683d3c0691ffbdfdc73e0`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
**Discreteness Resolution (`thm:not-discrete`, `cor:min-acc-ab`):** $f(\mathbb{Z}_{2^k}\times\mathbb{Z}_2) = 3 - 2^{-k} \to 3 = f(D_{10})$ (and $f(M_{2^n}) = 3 - 2^{-(n-1)}$), showing $3 \in \mathrm{Im}(f) \cap \mathrm{Im}(f)'$ is the minimal accumulation point on abelian groups.
**Exact $p$-Group Formulas & Infinite Cantor–Bendixson Rank (`thm:rank2`, `thm:modular`, `thm:cb-rank`):** Proves closed forms for $\mathbb{Z}_{p^a}\times\mathbb{Z}_{p^b}$, $\mathbb{Z}_{p^k}\times\mathbb{Z}_p^r$, and $M_{p^n}$, showing $f(\mathbb{Z}_{p^{n-1}}\times\mathbb{Z}_p) - f(M_{p^n}) = (p-1)(p-2)$ despite isomorphic subgroup lattices, and $\prod_{i=1}^r (p_i^2 - p_i + 1) \in \mathrm{Im}(f)^{(r)} \ne \emptyset$ ($\mathrm{CB\text{-}rank}(\overline{\mathrm{Im}(f)}) \ge \omega$).
**[Tar26] Table 1 Errata & Verification (`sec:errata`):** Corrects $D_8\mapsto 7/2$, $D_{12}\mapsto 9/2$, $A_4\mapsto 7/2$, $Q_8\times\mathbb{Z}_2\mapsto 167/8$, and $f(\mathbb{Z}_9\rtimes\mathbb{Z}_{2^k})=5$; verified by `61` exact rational checks (`CERT_SHA256=115afc606141d07d4fb747359336ea5c546b881e642683d3c0691ffbdfdc73e0`) and `20` zero-axiom Lean 4 theorems on `ovh-compute`.

# Sweep #8833 — Uniform Definably Amenable Radicals & dfg-fsg Decompositions in pCF (`arXiv:2611.29554`, Cycle #605)

- **Date:** 2026-12-05
- **Paper:** *On the uniformity of definably amenable radicals and dfg-fsg decompositions in p-adically closed fields*, `arXiv:2611.29554` (`Model Theory of p-Adically Closed Fields, Algebraic Groups & Uniformity`)
- **Contribution:** [#8526 — `contributions/2026-12-05_p_adic_dfg_fsg_uniformity/NOTE.md`](../contributions/2026-12-05_p_adic_dfg_fsg_uniformity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-8863` | **Lemma ID:** `LEM-2026-12-05-333315964`
- **Verification:** **CLEAN PASS** — ZERO-FLOAT VERIFICATION: 229 exact checks PASS (`LIE_STRUCTURE_CHECKS`, `VALUATION_TANGENT_CHECKS`, `GLN_PADDING_CHECKS`, `ATLAS_EXACT_SEQ_CHECKS`); Lean 4.36.0 `PAdicDfgFsgUniformity.lean` PASS (`THM_COUNT=20`, `BAD_AXIOMS=0`, `-DwarningAsError=true`) on `ovh-compute`. (SHA-256 `c20b9c4bd1e641458fd818c379e5a2b7a8c6424d1cda6165e266ad9aa6a15ecf`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
**Uniform Definably Amenable Radical & Amenability (`Theorem main-A`, `Corollary R:cor:amenability`):** Covers all admissible parameters by finitely many Lie atlas templates $\mathcal{T}_1,\dots,\mathcal{T}_s$, yielding a uniform $L$-formula $\delta_D(x;w)$ pulling back bounded conjugacy $\mathrm{BC}(\alpha(G))$ identically across all primes $p$.
**Fixed-Dimension Lie Algebra Formulas & Ambient $\mathrm{GL}_n$ Padding (`Theorem main-AS`, `Lemma R:lem:linearalgebra`, `Lemma R:lem:tangent`):** Solvability reduces to $d$-th derived vanishing ($d=\dim G\le n$), while valuation-ideal tangent approximation and identity-block extension yield uniform homomorphisms $G\to\mathrm{GL}_n(M)$ with kernel $D(G)$.
**Formal Verification:** Proved 20 zero-axiom Lean 4 theorems plus 229 zero-float Python checks covering $\mathfrak{sl}_2$ Jacobi identities, solvable Borel derived termination, discrete valuation tangent ratios across $p\in\{2,3,5,7,11\}$, and $\mathrm{GL}_n$ padding.

# Sweep #8824 — Non-Archimedean Kuznetsov Formulas & Supercuspidal Selection (`arXiv:2611.34689`, Cycle #596)

- **Date:** 2026-12-05
- **Paper:** *Non-archimedean generalisations of the Kuznetsov formulas*, `arXiv:2611.34689` (`Analytic Number Theory, p-Adic Kuznetsov Formulas & Automorphic Representations`)
- **Contribution:** [#8517 — `contributions/2026-12-05_p_adic_kuznetsov_supercuspidal/NOTE.md`](../contributions/2026-12-05_p_adic_kuznetsov_supercuspidal/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-8854` | **Lemma ID:** `LEM-2026-12-05-333315955`
- **Verification:** **CLEAN PASS** — ZERO-FLOAT VERIFICATION: 413 exact checks PASS (`FORMAL_DEGREE_CHECKS`, `NU_INDEX_CHECKS`, `KLOOSTERMAN_MOD_INV_CHECKS`, `DEDEKIND_RATIONAL_CHECKS`); Lean 4.36.0 `PAdicKuznetsovSupercuspidal.lean` PASS (`THM_COUNT=20`, `BAD_AXIOMS=0`, `-DwarningAsError=true`) on `ovh-compute`. (SHA-256 `ef6f0836cdb347dc598909e1fa548d865fa3b652d7a594bb14d31127f9361995`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
**Singleton Supercuspidal Selection (`Theorem thm:forward-formula`, `Corollary cor:supercuspidal-selection`):** Spectral-to-geometric and geometric-to-spectral $p$-adic Kuznetsov formulas over $\mathrm{PGL}_2(\mathbb{Q}_p)$ isolate singletons $\sigma$, separating quadratic twists via root numbers $\varepsilon(1/2,\sigma,\psi)=-\varepsilon(1/2,\sigma\otimes\eta,\psi)$.
**Exact Dihedral Formal Degrees & Congruence Indices (`Eq. def:euler-factors`, `Sec 1.1.3`):** Formal degrees $d_\sigma=(p-1)p^{r-1}$ ($c=2r$) and $\frac{p^2-1}{2}p^{r-1}$ ($c=2r+1$) divided by $\mathcal{L}_\pi(1)=1-p^{-1}$ yield exact integers $p^r$ and $\frac{p+1}{2}p^r$; congruence level indices obey $\nu(p^c)=p^{c-1}(p+1)$.
**Formal Verification:** Proved 20 zero-axiom Lean 4 theorems plus 413 zero-float Python checks covering formal-degree parity ratios, multiplicative congruence indices $\nu(p^c)$, Kloosterman unit permutations, and $12c\,S(d,c)\in\mathbb{Z}$ Dedekind integrality.

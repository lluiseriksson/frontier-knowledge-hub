# Sweep #8837 — Test-Free Propositional Dynamic Logic Lacks Craig Interpolation (`arXiv:2611.16759`, Cycle #609)

- **Date:** 2026-12-05
- **Paper:** *Propositional Dynamic Logic without tests does not have Craig Interpolation*, `arXiv:2611.16759` (`Modal & Dynamic Logics, Craig Interpolation & Semilinear Languages`)
- **Contribution:** [#8530 — `contributions/2026-12-05_pdl_test_free_no_interpolation/NOTE.md`](../contributions/2026-12-05_pdl_test_free_no_interpolation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-8867` | **Lemma ID:** `LEM-2026-12-05-333315968`
- **Verification:** **CLEAN PASS** — ZERO-FLOAT VERIFICATION: 166 exact Kripke-reachability and semilinear-execution checks PASS (`KRIPKE_MG_REACH_CHECKS`, `SEMILINEAR_LEN_CHECKS`); Lean 4.36.0 `PdlTestFreeNoInterpolation.lean` PASS (`THM_COUNT=20`, `BAD_AXIOMS=0`, `-DwarningAsError=true`) on `ovh-compute`. (SHA-256 `c985e3524394f45e174600ee0d4547b48d56598a1e4593740c07a8cdefe45813`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
**Explicit Unsatisfiable Pair with Common Vocabulary `{a, p}` (`Lemma l:unsat`):** Shows $\Gamma_1\cup\Gamma_2$ is unsatisfiable whereas full test-PDL interpolates via $[\{(p?;a)\}^*](p\to\langle a\rangle\top)$, proving Craig interpolation fails for test-free PDL.
**Semilinear Execution-Length Characterization (`d:excLen`, `l:testFreeSemiLinear`):** Every single-program test-free $L(\alpha)$ has a positive period $p\mathbb{N}\subseteq L(\alpha)$ whenever $0\in L(\alpha)$, excluding finite sets like $\{0\}$ and $\{0,2\}$.
**Formal Verification:** Proved 20 zero-axiom Lean 4 theorems plus 166 exact model-checker and reachability checks on $\mathcal{M}_{\mathcal{G}}$ verifying $\{a,p\}$-bisimulation $Z$ and depth-$j$ equivalence $m\equiv_j^{\{a,p\}} v_j$.

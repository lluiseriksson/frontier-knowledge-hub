# Sweep #8830 — Uniform NS & PC Linear Degree Lower Bounds via Support Budgets (`arXiv:2611.07280`, Cycle #602)

- **Date:** 2026-12-05
- **Paper:** *Degree profiles of uniform polynomial consequences: Linear lower bounds for Nullstellensatz and Polynomial Calculus*, `arXiv:2611.07280` (`Algebraic Proof Complexity, Nullstellensatz & Polynomial Calculus`)
- **Contribution:** [#8523 — `contributions/2026-12-05_ns_pc_linear_degree_profiles/NOTE.md`](../contributions/2026-12-05_ns_pc_linear_degree_profiles/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-8860` | **Lemma ID:** `LEM-2026-12-05-333315961`
- **Verification:** **CLEAN PASS** — ZERO-FLOAT VERIFICATION: 299 exact checks PASS (`SUPPORT_ONSET_PERIOD_CHECKS`, `LINEAR_INVERSION_CHECKS`, `CHAR_P_NILPOTENT_CHECKS`); Lean 4.36.0 `NsPcLinearDegreeProfiles.lean` PASS (`THM_COUNT=20`, `BAD_AXIOMS=0`, `-DwarningAsError=true`) on `ovh-compute`. (SHA-256 `906836a8e1ba3e86cad8b1a35e0298b581239f7b05d9ca297964634916ec8122`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
**Linear Degree Lower Bounds (`Section 1`):** Strengthens LICS 2008/2009 logarithmic bounds to optimal $\Omega(n)$ NS/PC degree lower bounds over characteristic $p>0$, classifying every uniform polynomial consequence into patterns $\mathrm{T}_1$–$\mathrm{T}_4$.
**Support Budget & Prime-Power Periodicity (`Section 1`):** Derivability becomes periodic with period $q=p^a\in(R(d),pR(d)]$ beyond linear onset $n>2R(d)$ where $R(d)=2kd+s+t$, capping retained label pools linearly at $2R(d)-1$ via nilpotent deletion functors.
**Formal Verification:** Proved 20 zero-axiom Lean 4 theorems plus 299 zero-float Python checks covering support-budget monotonicity, onset inversion, modular lift periodicity, and Pascal/nilpotent deletion identities over $\mathbb{F}_p[C_p]$.

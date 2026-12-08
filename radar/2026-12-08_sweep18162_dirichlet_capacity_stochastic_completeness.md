# Sweep #18162 — Dirichlet Capacity Stochastic Completeness (`arXiv:2612.07489`, Cycle #1490)

- **Date:** 2026-12-08
- **Paper:** *Analysis of Dirichlet Forms I: Stochastic Completeness*, `arXiv:2612.07489` (`Dirichlet Forms / Stochastic Completeness (math.PR)`)
- **Contribution:** [#16990 — `contributions/2026-12-08_dirichlet_capacity_stochastic_completeness/NOTE.md`](../contributions/2026-12-08_dirichlet_capacity_stochastic_completeness/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18192` | **Lemma ID:** `LEM-2026-12-08-333316849`
- **Verification:** **CLEAN PASS** — python -W error verify_dirichlet_capacity_completeness.py -> CHECKS=17, OVERALL: ALL PASS; lean -DwarningAsError=true DirichletCapacityCompleteness.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `38ff08f0518947af45106f3ba860392d52eb063bbd407cbd0c86f7cd7c7bf361`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Zero-order capacity criterion thm:full-capacity via integral of r / log(e + Cap_0^E(B_r(rho)))
Exact discrete series-resistance capacity (sum c_k^{-1})^{-1} <= shell energy V_{2r} under Beurling-Deny jump+local cutoff
Recovering Grigor'yan-Sturm-Folz quadratic exponential volume criterion cor:volume and truncated resolvent mass conservation

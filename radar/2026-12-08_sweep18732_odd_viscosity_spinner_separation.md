# Sweep #18732 — Odd-Viscosity Edge-Flow Stress, Additive Bath Attraction & Dry Spinner Coarsening (`arXiv:2612.09730`, Cycle #1615)

- **Date:** 2026-12-08
- **Paper:** *Coupled Odd Viscosity and Edge Flows Drive Phase Separation in Active Spinner Mixtures*, `arXiv:2612.09730` (`Non-Equilibrium Soft Matter, Chiral Active Fluids & Continuum Mechanics (cond-mat.soft)`)
- **Contribution:** [#17465 — `contributions/2026-12-08_odd_viscosity_spinner_separation/NOTE.md`](../contributions/2026-12-08_odd_viscosity_spinner_separation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18762` | **Lemma ID:** `LEM-2026-12-08-333316974`
- **Verification:** **CLEAN PASS** — python -W error verify_odd_viscosity_spinner_separation.py -> CHECKS=45/45, OVERALL: ALL PASS; lean -DwarningAsError=true OddViscositySpinnerSeparation.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `a06c568de76c8c10a022c0e30d1725ad1b410bd30e8d80c8cf122864bec08e2b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Q^3 rigid-disk dynamics verification confirming I = m*a^2/2, gamma_r = 4*gamma_t*a^2/3, and shifted 24-12 WCA polynomial factorization U(r) = eps*(2u - 1)^2 vanishing identically at r_c = 2^{1/12}*(2a)
Exact continuum 2D odd-viscosity boundary stress symmetry sigma_rr(R) = -p(inf) - eta_o*v_t(R)/R proving CCW/CW parity reversal and Model I-IV additive bath attraction F_all = F_2 + F_3 - F_4
Exact t^{1/3} domain coarsening volume law l_d^3 ~ D*t and confined shear-stripe instability aspect-ratio verification (L_y shrinking 30a -> 20a in L = 200a box)

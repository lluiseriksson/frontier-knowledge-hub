# Sweep #18687 — Sharp Moment Threshold a = 1/3 for 3D Vlasov-Poisson Nonuniqueness (`arXiv:2612.09784`, Cycle #1570)

- **Date:** 2026-12-08
- **Paper:** *Sharp nonuniqueness for the three-dimensional Vlasov--Poisson system*, `arXiv:2612.09784` (`Partial Differential Equations & Kinetic Theory / Vlasov-Poisson (math.AP)`)
- **Contribution:** [#17420 — `contributions/2026-12-08_vlasov_poisson_moment_nonuniqueness/NOTE.md`](../contributions/2026-12-08_vlasov_poisson_moment_nonuniqueness/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18717` | **Lemma ID:** `LEM-2026-12-08-333316929`
- **Verification:** **CLEAN PASS** — python -W error verify_vlasov_poisson_moment_nonuniqueness.py -> CHECKS=101/101, OVERALL: ALL PASS; lean -DwarningAsError=true VlasovPoissonMomentNonuniqueness.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `13d8174dec11b09614221df66ad6d58c6032d49e7cba56fed4ad3fed8a7803d5`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Q(sqrt(5)) verification of the Horst-Hunze integrability root 11p^2 - 24p + 9 = 0 giving p_+ = (12 + 3*sqrt(5))/11
Exact rational verification of sharp threshold a = 1/3 via Miot interpolation exponent 1 - 3/q_j -> 1 (q_j = 1 + k_j/3) vs nonuniqueness above 1/3
Exact geometric dipole gain cascade nu_j = nu_1 / prod G_i and Majda-Majda-Zheng 1D barycentric concentration invariant q_dot^2 = q*(1/2 - q)

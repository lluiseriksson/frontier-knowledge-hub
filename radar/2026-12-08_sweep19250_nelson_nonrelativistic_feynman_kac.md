# Sweep #19250 — Strong Heat-Semigroup Non-Relativistic Limit of the 2D Renormalized Nelson Model (`arXiv:2612.10928`, Cycle #1688)

- **Date:** 2026-12-08
- **Paper:** *Non-relativistic limit of ultraviolet renormalized semi-relativistic Nelson model*, `arXiv:2612.10928` (`Mathematical Physics, Quantum Field Theory & Stochastic Analysis (math-ph)`)
- **Contribution:** [#17859 — `contributions/2026-12-08_nelson_nonrelativistic_feynman_kac/NOTE.md`](../contributions/2026-12-08_nelson_nonrelativistic_feynman_kac/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19280` | **Lemma ID:** `LEM-2026-12-08-333317047`
- **Verification:** **CLEAN PASS** — python -W error verify_nelson_nonrelativistic_feynman_kac.py -> CHECKS=47/47, OVERALL: ALL PASS; lean -DwarningAsError=true NelsonNonrelativisticFeynmanKac.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `175c043fd19c14ae1a40b949e3d58507a9657c762d91c9bbef2d89f439cd841f`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact rational Pythagorean check of relativistic dispersion difference p^2/(2m) - (sqrt(c^2 p^2 + m^2 c^4) - m c^2) = T_rel^2 / (2 m c^2) <= p^4 / (8 m^3 c^2) and beta_c >= beta
Dyadic shell comparison confirming finite 2D renormalization counterterm E_infty < infty vs 3D divergence
Exact symmetric Fock CCR matrix check [a(f), a*(g)] = <f, g> and [H_f, a*(f)] = a*(omega f) up to n <= 4 alongside 20 Lean 4.36.0 theorems

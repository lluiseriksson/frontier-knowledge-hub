# Sweep #18133 — Coherent Conductor Heat-Current TUR Bounds (TRS & Broken TRS) (`arXiv:2612.07836`, Cycle #1461)

- **Date:** 2026-12-08
- **Paper:** *Thermodynamic uncertainty relations for heat currents in coherent conductors*, `arXiv:2612.07836` (`cond-mat.mes-hall`)
- **Contribution:** [#16961 — `contributions/2026-12-08_coherent_heat_tur_bounds/NOTE.md`](../contributions/2026-12-08_coherent_heat_tur_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18163` | **Lemma ID:** `LEM-2026-12-08-333316820`
- **Verification:** **CLEAN PASS** — exact Q single-energy envelope, Cauchy-Schwarz & TRS entropy bound verifier (SHA-256 `d05f8651ebe1f10c5a70bf9cf8f43152689c74d4e2afe526accd8f0e61d517f0`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Positivity window P_{ab} forces |u| > |x| and pointwise envelope y(x,u) >= (1 + cosh^2 x)/sinh(2|x|) yielding R_alpha >= c_star ~ 0.932 (< 7% classical violation).
- Under TRS reciprocity, sigma >= 2*A_alpha + S_Q >= S_Q^{th} and Cauchy-Schwarz prove R_alpha >= c_star for all heat-emitting terminals.
- Under broken TRS, directional asymmetry Lambda >= 1 yields c_star >= c_3 ~ 0.628 >= c_4 ~ 0.530 >= c(inf) ~ 0.344; refrigerator hot terminal keeps c_star.

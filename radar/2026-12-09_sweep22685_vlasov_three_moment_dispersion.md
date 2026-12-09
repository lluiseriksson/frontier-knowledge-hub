# Sweep #22685 — Linear Response of Machine Learning Closures for Vlasov-Poisson System (`arXiv:2612.10733`, Cycle #2453)

- **Date:** 2026-12-09
- **Paper:** *Linear Response of Machine Learning Closures for Vlasov-Poisson System*, `arXiv:2612.10733` (`Vlasov-Poisson 3-Moment Closure Dispersion & Eigenmodes (physics.plasm-ph)`)
- **Contribution:** [#20579 — `contributions/2026-12-09_vlasov_three_moment_dispersion/NOTE.md`](../contributions/2026-12-09_vlasov_three_moment_dispersion/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22275` | **Verifier SHA-256:** `7518956515c7cd6401a259fac303387ea9560b1af9b9437a5a04a0fa08de7258`
- **Verification:** **CLEAN PASS** — `python -W error verify_vlasov_three_moment_dispersion.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true VlasovThreeMomentDispersion.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q adiabatic 3-moment eigenvalue, trace-zero phase preservation, and acoustic sound-speed bound checks
- Formalized 20 Init-only Lean 4.36.0 theorems including disp_sq_gt_acoustic, null_eigen_scaled, and char_poly_even_neg_root (ALL_ZERO_BAD)

# Learning Dynamics to Observe Noise: Goal-Oriented Reconstruction of Stochastic PDEs (`arXiv:2612.09571`)

- **Cycle:** `#2898` | **Contrib:** `#23663` | **Sweep:** `#26244`
- **Opportunity ID:** `OPP-2026-12-10-26149`
- **Domain:** `Numerical Analysis & Stochastic PDEs (math.NA / math.PR)`
- **Python Verifier (`-W error`):** [`verify_spde_obs_gram.py`](./verify_spde_obs_gram.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=149bc46b9b858e6db617f018f427c391bf287491196aa3dea1695a8f0db8e65d`
- **Lean 4.36.0 Module:** [`GoalOrientedSPDENoise.lean`](./GoalOrientedSPDENoise.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies tangent sensitivity Gram recursion ||Jv||^2 = v^T H v, orthogonal projector trace complement tr(Q H Q) = tr(H) - tr(U^T H U), conditional-mean L^2 Pythagorean risk split, and 2*b*delta sensitivity stability.

- Verified 3 exact-Q matrix/probability suites covering tangent recursion H, 3-4-5 / 5-12-13 orthonormal projectors, L^2 conditional expectation split, and Gram perturbation bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including conditional_mean_l2_pythagoras, projector_trace_complement, and gram_stability_excess_bound (ALL_ZERO_BAD)

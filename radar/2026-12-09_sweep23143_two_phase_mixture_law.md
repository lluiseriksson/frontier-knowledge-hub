# Sweep #23143 — Operator inference reduced order model for two-phase free-surface flows (`arXiv:2612.10711`, Cycle #2467)

- **Date:** 2026-12-09
- **Paper:** *Operator inference reduced order model for two-phase free-surface flows*, `arXiv:2612.10711` (`Two-Phase Free-Surface Operator Inference & Mixture Laws (physics.flu-dyn)`)
- **Contribution:** [#20972 — `contributions/2026-12-09_two_phase_mixture_law/NOTE.md`](../contributions/2026-12-09_two_phase_mixture_law/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22669` | **Verifier SHA-256:** `12d43495f2831a89ab0e569363ba025fbb968b2dcbf83517e747e2711b3f7034`
- **Verification:** **CLEAN PASS** — `python -W error verify_two_phase_mixture_law.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TwoPhaseMixtureLaw.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q mixture density/viscosity convex hull interpolation, domain boundary flux partition, and bilinear ROM homogeneity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including mixture_form_equiv, mix_lower_bound, and mix_upper_bound (ALL_ZERO_BAD)

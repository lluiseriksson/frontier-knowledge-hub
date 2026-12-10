# Sweep #25211 — Revised nuclear charge radii of lead isotopes from improved atomic isotope-shift factors (`arXiv:2612.09964`, Cycle #2755)

- **Date:** 2026-12-09
- **Paper:** *Revised nuclear charge radii of lead isotopes from improved atomic isotope-shift factors*, `arXiv:2612.09964` (`Atomic & Nuclear Physics, Lead Isotope-Shift King Plot Linearity (physics.atom-ph, nucl-th)`)
- **Contribution:** [#22775 — `contributions/2026-12-09_lead_isotope_king_plot_linearity/NOTE.md`](../contributions/2026-12-09_lead_isotope_king_plot_linearity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25116` | **Verifier SHA-256:** `0513b8e575b7c37f9c46bd3cb803e521eb2cdb92e015a09c6b73568fd7428d1c`
- **Verification:** **CLEAN PASS** — `python -W error verify_lead_isotope_king.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LeadIsotopeKingPlot.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering 3x3 King-plot collinearity over Pb isotopes 204/206/207/208, inverse-mass telescoping (-1/10608), and 283.3nm k_MS=-264
- Formalized 20 Init-only Lean 4.36.0 theorems including det3King_collinear_line, kingSlopeCleared_normalized_vanishes, and muDiff_telescope (ALL_ZERO_BAD)

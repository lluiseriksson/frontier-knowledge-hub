# Social Segregation: On the Elegant Modeling Approach of Thomas Schelling (`arXiv:2612.09219`)

- **Cycle:** `#3041` | **Contrib:** `#24556` | **Sweep:** `#27277`
- **Opportunity ID:** `OPP-2026-12-10-27182`
- **Domain:** `Physics & Quantitative Sociology (physics.soc-ph)`
- **Python Verifier (`-W error`):** [`verify_schelling_model.py`](./verify_schelling_model.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a046cba914bdf5e0654ca73348044f1b610bb52361e9bed36f22f8a4e20137ec`
- **Lean 4.36.0 Module:** [`SchellingSegregationModel.lean`](./SchellingSegregationModel.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies linear threshold schedule h_i^R = h_max^R*(1 - (i-1)/N_R) eq:linsch, uniform density integral inverse identity int_{h(x)}^{h_max} P(h)dh = x eq:hRhB / eq:linschP, and coupled club fixed-point equilibrium eq:fRX / eq:fBY.

- Verified 3 exact-Q equilibrium suites covering Schelling schedule spacing, cumulative tolerance density inversion, and fixed-point club populations
- Formalized 20 Init-only Lean 4.36.0 theorems including uniform_integral_inverse, schedule_step_gap_nat, and tolerance_margin_complement (ALL_ZERO_BAD)

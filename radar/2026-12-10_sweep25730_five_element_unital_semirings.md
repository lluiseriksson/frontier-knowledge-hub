# Sweep #25730 — Identity bases for five-element unital semirings (`arXiv:2612.09819`, Cycle #2829)

- **Date:** 2026-12-10
- **Paper:** *Identity bases for five-element unital semirings*, `arXiv:2612.09819` (`Universal Algebra & Semiring Varieties, Identity Bases (math.RA)`)
- **Contribution:** [#23219 — `contributions/2026-12-10_five_element_unital_semirings/NOTE.md`](../contributions/2026-12-10_five_element_unital_semirings/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25635` | **Verifier SHA-256:** `c89692e981fd465ab74692ca2b0dffe1fe4997f27b3457ed4379f1544d591a73`
- **Verification:** **CLEAN PASS** — `python -W error verify_five_element_semirings.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FiveElementSemirings.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering the 295-type FB/NFB x idempotent partition, cycle distinct-variable lower bounds ceil(n/2), and prefix-word rewrite confluence
- Formalized 20 Init-only Lean 4.36.0 theorems including full_lattice_balance, cycle_axiom_bound_ge_three, cycle_axiom_double_ge, and prefix_band_square_idem (ALL_ZERO_BAD)

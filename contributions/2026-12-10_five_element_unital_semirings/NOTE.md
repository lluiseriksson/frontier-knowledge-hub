# Identity bases for five-element unital semirings (`arXiv:2612.09819`)

- **Cycle:** `#2829` | **Contrib:** `#23219` | **Sweep:** `#25730`
- **Opportunity ID:** `OPP-2026-12-10-25635`
- **Domain:** `Universal Algebra & Semiring Varieties, Identity Bases (math.RA)`
- **Python Verifier (`-W error`):** [`verify_five_element_semirings.py`](./verify_five_element_semirings.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c89692e981fd465ab74692ca2b0dffe1fe4997f27b3457ed4379f1544d591a73`
- **Lean 4.36.0 Module:** [`FiveElementSemirings.lean`](./FiveElementSemirings.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies the 295 five-element unital semiring lattice (118+31 idempotent, 141+5 non-idempotent), cycle-axiom variable bound ceil(n/2) >= 3 for n >= 5, and prefix-word monoid reductions.

- Verified 3 exact-Q suites covering the 295-type FB/NFB x idempotent partition, cycle distinct-variable lower bounds ceil(n/2), and prefix-word rewrite confluence
- Formalized 20 Init-only Lean 4.36.0 theorems including full_lattice_balance, cycle_axiom_bound_ge_three, cycle_axiom_double_ge, and prefix_band_square_idem (ALL_ZERO_BAD)

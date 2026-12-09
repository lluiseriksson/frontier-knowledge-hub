# declarativeNetRequest is Turing-complete (`arXiv:2612.11089`)

- **Cycle:** `#2291` | **Contrib:** `#19637` | **Sweep:** `#21633`
- **Opportunity ID:** `OPP-2026-12-09-21663`
- **Domain:** `Browser Rule Engines & Turing Completeness (cs.PL, cs.CC)`
- **Python Verifier (`-W error`):** [`verify_dnr_turing_rule_bounds.py`](./verify_dnr_turing_rule_bounds.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=41da9a4e9fc32b453f4d4f3823e7b3987f1a159d73f6826bc1343d8f94c25a60`
- **Lean 4.36.0 Module:** [`lean/DnrTuringRuleBounds.lean`](./lean/DnrTuringRuleBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies DNR Turing simulation rule budget 2*|Q|*|Gamma| >= 4 for UTM alphabets and exact non-blank tape cell conservation l + 1 + r under L/R head steps.

- Verified 3 exact deterministic TM rule-budget and tape-window step trajectories
- Formalized 20 Init-only Lean 4.36.0 theorems including tmRuleBudget_utm_le, stepRight_conserves, and stepLeft_conserves (ALL_ZERO_BAD)

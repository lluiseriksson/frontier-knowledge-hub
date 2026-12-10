# Logical consequence and essential incompleteness in recursion categories (`arXiv:2612.09351`)

- **Cycle:** `#2986` | **Contrib:** `#24131` | **Sweep:** `#26777`
- **Opportunity ID:** `OPP-2026-12-10-26682`
- **Domain:** `Logic & Category Theory (math.LO; math.CT)`
- **Python Verifier (`-W error`):** [`verify_recursion_cat_logic.py`](./verify_recursion_cat_logic.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=3b4182a4a8e743d81ac61c4f347074009ab25cd05db94aa696028ebe6699a55f`
- **Lean 4.36.0 Module:** [`RecursionCatLogic.lean`](./RecursionCatLogic.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies syntactic free-variable list membership and deletion identities mem(x, del(y, w)) = (x != y) && mem(x, w), three-point fork cosheaf compatibility eq:fork-turing-check, split restriction idempotents e o e = e, and quantifier admissibility pullback eq:admissibility-subobjects.

- Verified 3 exact constructive suites covering recursive list membership/deletion, three-point fork equalizer sections, and Boolean quantifier pullback/idempotence
- Formalized 20 Init-only Lean 4.36.0 theorems including memB_append, memB_del_diff, and split_idempotent_compose (ALL_ZERO_BAD)

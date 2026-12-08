# Credit Without Context: Rethinking Execution Accuracy in Retrieval-Augmented Text-to-SQL (`arXiv:2612.11688`)

- **Cycle:** `#2101` | **Contrib:** `#18767` | **Sweep:** `#20553`
- **Opportunity ID:** `OPP-2026-12-08-20583`
- **Domain:** `Retrieval-Augmented Text-to-SQL & Groundedness (cs.IR, cs.AI, cs.DB)`
- **Python Verifier (`-W error`):** [`verify_grounded_sql_unfaithfulness_gap.py`](./verify_grounded_sql_unfaithfulness_gap.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=564e881eadd40ec759158c5c843347c06b9605c5bbbb3f96d22b88c7f728968d`
- **Lean 4.36.0 Module:** [`lean/GroundedSqlUnfaithfulnessGap.lean`](./lean/GroundedSqlUnfaithfulnessGap.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies grounded data-match implication GDM(c) <= dm(c) and exact unfaithfulness rate decomposition U in [0, mean(dm)].

- Verified 3 exact-Q evaluation cohorts confirming pointwise unfaithfulness dm - GDM in {0, 1} and mean gap conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including gdmBit_le_dm, gdmBit_le_one, and unfaithGap_le_dm (ALL_ZERO_BAD)

# Sweep #20553 — Credit Without Context: Rethinking Execution Accuracy in Retrieval-Augmented Text-to-SQL (`arXiv:2612.11688`, Cycle #2101)

- **Date:** 2026-12-08
- **Paper:** *Credit Without Context: Rethinking Execution Accuracy in Retrieval-Augmented Text-to-SQL*, `arXiv:2612.11688` (`Retrieval-Augmented Text-to-SQL & Groundedness (cs.IR, cs.AI, cs.DB)`)
- **Contribution:** [#18767 — `contributions/2026-12-08_grounded_sql_unfaithfulness_gap/NOTE.md`](../contributions/2026-12-08_grounded_sql_unfaithfulness_gap/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20583` | **Verifier SHA-256:** `564e881eadd40ec759158c5c843347c06b9605c5bbbb3f96d22b88c7f728968d`
- **Verification:** **CLEAN PASS** — `python -W error verify_grounded_sql_unfaithfulness_gap.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GroundedSqlUnfaithfulnessGap.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q evaluation cohorts confirming pointwise unfaithfulness dm - GDM in {0, 1} and mean gap conservation
- Formalized 20 Init-only Lean 4.36.0 theorems including gdmBit_le_dm, gdmBit_le_one, and unfaithGap_le_dm (ALL_ZERO_BAD)

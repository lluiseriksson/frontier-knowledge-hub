# Sweep #20075 — Beyond Error Detection: Uncertainty Reveals Repairability at Tool-Selection Boundaries (`arXiv:2612.11599`, Cycle #2068)

- **Date:** 2026-12-08
- **Paper:** *Beyond Error Detection: Uncertainty Reveals Repairability at Tool-Selection Boundaries*, `arXiv:2612.11599` (`Tool-Selection Repairability & Spend Conservation (cs.AI)`)
- **Contribution:** [#18579 — `contributions/2026-12-08_tool_selection_repair_net_mass/NOTE.md`](../contributions/2026-12-08_tool_selection_repair_net_mass/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20105` | **Verifier SHA-256:** `e9bd27442b80d824e0715f980074dc3dc052441ce2c554c5b66b3f5306555ff8`
- **Verification:** **CLEAN PASS** — `python -W error verify_tool_selection_repair_net_mass.py` -> `CHECKS=8`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ToolSelectionRepairNetMass.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 8 exact-Q region mass balances, mutual exclusivity R*D=0, token spend partitions, and RetainedGain in [0, 1]
- Formalized 20 Init-only Lean 4.36.0 theorems including indR_mul_indD_zero, ind_conservation_01, and spendSaveSum_eq_total (ALL_ZERO_BAD)

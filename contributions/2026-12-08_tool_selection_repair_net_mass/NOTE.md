# Beyond Error Detection: Uncertainty Reveals Repairability at Tool-Selection Boundaries (`arXiv:2612.11599`)

- **Cycle:** `#2068` | **Contrib:** `#18579` | **Sweep:** `#20075`
- **Opportunity ID:** `OPP-2026-12-08-20105`
- **Domain:** `Tool-Selection Repairability & Spend Conservation (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_tool_selection_repair_net_mass.py`](./verify_tool_selection_repair_net_mass.py) — `CHECKS=8`, `OVERALL: ALL PASS`, `CERT_SHA256=e9bd27442b80d824e0715f980074dc3dc052441ce2c554c5b66b3f5306555ff8`
- **Lean 4.36.0 Module:** [`lean/ToolSelectionRepairNetMass.lean`](./lean/ToolSelectionRepairNetMass.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies repair/regression mutual exclusion R*D=0, Net(Q)=m_R-m_D=mean(C_s-C_b) conservation, and Spend+Saving=1 partition.

- Verified 8 exact-Q region mass balances, mutual exclusivity R*D=0, token spend partitions, and RetainedGain in [0, 1]
- Formalized 20 Init-only Lean 4.36.0 theorems including indR_mul_indD_zero, ind_conservation_01, and spendSaveSum_eq_total (ALL_ZERO_BAD)

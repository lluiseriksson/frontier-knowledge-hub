# Cycle #2068 — Tool-Selection Repairability Net Mass Conservation & Token Spend Bounds (`arXiv:2612.11599`)

- **Paper:** Wenrui Xu, *Beyond Error Detection: Uncertainty Reveals Repairability at Tool-Selection Boundaries*, [`arXiv:2612.11599`](https://arxiv.org/abs/2612.11599) (`cs.AI`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_tool_selection_repair_net_mass.py`](./verify_tool_selection_repair_net_mass.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/ToolSelectionRepairNetMass.lean`](./lean/ToolSelectionRepairNetMass.lean)

## Verified Core Results
1. **Repair vs Damage Mass Conservation (`eq:region-masses`):** Exact verification that `R = 1[C_b=0, C_s=1]` and `D = 1[C_b=1, C_s=0]` are mutually exclusive (`R * D = 0`) and obey exact difference identity `Net(Q) = m_R(Q) - m_D(Q) = mean(C_s) - mean(C_b)`.
2. **Token Spend + Saving Partition & Retained Gain (`eq:appendix-token-spend`, `eq:appendix-retained-gain`):** Exact checks on `Spend + Saving = 1` in `[0, 1]` and convex gain bounds whenever `Acc_base <= Acc_policy <= Acc_always`.

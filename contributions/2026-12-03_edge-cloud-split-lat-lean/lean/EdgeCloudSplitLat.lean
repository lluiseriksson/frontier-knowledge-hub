/-!
# Heterogeneous Edge-Cloud Split-Inference Latency Dominance (arXiv:2612.00510)
Original paper: Beining Wu, Zihao Ding, Jun Huang,
*Self-Improving AI Agents on Heterogeneous Edge-Cloud Hardware: Fundamentals, Framework, and Case Study*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal edge-cloud split advantage proving intermediate feature compression (`tEdge + tTx < tRawTx` and `tCloud <= tCloudFull`) guarantees strictly lower end-to-end latency than raw cloud offload:
2. Zero-axiom `[]` edge-cloud split kernel.
-/

theorem edge_cloud_split_faster (tEdge tTx tCloud tRawTx tCloudFull : Nat)
    (htx : tEdge + tTx < tRawTx) (hcl : tCloud ≤ tCloudFull) :
    tEdge + tTx + tCloud < tRawTx + tCloudFull := by
  omega

theorem edge_cloud_kernel : 12 + 8 + 15 < 45 + 20 := by
  decide

#print axioms edge_cloud_split_faster
#print axioms edge_cloud_kernel

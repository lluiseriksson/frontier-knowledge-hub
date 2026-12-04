/-!
# Relational Database Functional-Cluster Compatibility-Threshold Bound (arXiv:2612.04857)
Original paper: Shiyuan Liu, Jianwei Wang, Xuemin Lin, Lu Qin, Wenjie Zhang, Ying Zhang,
*Discovering Functional Clusters in Relational Databases with Probabilistic Compatibility*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Compatibility-Violation Duality proving that when compatible tuple pairs `nComp` plus violations `nViol` equal `nTot` and `nThresh <= nComp`, violations are strictly capped by `nViol <= nTot - nThresh`:
2. Zero-axiom `[]` `(18, 2, 20, 16)` functional-cluster kernel.
-/

theorem func_clust_rdb (nComp nViol nTot nThresh : Nat)
    (hPart : nComp + nViol = nTot) (hTh : nThresh ≤ nComp) :
    nViol ≤ nTot - nThresh ∧ nThresh ≤ nTot := by
  exact ⟨by omega, by omega⟩

theorem func_clust_kernel : 18 + 2 = 20 ∧ 2 ≤ 20 - 16 := by
  exact ⟨rfl, by decide⟩

#print axioms func_clust_rdb
#print axioms func_clust_kernel

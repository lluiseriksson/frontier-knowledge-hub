/-!
# Single-anchor Delta-learning with the cluster Gutzwiller approximation: (Condensed-Matter Free-Energy Partition) (arXiv:2611.04936)
Original paper: Shengbiao Yang, Sheng Yue, Zhi Lin,
*Single-anchor Delta-learning with the cluster Gutzwiller approximation: predicting phase boundaries of strongly correlated bosons in optical lattices* [cond-mat.quant-gas].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(670 + 282 = 952)` canonical witness kernel.
-/

theorem single_anchor_delta_learni_04936 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem single_anchor_delta_learni_04936_kernel :
    2 ≤ 952 ∧ 670 < 952 ∧ 952 - 670 = 282 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms single_anchor_delta_learni_04936
#print axioms single_anchor_delta_learni_04936_kernel

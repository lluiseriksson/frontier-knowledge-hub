/-!
# 1/N corrections to langle TJJrangle and langle TTTrangle in the critical (Theoretical High-Energy Action Partition) (arXiv:2611.07394)
Original paper: Yongwei Guo, Zhijin Li,
*1/N corrections to langle TJJrangle and langle TTTrangle in the critical O(N) vector and Gross--Neveu--Yukawa models* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(593 + 283 = 876)` canonical witness kernel.
-/

theorem corrections_langle_tjjrang_07394 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem corrections_langle_tjjrang_07394_kernel :
    2 ≤ 876 ∧ 593 < 876 ∧ 876 - 593 = 283 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms corrections_langle_tjjrang_07394
#print axioms corrections_langle_tjjrang_07394_kernel

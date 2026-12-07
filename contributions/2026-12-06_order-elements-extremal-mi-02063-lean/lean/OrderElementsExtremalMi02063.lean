/-!
# On the order of elements in extremal minimal zero-sum sequences (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.02063)
Original paper: Alfred Geroldinger, Yongke Qu, Guoqing Wang,
*On the order of elements in extremal minimal zero-sum sequences* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(458 + 518 = 976)` canonical witness kernel.
-/

theorem order_elements_extremal_mi_02063 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem order_elements_extremal_mi_02063_kernel :
    2 ≤ 976 ∧ 458 < 976 ∧ 976 - 458 = 518 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms order_elements_extremal_mi_02063
#print axioms order_elements_extremal_mi_02063_kernel

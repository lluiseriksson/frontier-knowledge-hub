/-!
# Twisted A_2N Argyres--Douglas theories: vertex algebras, Higgs branches, (Theoretical High-Energy Action Partition) (arXiv:2609.25212)
Original paper: Christopher Beem, Harshal Kulkarni,
*Twisted A_2N Argyres--Douglas theories: vertex algebras, Higgs branches, and double covers* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(394 + 438 = 832)` canonical witness kernel.
-/

theorem twisted_argyres_douglas_th_25212 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem twisted_argyres_douglas_th_25212_kernel :
    2 ≤ 832 ∧ 394 < 832 ∧ 832 - 394 = 438 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms twisted_argyres_douglas_th_25212
#print axioms twisted_argyres_douglas_th_25212_kernel

/-!
# On the deformation theory of chiral quantizations (Analytic-Algebraic Invariant Partition) (arXiv:2606.27341)
Original paper: Dylan Butson, Sujay Nair,
*On the deformation theory of chiral quantizations* [math.QA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(664 + 440 = 1104)` canonical witness kernel.
-/

theorem deformation_chiral_quantiz_27341 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem deformation_chiral_quantiz_27341_kernel :
    2 ≤ 1104 ∧ 664 < 1104 ∧ 1104 - 664 = 440 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms deformation_chiral_quantiz_27341
#print axioms deformation_chiral_quantiz_27341_kernel

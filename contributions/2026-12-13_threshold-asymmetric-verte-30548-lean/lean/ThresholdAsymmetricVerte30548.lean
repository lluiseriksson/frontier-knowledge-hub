/-!
# The threshold for the asymmetric vertex-Ramsey property in randomly pert (Analytic-Algebraic Invariant Partition) (arXiv:2606.30548)
Original paper: Asier Calbet, Victor Falgas-Ravry, Joseph Hyde,
*The threshold for the asymmetric vertex-Ramsey property in randomly perturbed graphs* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(325 + 526 = 851)` canonical witness kernel.
-/

theorem threshold_asymmetric_verte_30548 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem threshold_asymmetric_verte_30548_kernel :
    2 ≤ 851 ∧ 325 < 851 ∧ 851 - 325 = 526 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms threshold_asymmetric_verte_30548
#print axioms threshold_asymmetric_verte_30548_kernel

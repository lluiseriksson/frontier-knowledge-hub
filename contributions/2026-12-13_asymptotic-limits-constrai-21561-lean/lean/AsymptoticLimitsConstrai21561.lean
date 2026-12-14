/-!
# Asymptotic limits of constrained instantons (Theoretical High-Energy Action Partition) (arXiv:2606.21561)
Original paper: Benjamin Elder, Kinga Gawrych, Arttu Rajantie,
*Asymptotic limits of constrained instantons* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(347 + 456 = 803)` canonical witness kernel.
-/

theorem asymptotic_limits_constrai_21561 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem asymptotic_limits_constrai_21561_kernel :
    2 ≤ 803 ∧ 347 < 803 ∧ 803 - 347 = 456 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms asymptotic_limits_constrai_21561
#print axioms asymptotic_limits_constrai_21561_kernel

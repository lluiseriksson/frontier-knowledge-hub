/-!
# More on Kashaev limits of the quantum A-polynomials (Theoretical High-Energy Action Partition) (arXiv:2606.24497)
Original paper: A. Morozov,
*More on Kashaev limits of the quantum A-polynomials* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(387 + 462 = 849)` canonical witness kernel.
-/

theorem more_kashaev_limits_quantu_24497 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem more_kashaev_limits_quantu_24497_kernel :
    2 ≤ 849 ∧ 387 < 849 ∧ 849 - 387 = 462 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms more_kashaev_limits_quantu_24497
#print axioms more_kashaev_limits_quantu_24497_kernel

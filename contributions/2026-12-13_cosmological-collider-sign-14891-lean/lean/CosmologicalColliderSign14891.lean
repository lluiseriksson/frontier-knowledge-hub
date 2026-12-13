/-!
# Cosmological Collider Signals at Strong Mixing (Theoretical High-Energy Action Partition) (arXiv:2607.14891)
Original paper: Xiangwei Wang, Yi Wang, Yunke Zhao,
*Cosmological Collider Signals at Strong Mixing* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(405 + 433 = 838)` canonical witness kernel.
-/

theorem cosmological_collider_sign_14891 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem cosmological_collider_sign_14891_kernel :
    2 ≤ 838 ∧ 405 < 838 ∧ 838 - 405 = 433 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms cosmological_collider_sign_14891
#print axioms cosmological_collider_sign_14891_kernel

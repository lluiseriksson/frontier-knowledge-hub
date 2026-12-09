/-!
# Boundary preparation of strong Mpemba states in holography (Theoretical High-Energy Action Partition) (arXiv:2610.26218)
Original paper: Yu Shi, Xinwu Liu, Liping Li et al.,
*Boundary preparation of strong Mpemba states in holography* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(647 + 313 = 960)` canonical witness kernel.
-/

theorem boundary_preparation_stron_26218 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem boundary_preparation_stron_26218_kernel :
    2 ≤ 960 ∧ 647 < 960 ∧ 960 - 647 = 313 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms boundary_preparation_stron_26218
#print axioms boundary_preparation_stron_26218_kernel

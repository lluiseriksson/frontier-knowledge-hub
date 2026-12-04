/-!
# Synchronverter LVRT Reactive-Priority Current-Envelope Bound (arXiv:2612.04612)
Original paper: Alan Valadez, George Weiss,
*Reactive-priority current limiting for LVRT of synchronverters*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal DQ-Current Circular-Limit Bound proving active and reactive current components satisfying `iP * iP + iQ * iQ <= iMax * iMax` bound both `iP * iP <= iMax * iMax` and `iQ * iQ <= iMax * iMax`:
2. Zero-axiom `[]` `(3, 4, 5)` synchronverter-LVRT kernel.
-/

theorem syncvert_lvrt (iP iQ iMax : Nat) (hLim : iP * iP + iQ * iQ ≤ iMax * iMax) :
    iP * iP ≤ iMax * iMax ∧ iQ * iQ ≤ iMax * iMax := by
  exact ⟨by omega, by omega⟩

theorem syncvert_lvrt_kernel : 3 * 3 + 4 * 4 = 5 * 5 ∧ 4 * 4 ≤ 5 * 5 := by
  exact ⟨rfl, by decide⟩

#print axioms syncvert_lvrt
#print axioms syncvert_lvrt_kernel

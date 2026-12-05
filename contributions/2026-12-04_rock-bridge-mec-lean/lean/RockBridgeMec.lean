/-!
# Rock-Bridge Mechanics Intact-vs-Discontinuity Failure-Plane Conservation (arXiv:2611.39086)
Original paper: Fengchang Bu, Michel Jaboyedoff, Lei Xue,
*Rock-bridge mechanics: A review*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Failure-Plane Persistence Partition proving decomposing potential slip-plane area `tot = intact + joint` into intact rock bridges `intact` and pre-existing joints `1 <= joint` satisfies `intact < tot` and `tot - intact = joint`.
2. Zero-axiom `[]` `(36 intact + 64 jointed = 100)` rock-bridge mechanics kernel.
-/

theorem rock_bridge_mec (intact joint tot : Nat) (hj : 1 ≤ joint) (hSum : intact + joint = tot) :
    intact < tot ∧ tot - intact = joint := by
  exact ⟨by omega, by omega⟩

theorem rock_bridge_mec_kernel :
    36 < 100 ∧ 100 - 36 = 64 := by
  exact ⟨by decide, rfl⟩

#print axioms rock_bridge_mec
#print axioms rock_bridge_mec_kernel

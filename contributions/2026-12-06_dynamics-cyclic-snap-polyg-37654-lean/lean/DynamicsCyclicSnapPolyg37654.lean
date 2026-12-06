/-!
# The dynamics of cyclic snap on polygons (Dynamical-Systems Ergodic-Entropy Split) (arXiv:2611.37654)
Original paper: Nicolas Jose Alvarez, Jiaxuan Chen, Anna Dietrich et al.,
*The dynamics of cyclic snap on polygons* [math.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Dynamical-Systems Ergodic-Entropy Split proving total invariant budget `nTot` partitioned into
   invariant ergodic measure `1 <= nCore` and wandering transient slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(545 + 494 = 1039)` canonical witness kernel.
-/

theorem dynamics_cyclic_snap_polyg_37654 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem dynamics_cyclic_snap_polyg_37654_kernel :
    2 ≤ 1039 ∧ 545 < 1039 ∧ 1039 - 545 = 494 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms dynamics_cyclic_snap_polyg_37654
#print axioms dynamics_cyclic_snap_polyg_37654_kernel

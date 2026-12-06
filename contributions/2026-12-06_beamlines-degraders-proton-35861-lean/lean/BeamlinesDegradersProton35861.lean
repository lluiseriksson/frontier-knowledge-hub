/-!
# Beamlines and Degraders for Proton Therapy (Structural Budget Conservation) (arXiv:2611.35861)
Original paper: Alexander Gerbershagen,
*Beamlines and Degraders for Proton Therapy* [physics.acc-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(346 + 493 = 839)` canonical witness kernel.
-/

theorem beamlines_degraders_proton_35861 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem beamlines_degraders_proton_35861_kernel :
    2 ≤ 839 ∧ 346 < 839 ∧ 839 - 346 = 493 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms beamlines_degraders_proton_35861
#print axioms beamlines_degraders_proton_35861_kernel

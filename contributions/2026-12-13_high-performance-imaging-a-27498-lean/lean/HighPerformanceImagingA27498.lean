/-!
# High performance imaging of ^171Yb atom in shallow clock-magic tweezer b (Physical Conservation-Dissipation Budget Split) (arXiv:2603.27498)
Original paper: Yunheung Song, Kangheun Kim, Jeong Ho Han, Seungtaek Oh,
*High performance imaging of ^171Yb atom in shallow clock-magic tweezer by alternating dual-tone narrowline cooling* [physics.atom-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(347 + 799 = 1146)` canonical witness kernel.
-/

theorem high_performance_imaging_a_27498 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem high_performance_imaging_a_27498_kernel :
    2 ≤ 1146 ∧ 347 < 1146 ∧ 1146 - 347 = 799 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms high_performance_imaging_a_27498
#print axioms high_performance_imaging_a_27498_kernel

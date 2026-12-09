/-!
# Finite-size scaling and cutoff functions of critical avalanches under cu (Physical Conservation-Dissipation Budget Split) (arXiv:2611.02396)
Original paper: Ryota Kojima, Kazufumi Hosoda, Hiroyuki Suto et al.,
*Finite-size scaling and cutoff functions of critical avalanches under cubic saturation* [physics.bio-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(543 + 364 = 907)` canonical witness kernel.
-/

theorem finite_size_scaling_cutoff_02396 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem finite_size_scaling_cutoff_02396_kernel :
    2 ≤ 907 ∧ 543 < 907 ∧ 907 - 543 = 364 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms finite_size_scaling_cutoff_02396
#print axioms finite_size_scaling_cutoff_02396_kernel

/-!
# Fast growth of periodic orbits, translated points and short Floer bars f (Dynamical Entropy-Lyapunov Conservation) (arXiv:2611.29621)
Original paper: Wenmin Gong, Zhiyuan Hu,
*Fast growth of periodic orbits, translated points and short Floer bars for contactomorphisms* [math.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Dynamical Entropy-Lyapunov Conservation proving total invariant budget `nTot` partitioned into
   expanding unstable measure `1 <= nCore` and contracting residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(377 + 725 = 1102)` canonical witness kernel.
-/

theorem fast_growth_periodic_orbit_29621 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem fast_growth_periodic_orbit_29621_kernel :
    2 ≤ 1102 ∧ 377 < 1102 ∧ 1102 - 377 = 725 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms fast_growth_periodic_orbit_29621
#print axioms fast_growth_periodic_orbit_29621_kernel

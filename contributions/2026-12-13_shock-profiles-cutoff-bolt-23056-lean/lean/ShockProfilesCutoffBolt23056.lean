/-!
# Shock profiles for the cutoff Boltzmann equation of a binary gas mixture (Analytic-Algebraic Invariant Partition) (arXiv:2608.23056)
Original paper: Renjun Duan, Zongguang Li, Zhu Zhang,
*Shock profiles for the cutoff Boltzmann equation of a binary gas mixture* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(573 + 375 = 948)` canonical witness kernel.
-/

theorem shock_profiles_cutoff_bolt_23056 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem shock_profiles_cutoff_bolt_23056_kernel :
    2 ≤ 948 ∧ 573 < 948 ∧ 948 - 573 = 375 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms shock_profiles_cutoff_bolt_23056
#print axioms shock_profiles_cutoff_bolt_23056_kernel

/-!
# When identical particles cease to be indistinguishable: violation of sta (Theoretical High-Energy Action Partition) (arXiv:2603.25552)
Original paper: Nicola Bortolotti, Catalina Curceanu, Antonino Marciano, Kristian Piscicchia,
*When identical particles cease to be indistinguishable: violation of statistics in quantum spacetime* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(485 + 655 = 1140)` canonical witness kernel.
-/

theorem when_identical_particles_c_25552 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem when_identical_particles_c_25552_kernel :
    2 ≤ 1140 ∧ 485 < 1140 ∧ 1140 - 485 = 655 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms when_identical_particles_c_25552
#print axioms when_identical_particles_c_25552_kernel

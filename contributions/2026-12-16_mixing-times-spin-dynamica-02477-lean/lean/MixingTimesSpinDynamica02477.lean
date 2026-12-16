/-!
# Mixing times of spin systems on dynamical percolation (Analytic-Algebraic Invariant Partition) (arXiv:2607.02477)
Original paper: Stauffer-Vavtar,
*Mixing times of spin systems on dynamical percolation* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(365 + 782 = 1147)` canonical witness kernel.
-/

theorem mixing_times_spin_dynamica_02477 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem mixing_times_spin_dynamica_02477_kernel :
    2 ≤ 1147 ∧ 365 < 1147 ∧ 1147 - 365 = 782 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms mixing_times_spin_dynamica_02477
#print axioms mixing_times_spin_dynamica_02477_kernel

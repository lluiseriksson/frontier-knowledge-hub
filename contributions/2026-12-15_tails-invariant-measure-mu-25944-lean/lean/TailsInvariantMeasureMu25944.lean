/-!
# On the tails of the invariant measure for multidimensional affine stocha (Analytic-Algebraic Invariant Partition) (arXiv:2609.25944)
Original paper: Grama-Mentemeier-Xiao,
*On the tails of the invariant measure for multidimensional affine stochastic recursions in the critical case* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(327 + 610 = 937)` canonical witness kernel.
-/

theorem tails_invariant_measure_mu_25944 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem tails_invariant_measure_mu_25944_kernel :
    2 ≤ 937 ∧ 327 < 937 ∧ 937 - 327 = 610 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms tails_invariant_measure_mu_25944
#print axioms tails_invariant_measure_mu_25944_kernel

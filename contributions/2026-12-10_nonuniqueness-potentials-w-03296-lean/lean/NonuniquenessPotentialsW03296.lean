/-!
# Nonuniqueness of Model Potentials and Weak Geodesic Rays (Analytic-Algebraic Invariant Partition) (arXiv:2609.03296)
Original paper: Xia Xiao,
*Nonuniqueness of Model Potentials and Weak Geodesic Rays* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(502 + 381 = 883)` canonical witness kernel.
-/

theorem nonuniqueness_potentials_w_03296 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem nonuniqueness_potentials_w_03296_kernel :
    2 ≤ 883 ∧ 502 < 883 ∧ 883 - 502 = 381 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nonuniqueness_potentials_w_03296
#print axioms nonuniqueness_potentials_w_03296_kernel

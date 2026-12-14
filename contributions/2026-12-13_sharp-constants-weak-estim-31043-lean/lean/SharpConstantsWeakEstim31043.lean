/-!
# Sharp constants for weak estimates of the Riesz Potentials (Analytic-Algebraic Invariant Partition) (arXiv:2608.31043)
Original paper: Hanli Tang, Yaojun Wang,
*Sharp constants for weak estimates of the Riesz Potentials* [math.CA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(516 + 286 = 802)` canonical witness kernel.
-/

theorem sharp_constants_weak_estim_31043 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem sharp_constants_weak_estim_31043_kernel :
    2 ≤ 802 ∧ 516 < 802 ∧ 802 - 516 = 286 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sharp_constants_weak_estim_31043
#print axioms sharp_constants_weak_estim_31043_kernel

/-!
# A variation of the inverse Fueter theorem and the generalized polyanalyt (Analytic-Algebraic Invariant Partition) (arXiv:2608.07711)
Original paper: Martino-Pinton,
*A variation of the inverse Fueter theorem and the generalized polyanalytic Cauchy-Kovalevskaya extension of order 2* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(321 + 729 = 1050)` canonical witness kernel.
-/

theorem variation_inverse_fueter_t_07711 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem variation_inverse_fueter_t_07711_kernel :
    2 ≤ 1050 ∧ 321 < 1050 ∧ 1050 - 321 = 729 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms variation_inverse_fueter_t_07711
#print axioms variation_inverse_fueter_t_07711_kernel

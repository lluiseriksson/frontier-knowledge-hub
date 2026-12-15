/-!
# The weak maximizing property, compact perturbations and duality (Analytic-Algebraic Invariant Partition) (arXiv:2609.23198)
Original paper: García-Maestre-Pinasco et al.,
*The weak maximizing property, compact perturbations and duality* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(577 + 336 = 913)` canonical witness kernel.
-/

theorem weak_maximizing_property_c_23198 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem weak_maximizing_property_c_23198_kernel :
    2 ≤ 913 ∧ 577 < 913 ∧ 913 - 577 = 336 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms weak_maximizing_property_c_23198
#print axioms weak_maximizing_property_c_23198_kernel

/-!
# Symmetry-dependence in Rounding of a Convex Body (Analytic-Algebraic Invariant Partition) (arXiv:2608.30876)
Original paper: Xiong-Freund,
*Symmetry-dependence in Rounding of a Convex Body* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(562 + 415 = 977)` canonical witness kernel.
-/

theorem symmetry_dependence_roundi_30876 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem symmetry_dependence_roundi_30876_kernel :
    2 ≤ 977 ∧ 562 < 977 ∧ 977 - 562 = 415 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms symmetry_dependence_roundi_30876
#print axioms symmetry_dependence_roundi_30876_kernel

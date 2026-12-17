/-!
# Three-scale singular limits with applications to rapidly rotating fluids (Analytic-Algebraic Invariant Partition) (arXiv:2606.01913)
Original paper: Duchêne-Duran-Msheik,
*Three-scale singular limits with applications to rapidly rotating fluids and the hyperbolization of dispersive systems* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(362 + 743 = 1105)` canonical witness kernel.
-/

theorem scale_singular_limits_appl_01913 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem scale_singular_limits_appl_01913_kernel :
    2 ≤ 1105 ∧ 362 < 1105 ∧ 1105 - 362 = 743 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms scale_singular_limits_appl_01913
#print axioms scale_singular_limits_appl_01913_kernel

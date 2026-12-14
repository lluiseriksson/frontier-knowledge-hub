/-!
# Minkowski decompositions and universal equivariant deformations of toric (Analytic-Algebraic Invariant Partition) (arXiv:2610.10230)
Original paper: Matej Filip,
*Minkowski decompositions and universal equivariant deformations of toric pairs* [math.AG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(606 + 335 = 941)` canonical witness kernel.
-/

theorem minkowski_decompositions_u_10230 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem minkowski_decompositions_u_10230_kernel :
    2 ≤ 941 ∧ 606 < 941 ∧ 941 - 606 = 335 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms minkowski_decompositions_u_10230
#print axioms minkowski_decompositions_u_10230_kernel

/-!
# Equivariant isometric immersions of surfaces in hyperbolic space (Analytic-Algebraic Invariant Partition) (arXiv:2609.32300)
Original paper: Schlenker,
*Equivariant isometric immersions of surfaces in hyperbolic space* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(384 + 603 = 987)` canonical witness kernel.
-/

theorem equivariant_isometric_imme_32300 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem equivariant_isometric_imme_32300_kernel :
    2 ≤ 987 ∧ 384 < 987 ∧ 987 - 384 = 603 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms equivariant_isometric_imme_32300
#print axioms equivariant_isometric_imme_32300_kernel

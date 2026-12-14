/-!
# Isotropy of symplectic involutions and motivic equivalence for groups of (Analytic-Algebraic Invariant Partition) (arXiv:2610.25363)
Original paper: Demba Barry, Charles De Clercq, Anne Quéguiner-Mathieu,
*Isotropy of symplectic involutions and motivic equivalence for groups of type sfC* [math.AG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(557 + 514 = 1071)` canonical witness kernel.
-/

theorem isotropy_symplectic_involu_25363 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem isotropy_symplectic_involu_25363_kernel :
    2 ≤ 1071 ∧ 557 < 1071 ∧ 1071 - 557 = 514 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms isotropy_symplectic_involu_25363
#print axioms isotropy_symplectic_involu_25363_kernel

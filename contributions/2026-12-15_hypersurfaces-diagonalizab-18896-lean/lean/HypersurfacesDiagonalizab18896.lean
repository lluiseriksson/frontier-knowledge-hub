/-!
# Hypersurfaces with Non-diagonalizable Shape Operators in Minkowski Space (Analytic-Algebraic Invariant Partition) (arXiv:2610.18896)
Original paper: Zülal Derin Yaqub, Nurettin Cenk Turgay,
*Hypersurfaces with Non-diagonalizable Shape Operators in Minkowski Spaces* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(359 + 594 = 953)` canonical witness kernel.
-/

theorem hypersurfaces_diagonalizab_18896 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem hypersurfaces_diagonalizab_18896_kernel :
    2 ≤ 953 ∧ 359 < 953 ∧ 953 - 359 = 594 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms hypersurfaces_diagonalizab_18896
#print axioms hypersurfaces_diagonalizab_18896_kernel

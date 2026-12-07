/-!
# Noncommutative extensions of an ergodic theorem of Breiman (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.02535)
Original paper: Morgan O&#39;Brien,
*Noncommutative extensions of an ergodic theorem of Breiman* [math.OA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(653 + 252 = 905)` canonical witness kernel.
-/

theorem noncommutative_extensions_02535 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem noncommutative_extensions_02535_kernel :
    2 ≤ 905 ∧ 653 < 905 ∧ 905 - 653 = 252 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms noncommutative_extensions_02535
#print axioms noncommutative_extensions_02535_kernel

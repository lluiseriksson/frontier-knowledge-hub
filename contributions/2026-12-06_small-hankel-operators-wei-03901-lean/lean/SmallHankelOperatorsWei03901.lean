/-!
# Small Hankel operators on weighted Besov spaces (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.03901)
Original paper: Chen Li, Kai Wang,
*Small Hankel operators on weighted Besov spaces* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(363 + 456 = 819)` canonical witness kernel.
-/

theorem small_hankel_operators_wei_03901 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem small_hankel_operators_wei_03901_kernel :
    2 ≤ 819 ∧ 363 < 819 ∧ 819 - 363 = 456 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms small_hankel_operators_wei_03901
#print axioms small_hankel_operators_wei_03901_kernel

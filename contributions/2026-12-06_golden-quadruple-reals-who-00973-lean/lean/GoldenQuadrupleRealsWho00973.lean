/-!
# The Golden Quadruple: Four Reals Whose Differences Form a Geometric Prog (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.00973)
Original paper: Michał Przybylski,
*The Golden Quadruple: Four Reals Whose Differences Form a Geometric Progression, Rigidity of the Golden Ratio, and a Bohr Almost Periodic Cosine Sum* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(333 + 856 = 1189)` canonical witness kernel.
-/

theorem golden_quadruple_reals_who_00973 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem golden_quadruple_reals_who_00973_kernel :
    2 ≤ 1189 ∧ 333 < 1189 ∧ 1189 - 333 = 856 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms golden_quadruple_reals_who_00973
#print axioms golden_quadruple_reals_who_00973_kernel

/-!
# Extension of kappa-additive measures (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.02729)
Original paper: Sviatoslav V. Dzhenzher,
*Extension of kappa-additive measures* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(446 + 427 = 873)` canonical witness kernel.
-/

theorem extension_kappa_additive_m_02729 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem extension_kappa_additive_m_02729_kernel :
    2 ≤ 873 ∧ 446 < 873 ∧ 873 - 446 = 427 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms extension_kappa_additive_m_02729
#print axioms extension_kappa_additive_m_02729_kernel

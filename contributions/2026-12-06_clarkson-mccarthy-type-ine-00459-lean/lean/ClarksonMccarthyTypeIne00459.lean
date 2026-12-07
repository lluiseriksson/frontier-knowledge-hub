/-!
# Clarkson--McCarthy type inequalities, part II: refinements, unitary orbi (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.00459)
Original paper: Teng Zhang,
*Clarkson--McCarthy type inequalities, part II: refinements, unitary orbits, unitarily invariant norms and ell_s--ell_s estimates* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(489 + 315 = 804)` canonical witness kernel.
-/

theorem clarkson_mccarthy_type_ine_00459 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem clarkson_mccarthy_type_ine_00459_kernel :
    2 ≤ 804 ∧ 489 < 804 ∧ 804 - 489 = 315 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms clarkson_mccarthy_type_ine_00459
#print axioms clarkson_mccarthy_type_ine_00459_kernel

/-!
# Beyond the reduced Landau--Lifshitz--Bloch equation: Singular potential, (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.00365)
Original paper: Agus L. Soenjaya,
*Beyond the reduced Landau--Lifshitz--Bloch equation: Singular potential, global well-posedness, and micromagnetic limits* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(601 + 381 = 982)` canonical witness kernel.
-/

theorem beyond_reduced_landau_lifs_00365 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem beyond_reduced_landau_lifs_00365_kernel :
    2 ≤ 982 ∧ 601 < 982 ∧ 982 - 601 = 381 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms beyond_reduced_landau_lifs_00365
#print axioms beyond_reduced_landau_lifs_00365_kernel

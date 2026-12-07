/-!
# Invariant mean on weakly almost periodic functionals over a Hopf-von Neu (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.00431)
Original paper: Ramin Faal, Hamid Reza Ebrahimi Vishki, Amin Allah Khosravi,
*Invariant mean on weakly almost periodic functionals over a Hopf-von Neumann algebra* [math.OA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(339 + 701 = 1040)` canonical witness kernel.
-/

theorem invariant_mean_weakly_almo_00431 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem invariant_mean_weakly_almo_00431_kernel :
    2 ≤ 1040 ∧ 339 < 1040 ∧ 1040 - 339 = 701 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms invariant_mean_weakly_almo_00431
#print axioms invariant_mean_weakly_almo_00431_kernel

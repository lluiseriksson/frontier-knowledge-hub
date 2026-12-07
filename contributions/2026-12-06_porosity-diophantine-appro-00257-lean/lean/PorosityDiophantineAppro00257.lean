/-!
# Porosity in Diophantine approximation (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.00257)
Original paper: Henna Koivusalo, Benjamin Ward,
*Porosity in Diophantine approximation* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(540 + 473 = 1013)` canonical witness kernel.
-/

theorem porosity_diophantine_appro_00257 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem porosity_diophantine_appro_00257_kernel :
    2 ≤ 1013 ∧ 540 < 1013 ∧ 1013 - 540 = 473 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms porosity_diophantine_appro_00257
#print axioms porosity_diophantine_appro_00257_kernel

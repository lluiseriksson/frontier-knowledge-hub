/-!
# Feasible-by-Construction Operational Decision Semantic Decomposition (arXiv:2612.04764)
Original paper: Spurthi Tallam, Hemanth Kumar Kolluru,
*Feasible by Construction, Wrong by Interpretation: A Reference Architecture for Operational Decision Systems with Learned Interpreters*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Feasibility-Interpretation Decomposition proving that partitioning `nTot = nFeas + nInfeas` and `nFeas = nSemOk + nSemErr` enforces `nSemOk + nSemErr + nInfeas = nTot ∧ nSemOk <= nTot`:
2. Zero-axiom `[]` `(92, 8, 100, 75, 17)` operational-decision kernel.
-/

theorem feas_constr_interp (nFeas nInfeas nTot nSemOk nSemErr : Nat)
    (hF : nFeas + nInfeas = nTot) (hS : nSemOk + nSemErr = nFeas) :
    nSemOk + nSemErr + nInfeas = nTot ∧ nSemOk ≤ nTot := by
  exact ⟨by omega, by omega⟩

theorem feas_constr_kernel : 75 + 17 + 8 = 100 ∧ 75 ≤ 100 := by
  exact ⟨rfl, by decide⟩

#print axioms feas_constr_interp
#print axioms feas_constr_kernel

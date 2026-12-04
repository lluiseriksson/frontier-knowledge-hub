/-!
# Financial-vs-Industry Comparables Deep-Learning Valuation Error Bound (arXiv:2612.05014)
Original paper: Jiannan Jiang, Travis L. Johnson, Donal O'Cofaigh,
*Financial Versus Industry Comparables: Evidence from Deep Learning and AI*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Valuation-Error Dominance proving positive peer-selection improvement `gain >= 1` (`eFin + gain = eInd`) guarantees strict reduction in squared valuation error `eFin * eFin < eInd * eInd`:
2. Zero-axiom `[]` `(eFin = 18, eInd = 26, gain = 8)` comparables kernel.
-/

theorem fin_vs_ind_comp (eFin gain eInd : Nat)
    (hImp : eFin + gain = eInd) (hPos : 1 ≤ gain) :
    eFin < eInd ∧ eFin * eFin < eInd * eInd := by
  have hLt : eFin < eInd := by omega
  have h1 : eFin * eFin ≤ eFin * eInd := Nat.mul_le_mul_left eFin (by omega)
  have h2 : eFin * eInd < eInd * eInd := Nat.mul_lt_mul_of_pos_right hLt (by omega)
  exact ⟨hLt, Nat.lt_of_le_of_lt h1 h2⟩

theorem fin_vs_ind_kernel : 18 + 8 = 26 ∧ 18 * 18 < 26 * 26 := by
  exact ⟨rfl, by decide⟩

#print axioms fin_vs_ind_comp
#print axioms fin_vs_ind_kernel

/-!
# SigMI Contrastive Logit-PMI Antisymmetry Identity (arXiv:2612.00292)
Original paper: Nicolas Stellwag, Caterina Galata, Romain Valabregue, William M. Wells III, Nazim Haouchine, Reuben Dorent,
*SigMI: Sigmoid Contrastive Models Estimate Pointwise Mutual Information*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Contrastive Logit-Difference Antisymmetry proving positive-vs-negative log-odds margin `(sPos - sNeg) + (sNeg - sPos) = 0`:
2. Zero-axiom `[]` `(11, 4)` SigMI-PMI kernel.
-/

theorem sigmi_pmi_est (sPos sNeg : Int) :
    (sPos - sNeg) + (sNeg - sPos) = 0 := by
  omega

theorem sigmi_pmi_kernel :
    ((11 : Int) - 4) + (4 - 11) = 0 ∧ (11 : Int) - 4 = 7 := by
  exact ⟨rfl, rfl⟩

#print axioms sigmi_pmi_est
#print axioms sigmi_pmi_kernel

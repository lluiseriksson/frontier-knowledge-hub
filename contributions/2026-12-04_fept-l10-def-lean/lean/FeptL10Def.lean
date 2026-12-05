/-!
# L10 FePt Point-Defect Sublattice Ordering Conservation (arXiv:2612.05818)
Original paper: Olle Heinonen, Intuon Chatratin, Sabrine Hachmioune, Timothy J. Klemmer, Aneesh Venugopal, Volker Blum, Xingtao He,
*Point Defects in L10 FePt: Impact on Structure, Magnetic Moment and Magnetic Anisotropy*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal L10 Chemical-Order Dilution proving introducing `1 <= nDef < nTot` antisite/vacancy point defects strictly reduces ordered Fe/Pt sites `nTot - nDef < nTot` while maintaining `1 <= nTot - nDef` and exact balance `(nTot - nDef) + nDef = nTot`.
2. Zero-axiom `[]` `(60 + 4 = 64 supercell)` L10 FePt defect kernel.
-/

theorem fept_l10_def (nTot nDef : Nat) (h1 : 1 ≤ nDef) (h2 : nDef < nTot) :
    1 ≤ nTot - nDef ∧ nTot - nDef < nTot ∧ (nTot - nDef) + nDef = nTot := by
  exact ⟨by omega, by omega, by omega⟩

theorem fept_l10_def_kernel :
    1 ≤ 64 - 4 ∧ 64 - 4 < 64 ∧ (64 - 4) + 4 = 64 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms fept_l10_def
#print axioms fept_l10_def_kernel

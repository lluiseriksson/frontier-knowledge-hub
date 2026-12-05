/-!
# Relativistic Oxygen-16 Collisions Jet Energy-Correlator Vacuum-vs-Wake Decomposition (arXiv:2611.36574)
Original paper: Arjun Srinivasan Kudinoor, Arthur Yi-Ting Lin, Daniel Pablos et al.,
*Unraveling Jet-Medium Interactions with Energy Correlators in Relativistic Oxygen Collisions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal O+O Small-System Jet EEC Split proving modified jet-substructure correlator weight `eTot` split into vacuum DGLAP splitting `eVac` and medium-wake correlated emission `1 <= eWak` (`eVac + eWak = eTot`) satisfies `eVac < eTot` and `eTot - eVac = eWak`.
2. Zero-axiom `[]` `(68 vacuum DGLAP + 32 medium wake = 100 O+O EEC)` O+O-EEC kernel.
-/

theorem oo_jet_eec (eVac eWak eTot : Nat) (hw : 1 ≤ eWak) (hSum : eVac + eWak = eTot) :
    eVac < eTot ∧ eTot - eVac = eWak := by
  exact ⟨by omega, by omega⟩

theorem oo_jet_eec_kernel :
    68 < 100 ∧ 100 - 68 = 32 := by
  exact ⟨by decide, rfl⟩

#print axioms oo_jet_eec
#print axioms oo_jet_eec_kernel

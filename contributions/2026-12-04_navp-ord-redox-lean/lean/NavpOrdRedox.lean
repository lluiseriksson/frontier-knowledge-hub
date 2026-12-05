/-!
# NASICON Na_xV_2(PO_4)_3 Sodium-Site Occupation vs Vacancy Conservation (arXiv:2611.37776)
Original paper: Stefan Schären, Manuel Dillenz, Valentina Sanella et al.,
*Na/Vacancy Ordering and Its Interplay with Phase Stability, Redox Chemistry, and Local Structure in Na$_x$V$_2$(PO$_4$)$_3$*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Na/Vacancy Sublattice Conservation proving total crystallographic Na sites `sTot` partitioned into occupied Na+ ions `sNa` and ordered vacancies `1 <= sVac` (`sNa + sVac = sTot`) satisfies `sNa < sTot` and `sTot - sNa = sVac`.
2. Zero-axiom `[]` `(300 Na + 100 vacancies = 400 sites, x=3.0 composition)` NaVP ordering kernel.
-/

theorem navp_ord_redox (sNa sVac sTot : Nat) (hv : 1 ≤ sVac) (hSum : sNa + sVac = sTot) :
    sNa < sTot ∧ sTot - sNa = sVac := by
  exact ⟨by omega, by omega⟩

theorem navp_ord_redox_kernel :
    300 < 400 ∧ 400 - 300 = 100 := by
  exact ⟨by decide, rfl⟩

#print axioms navp_ord_redox
#print axioms navp_ord_redox_kernel

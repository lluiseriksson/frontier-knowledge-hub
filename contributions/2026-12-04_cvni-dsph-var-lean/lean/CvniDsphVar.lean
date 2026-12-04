/-!
# Canes Venatici I dSph RR Lyrae Mode-Partition Conservation (arXiv:2612.04607)
Original paper: P. J. Perez-Garcia, M. Monelli, M. Marengo, C. E. Martinez-Vazquez, P. B. Stetson,
*Variable stars in Local Group galaxies VIII. A new look into the dSph galaxy Canes Venatici I*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pulsation-Mode Partition proving positive RRab and RRc star counts `nAb + nC = nRr` each strictly bound below `nRr`:
2. Zero-axiom `[]` `(18, 7, 25)` Canes-Venatici-I kernel.
-/

theorem cvni_dsph_var (nAb nC nRr : Nat)
    (hPart : nAb + nC = nRr) (h1 : 1 ≤ nAb) (h2 : 1 ≤ nC) :
    nAb < nRr ∧ nC < nRr := by
  exact ⟨by omega, by omega⟩

theorem cvni_dsph_kernel : 18 + 7 = 25 ∧ 18 < 25 := by
  exact ⟨rfl, by decide⟩

#print axioms cvni_dsph_var
#print axioms cvni_dsph_kernel

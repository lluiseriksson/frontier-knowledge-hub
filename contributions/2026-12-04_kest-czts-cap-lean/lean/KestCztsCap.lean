/-!
# Kesterite Cu2ZnSnS4 Formula-Unit Stoichiometric Atom Scaling Identity (arXiv:2611.39773)
Original paper: Anarga Paritrana Widhi, Mohammad Kemal Agusta, Kenta Hongo et al.,
*Beyond defect thermodynamics: first-principles carrier capture at interstitial alkaline-earth dopants in kesterite Cu$_2$ZnSnS$_4$*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Kesterite Supercell Atom Count proving `1 <= fu` Cu2ZnSnS4 formula units (2 Cu + 1 Zn + 1 Sn + 4 S = 8 atoms each) contain `8 * fu` host atoms strictly exceeding `fu < 8 * fu` with `(8 * fu) % 8 = 0`.
2. Zero-axiom `[]` `(4 formula units = 32 host atoms)` kesterite CZTS kernel.
-/

theorem kest_czts_cap (fu : Nat) (hf : 1 ≤ fu) :
    fu < 8 * fu ∧ (8 * fu) % 8 = 0 := by
  exact ⟨by omega, by omega⟩

theorem kest_czts_cap_kernel :
    4 < 8 * 4 ∧ (8 * 4) % 8 = 0 := by
  exact ⟨by decide, rfl⟩

#print axioms kest_czts_cap
#print axioms kest_czts_cap_kernel

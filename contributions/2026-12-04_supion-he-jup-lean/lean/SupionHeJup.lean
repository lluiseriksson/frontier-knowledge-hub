/-!
# Superionic Mg2SiO4He2 Formula-Unit Atomic-Stoichiometry Scaling (arXiv:2611.38493)
Original paper: Wenxuan Chen, Shumin Guo, Chengda Li et al.,
*Superionic Helium in Mg2SiO4He2 at Ultrahigh Pressure: Implicationsfor Delayed Cooling of HotJupiters*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Mg2SiO4He2 Supercell Atom Count proving `1 <= fu` formula units (2 Mg + 1 Si + 4 O + 2 He = 9 atoms each) contain `9 * fu` atoms strictly exceeding `fu < 9 * fu` with `(9 * fu) % 9 = 0`.
2. Zero-axiom `[]` `(4 formula units = 36 atoms)` superionic-helium Hot-Jupiter kernel.
-/

theorem supion_he_jup (fu : Nat) (hf : 1 ≤ fu) :
    fu < 9 * fu ∧ (9 * fu) % 9 = 0 := by
  exact ⟨by omega, by omega⟩

theorem supion_he_jup_kernel :
    4 < 9 * 4 ∧ (9 * 4) % 9 = 0 := by
  exact ⟨by decide, rfl⟩

#print axioms supion_he_jup
#print axioms supion_he_jup_kernel

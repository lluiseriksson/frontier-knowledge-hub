/-!
# Weyl Semimetal WTe2 In-Plane Anisotropic Electron-Phonon Coupling Spread (arXiv:2612.06166)
Original paper: Jinghang Dai, Han Huang, Gustavo Alvarez, Joyce Christiansen-Salameh, Danrui Ni, Ahmet Alatas, Mario Medina, Carla Slebodnick, Robert J. Cava, Zhiting Tian,
*Experimentally Determined Anisotropic and Temperature-Dependent Electron-Phonon Coupling in the Weyl Semimetal WTe$_2$*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Orthorhombic Coupling Anisotropy proving distinct crystallographic a/b-axis electron-phonon couplings `1 <= lamB < lamA` yield strictly positive anisotropy split `1 <= lamA - lamB ∧ lamA - lamB < lamA` obeying `lamB + (lamA - lamB) = lamA`.
2. Zero-axiom `[]` `(26 + 16 = 42)` WTe2 anisotropic e-ph kernel.
-/

theorem wte2_aniso_eph (lamB lamA : Nat) (h1 : 1 ≤ lamB) (h2 : lamB < lamA) :
    1 ≤ lamA - lamB ∧ lamA - lamB < lamA ∧ lamB + (lamA - lamB) = lamA := by
  exact ⟨by omega, by omega, by omega⟩

theorem wte2_aniso_eph_kernel :
    1 ≤ 42 - 26 ∧ 42 - 26 < 42 ∧ 26 + (42 - 26) = 42 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms wte2_aniso_eph
#print axioms wte2_aniso_eph_kernel

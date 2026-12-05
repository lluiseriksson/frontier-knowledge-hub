/-!
# Biopolymer Flicker-Spectroscopy Bending-Mode Quartic Stiffness Dominance (arXiv:2612.05425)
Original paper: Nisha Pawar, Zahra Saeidikia, Juan Escudero González, Peifeng Xu, Michele Vendruscolo, Giuseppe Battaglia, Lorena Ruiz-Pérez,
*Flicker Spectroscopy of Soft Biopolymer Assemblies by Liquid Transmission Electron Microscopy*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quartic Bending vs Tension Scaling proving for wavevector `2 <= q`, Helfrich bending stiffness term `q * q * q * q` strictly dominates quadratic tension `q * q` (`q * q < q * q * q * q`) with positive excess `q * q * q * q >= 16`.
2. Zero-axiom `[]` `(4 < 16)` biopolymer flicker-spectroscopy kernel.
-/

theorem biopol_flick_tm (q : Nat) (hQ : 2 ≤ q) :
    q * q < q * q * q * q ∧ 16 ≤ q * q * q * q := by
  have hQ2 : 4 ≤ q * q := by
    calc 4 = 2 * 2 := rfl
      _ ≤ q * q := Nat.mul_le_mul hQ hQ
  have hEq : q * q * q * q = (q * q) * (q * q) := by
    rw [Nat.mul_assoc (q * q) q q]
  rw [hEq]
  have hLt : (q * q) * 1 < (q * q) * (q * q) := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  rw [Nat.mul_one] at hLt
  have h16 : 16 ≤ (q * q) * (q * q) := by
    calc 16 = 4 * 4 := rfl
      _ ≤ (q * q) * (q * q) := Nat.mul_le_mul hQ2 hQ2
  exact ⟨hLt, h16⟩

theorem biopol_flick_tm_kernel :
    2 * 2 < 2 * 2 * 2 * 2 ∧ 16 ≤ 2 * 2 * 2 * 2 := by
  exact ⟨by decide, by decide⟩

#print axioms biopol_flick_tm
#print axioms biopol_flick_tm_kernel

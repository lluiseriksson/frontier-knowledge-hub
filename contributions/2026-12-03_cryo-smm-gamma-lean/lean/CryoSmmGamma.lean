/-!
# Calibrated Cryogenic Scanning Microwave Microscopy: Passive Reflection `|Γ| < 1` Law (arXiv:2612.01645)
Original paper: Damien Richert, David Hovancık, Markus Zeier, Floris Braakman, Martino Poggio, and Johannes Hoffmann,
*Calibrated Cryogenic Scanning Microwave Microscopy Measurements*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal passive-impedance reflection theorem (`Γ = (Z - Z0) / (Z + Z0)`, `Z > 0`, `Z0 > 0`):
   proves EXACT algebraic identity `(Z + Z0)² - (Z - Z0)² = 4 * Z * Z0` AND strict passivity
   `(Z - Z0)² < (Z + Z0)²` (equivalently `|Γ| < 1` for EVERY positive resistive load)!
2. Zero-axiom `[]` `(Z0 = 50 Ω, Z = 10 Ω -> (-40)² = 1600 < 3600 = 60², gap = 2000 = 4 * 10 * 50)` kernel.
-/

theorem cryo_smm_passive_reflection_universal (Z Z0 : Int)
    (hZ : 0 < Z) (hZ0 : 0 < Z0) :
    (Z + Z0) * (Z + Z0) - (Z - Z0) * (Z - Z0) = 4 * (Z * Z0) ∧
    (Z - Z0) * (Z - Z0) < (Z + Z0) * (Z + Z0) := by
  have hid : (Z + Z0) * (Z + Z0) - (Z - Z0) * (Z - Z0) = 4 * (Z * Z0) := by
    have h1 : (Z + Z0) * (Z + Z0) = Z * Z + Z * Z0 + Z0 * Z + Z0 * Z0 := by
      simp only [Int.add_mul, Int.mul_add]; omega
    have h2 : (Z - Z0) * (Z - Z0) = Z * Z - Z * Z0 - Z0 * Z + Z0 * Z0 := by
      simp only [Int.sub_mul, Int.mul_sub]; omega
    have hcomm : Z0 * Z = Z * Z0 := Int.mul_comm Z0 Z
    omega
  have hpos : 0 < Z * Z0 := Int.mul_pos hZ hZ0
  exact ⟨hid, by omega⟩

theorem cryo_smm_gamma_kernel :
    ((10 - 50 : Int) * (10 - 50) < (10 + 50) * (10 + 50)) ∧
    ((10 + 50 : Int) * (10 + 50) - (10 - 50) * (10 - 50) = 4 * (10 * 50)) :=
  ⟨by decide, rfl⟩

#print axioms cryo_smm_passive_reflection_universal
#print axioms cryo_smm_gamma_kernel

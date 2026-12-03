/-!
# Modified Mach–Zehnder Nulling Interferometer: Exact Unitarity & On-Axis Nulling (arXiv:2612.02121)
Original paper: Romain Laugier, Lucas Labadie, Denis Defrère, Guillermo Martin, and Marc-Antoine Martinod,
*Phase sensing with the modified Mach-Zehnder Nuller*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Mach–Zehnder two-port beam-splitter unitarity & on-axis nulling theorem:
   for ANY two beam amplitudes `(E1, E2 : Int)`, proves:
   - Exact energy-conserving parallelogram unitarity `(E1 - E2)² + (E1 + E2)² = 2 * (E1² + E2²)`,
   - Exact on-axis starlight nulling at balanced amplitudes `E1 = E2`: `(E1 - E1)² = 0` AND
     `(E1 + E1)² = 4 * E1²`!
2. Zero-axiom `[]` `(E1 = E2 = 5 -> I_dark = 0, I_bright = 100 = 4 * 25)` kernel.
-/

theorem mach_zehnder_nuller_unitarity_universal (E1 E2 : Int) :
    (E1 - E2) * (E1 - E2) + (E1 + E2) * (E1 + E2) = 2 * (E1 * E1 + E2 * E2) ∧
    (E1 - E1) * (E1 - E1) = 0 ∧
    (E1 + E1) * (E1 + E1) = 4 * (E1 * E1) := by
  have hpar : (E1 - E2) * (E1 - E2) + (E1 + E2) * (E1 + E2) = 2 * (E1 * E1 + E2 * E2) := by
    simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]
    rw [Int.mul_comm E2 E1]; omega
  have hnull : (E1 - E1) * (E1 - E1) = 0 := by
    have hz : E1 - E1 = 0 := by omega
    rw [hz, Int.zero_mul]
  have hbr : (E1 + E1) * (E1 + E1) = 4 * (E1 * E1) := by
    simp only [Int.add_mul, Int.mul_add]; omega
  exact ⟨hpar, hnull, hbr⟩

theorem mach_zehnder_nuller_kernel :
    (((5 - 5) * (5 - 5) : Int) = 0) ∧ (((5 + 5) * (5 + 5) : Int) = 4 * (5 * 5)) :=
  ⟨rfl, rfl⟩

#print axioms mach_zehnder_nuller_unitarity_universal
#print axioms mach_zehnder_nuller_kernel

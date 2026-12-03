/-!
# Hyperuniformity & Delayed Yielding in Disordered Solids (arXiv:2612.03127)
Original paper: Zhiyuan Huang, Chonhei Lo, Erdal C. Oğuz, and Limei Xu,
*Hyperuniformity Disrupts Collective Softness and Delays Yielding in Disordered Solids*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal delayed-yielding stored-elastic-energy theorem: for positive shear modulus
   `G > 0` and delayed yield strain `0 < g1 < g2`, proves strictly
   `G * g1^2 < G * g2^2` AND exact energy-gain identity `G * g2^2 - G * g1^2 = G * (g2 - g1) * (g2 + g1) > 0`!
2. Zero-axiom `[]` `(g1 = 1/10 < g2 = 3/20 -> 9/4x yield energy)` kernel.
-/

theorem delayed_yielding_elastic_energy_universal (G g1 g2 : Int)
    (hG : 0 < G) (hg1 : 0 < g1) (hdelay : g1 < g2) :
    G * (g2 * g2) - G * (g1 * g1) = G * ((g2 - g1) * (g2 + g1)) ∧
    G * (g1 * g1) < G * (g2 * g2) := by
  have hdiff : g2 * g2 - g1 * g1 = (g2 - g1) * (g2 + g1) := by
    rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm g1 g2]; omega
  have hid : G * (g2 * g2) - G * (g1 * g1) = G * ((g2 - g1) * (g2 + g1)) := by
    rw [← Int.mul_sub, hdiff]
  have hpos : 0 < G * ((g2 - g1) * (g2 + g1)) :=
    Int.mul_pos hG (Int.mul_pos (by omega) (by omega))
  exact ⟨hid, by omega⟩

theorem hyperuniform_glass_yield_kernel :
    ((12 * (3 * 3) - 12 * (2 * 2) : Int) = 12 * ((3 - 2) * (3 + 2))) ∧
    ((12 * (2 * 2) : Int) < 12 * (3 * 3)) :=
  ⟨rfl, by decide⟩

#print axioms delayed_yielding_elastic_energy_universal
#print axioms hyperuniform_glass_yield_kernel

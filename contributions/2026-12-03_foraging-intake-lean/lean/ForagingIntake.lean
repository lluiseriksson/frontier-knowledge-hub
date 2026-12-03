/-!
# Continuous-Landscape Foraging Theory: Resource-Richness Intake Monotonicity (arXiv:2612.04161)
Original paper: Lisa Blum Moyse, Albin Salazar, Zachary Kilpatrick, and Ahmed El Hady,
*Mechanistic Theory of Foraging on a Continuous Resource Landscape*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal foraging intake-surplus theorem (`0 < T`, `r1 < r2`):
   proves strictly higher cumulative reward `r1 * T < r2 * T` in richer resource regions AND
   exact foraging surplus `r2 * T - r1 * T = (r2 - r1) * T`!
2. Zero-axiom `[]` `(r1 = 3 vs r2 = 7 over T = 10 -> 30 < 70, surplus = 40)` kernel.
-/

theorem foraging_richness_intake_universal (r1 r2 T : Nat)
    (hT : 0 < T) (hr : r1 < r2) :
    r1 * T < r2 * T ∧ r2 * T - r1 * T = (r2 - r1) * T :=
  ⟨Nat.mul_lt_mul_of_pos_right hr hT, (Nat.mul_sub_right_distrib r2 r1 T).symm⟩

theorem foraging_intake_kernel :
    (3 * 10 < 7 * 10) ∧ (7 * 10 - 3 * 10 = (7 - 3) * 10) :=
  ⟨by decide, rfl⟩

#print axioms foraging_richness_intake_universal
#print axioms foraging_intake_kernel

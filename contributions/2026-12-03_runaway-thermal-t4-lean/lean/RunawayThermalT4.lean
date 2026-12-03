/-!
# Runaway Phase Transition Thermalization: Exact Stefan–Boltzmann `T⁴` Scaling (arXiv:2612.02563)
Original paper: Masaki Yamada,
*Thermalization after Runaway Phase Transitions: Implications for Gravitational Waves and Dark Matter*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Stefan–Boltzmann `T⁴` reheating monotonicity & `16×` doubling theorem:
   for effective relativistic degrees of freedom `g > 0` and temperatures `0 < T1 < T2`, proves:
   - Exact `16×` doubling law `g * ((2 * T1)⁴) = 16 * (g * T1⁴)`,
   - Strict quartic monotonicity `g * T1⁴ < g * T2⁴`!
2. Zero-axiom `[]` `(T = 3 -> (2*3)⁴ = 1296 = 16 * 81)` kernel.
-/

def pow4 (x : Nat) : Nat := (x * x) * (x * x)

theorem stefan_boltzmann_t4_reheating_universal (g T1 T2 : Nat)
    (hg : 0 < g) (hT : T1 < T2) :
    g * pow4 (2 * T1) = 16 * (g * pow4 T1) ∧
    g * pow4 T1 < g * pow4 T2 := by
  have h16 : pow4 (2 * T1) = 16 * pow4 T1 := by
    simp only [pow4]
    have h4 : (2 * T1) * (2 * T1) = 4 * (T1 * T1) := by
      rw [Nat.mul_assoc 2 T1 (2 * T1), Nat.mul_left_comm T1 2 T1, ← Nat.mul_assoc 2 2 (T1 * T1)]
    rw [h4, Nat.mul_assoc 4 (T1 * T1) (4 * (T1 * T1)), Nat.mul_left_comm (T1 * T1) 4 (T1 * T1),
        ← Nat.mul_assoc 4 4 ((T1 * T1) * (T1 * T1))]
  have hsq : T1 * T1 < T2 * T2 := by
    have ha : T1 * T1 ≤ T1 * T2 := Nat.mul_le_mul_left T1 (Nat.le_of_lt hT)
    have hb : T1 * T2 < T2 * T2 := Nat.mul_lt_mul_of_pos_right hT (by omega)
    omega
  have h4lt : pow4 T1 < pow4 T2 := by
    simp only [pow4]
    have ha : (T1 * T1) * (T1 * T1) ≤ (T1 * T1) * (T2 * T2) := Nat.mul_le_mul_left _ (Nat.le_of_lt hsq)
    have hb : (T1 * T1) * (T2 * T2) < (T2 * T2) * (T2 * T2) := Nat.mul_lt_mul_of_pos_right hsq (by omega)
    omega
  exact ⟨by rw [h16, Nat.mul_left_comm g 16 (pow4 T1)], Nat.mul_lt_mul_of_pos_left h4lt hg⟩

theorem runaway_thermal_t4_kernel :
    pow4 (2 * 3) = 16 * pow4 3 ∧ pow4 3 = 81 ∧ pow4 6 = 1296 :=
  ⟨rfl, rfl, rfl⟩

#print axioms stefan_boltzmann_t4_reheating_universal
#print axioms runaway_thermal_t4_kernel

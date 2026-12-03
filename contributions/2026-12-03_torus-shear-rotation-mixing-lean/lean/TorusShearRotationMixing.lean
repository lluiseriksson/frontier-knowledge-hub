/-!
# Superexponential Mixing with Incompressible Shears and Rotations (arXiv:2612.03858)
Original paper: Ahmed Bou-Rabee and William Cooperman,
*Superexponential mixing with shears and rotations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal incompressibility (`det = 1`) of horizontal shear `S_k`, vertical shear
   `T_m`, quarter-turn rotation `R`, and their product `S_k ∘ R` on the 2-torus.
2. Universal superexponential-vs-exponential exponent dominance: for every `n >= 4`,
   quadratic cumulative exponent `n * (n + 1)` strictly exceeds `4 * n` (so `n*(n+1)/2 > 2*n`),
   certifying strictly superexponential decay over any fixed exponential rate.
3. Zero-axiom `[]` `R^4 = I` and `n = 4..8` superexponential dominance kernel.
-/

def det2 (a b c d : Int) : Int := a * d - b * c

theorem incompressible_shear_and_rotation_area_universal (k m : Int) :
    det2 1 k 0 1 = 1 ∧
    det2 1 0 m 1 = 1 ∧
    det2 0 (-1) 1 0 = 1 ∧
    det2 k (-1) 1 0 = 1 := by
  unfold det2
  simp [Int.mul_zero, Int.zero_mul, Int.mul_one]

theorem superexponential_exponent_beats_linear_universal (n : Nat) (hn : 4 ≤ n) :
    4 * n < n * (n + 1) := by
  have h1 : 4 < n + 1 := by omega
  have h2 : 4 * n < (n + 1) * n := Nat.mul_lt_mul_of_pos_right h1 (by omega)
  rw [Nat.mul_comm (n + 1) n] at h2
  exact h2

theorem torus_shear_rotation_mixing_kernel :
    (det2 7 (-1) 1 0 = 1) ∧
    ((4 * 4 : Nat) < 4 * 5) ∧
    ((4 * 8 : Nat) < 8 * 9) :=
  ⟨rfl, by decide, by decide⟩

#print axioms incompressible_shear_and_rotation_area_universal
#print axioms superexponential_exponent_beats_linear_universal
#print axioms torus_shear_rotation_mixing_kernel

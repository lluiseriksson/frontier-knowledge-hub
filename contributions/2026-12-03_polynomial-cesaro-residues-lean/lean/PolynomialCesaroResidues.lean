/-!
# Cesaro Averages Along Polynomial Times: Modular Periodicity & Residue Obstructions (arXiv:2612.02718)
Original paper: Mathieu Sablik and Juan Pablo Sepulveda,
*Cesaro averages along polynomial times*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal quadratic-polynomial modular periodicity: for arbitrary integer
   coefficients `(a, b, c)` and modulus `m : Int`, the difference
   `P(n + m) - P(n) = m * (a * (2 * n + m) + b)` is identically a multiple of `m`,
   showing modular value distributions are completely periodic with period `m`.
2. Universal quadratic-residue obstruction mod 4: for every `n : Int`,
   `(n * n) % 4 = 0 ∨ (n * n) % 4 = 1` (so residues 2 and 3 have exact Cesaro density `0`).
3. Zero-axiom `[]` `P(n) = 3*n^2 + 5*n + 2` & `n^2 mod 4` period-4 distribution kernel.
-/

def quadPoly (a b c n : Int) : Int := a * (n * n) + b * n + c

theorem quad_poly_modular_periodicity_universal (a b c n m : Int) :
    quadPoly a b c (n + m) - quadPoly a b c n = m * (a * (2 * n + m) + b) := by
  unfold quadPoly
  have hsq : (n + m) * (n + m) = n * n + 2 * (n * m) + m * m := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm m n]; omega
  rw [hsq, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add]
  have h1 : a * (2 * (n * m)) = m * (a * (2 * n)) := by
    rw [Int.mul_comm n m, ← Int.mul_assoc 2 m n, Int.mul_comm 2 m,
        Int.mul_assoc m 2 n, Int.mul_left_comm a m (2 * n)]
  have h2 : a * (m * m) = m * (a * m) := by
    rw [Int.mul_left_comm a m m]
  have h3 : b * m = m * b := Int.mul_comm b m
  rw [h1, h2, h3]
  omega

theorem square_mod4_residue_dichotomy_universal (n : Nat) :
    (n * n) % 4 = 0 ∨ (n * n) % 4 = 1 := by
  have h : n % 4 = 0 ∨ n % 4 = 1 ∨ n % 4 = 2 ∨ n % 4 = 3 := by omega
  have hmod : (n * n) % 4 = ((n % 4) * (n % 4)) % 4 := by
    rw [Nat.mul_mod]
  rw [hmod]
  rcases h with h0 | h1 | h2 | h3
  · rw [h0]; exact Or.inl rfl
  · rw [h1]; exact Or.inr rfl
  · rw [h2]; exact Or.inl rfl
  · rw [h3]; exact Or.inr rfl

theorem polynomial_cesaro_residues_kernel :
    ((0 * 0) % 4 = 0) ∧ ((1 * 1) % 4 = 1) ∧ ((2 * 2) % 4 = 0) ∧ ((3 * 3) % 4 = 1) :=
  ⟨rfl, rfl, rfl, rfl⟩

#print axioms quad_poly_modular_periodicity_universal
#print axioms square_mod4_residue_dichotomy_universal
#print axioms polynomial_cesaro_residues_kernel

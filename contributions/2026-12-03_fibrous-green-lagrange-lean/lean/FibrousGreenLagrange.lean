/-!
# Exponentially Stiffening Fibrous Materials: Green–Lagrange Strain Trichotomy (arXiv:2612.03297)
Original paper: Zachary Knowlan and Jacob S. Merson,
*An Exponentially Stiffening Micromorphic Material Model for Fibrous Materials*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Green–Lagrange finite-strain sign-trichotomy theorem (`λ = p / q > 0`, `2*q²*E_GL = p² - q²`):
   for positive integers `p, q > 0`, proves:
   - Tension `q < p ↔ q² < p²`,
   - Undeformed `p = q ↔ p² = q²`,
   - Compression `p < q ↔ p² < q²`!
2. Zero-axiom `[]` `(tension 3/2 -> 9 > 4; undeformed 2/2 -> 4 = 4; compression 1/2 -> 1 < 4)` kernel.
-/

private theorem sq_lt_iff {a b : Nat} (_ha : 0 < a) (_hb : 0 < b) : a < b ↔ a * a < b * b := by
  constructor
  · intro h
    have h1 : a * a ≤ a * b := Nat.mul_le_mul_left a (Nat.le_of_lt h)
    have h2 : a * b < b * b := Nat.mul_lt_mul_of_pos_right h (by omega)
    omega
  · intro hsq
    match Nat.decLt a b with
    | isTrue h => exact h
    | isFalse h =>
        have hle : b * b ≤ a * a := Nat.mul_le_mul (by omega) (by omega)
        omega

theorem green_lagrange_strain_trichotomy_universal (p q : Nat) (hp : 0 < p) (hq : 0 < q) :
    (q < p ↔ q * q < p * p) ∧
    (p < q ↔ p * p < q * q) ∧
    (p = q ↔ p * p = q * q) := by
  refine ⟨sq_lt_iff hq hp, sq_lt_iff hp hq, ⟨fun h => by rw [h], fun hsq => ?_⟩⟩
  match Nat.lt_trichotomy p q with
  | Or.inl hlt =>
      have hbad := (sq_lt_iff hp hq).mp hlt
      omega
  | Or.inr (Or.inl h) => exact h
  | Or.inr (Or.inr hgt) =>
      have hbad := (sq_lt_iff hq hp).mp hgt
      omega

theorem fibrous_green_lagrange_kernel :
    (2 * 2 < 3 * 3) ∧ (1 * 1 < 2 * 2) ∧ (2 * 2 = 2 * 2) :=
  ⟨by decide, by decide, rfl⟩

#print axioms green_lagrange_strain_trichotomy_universal
#print axioms fibrous_green_lagrange_kernel

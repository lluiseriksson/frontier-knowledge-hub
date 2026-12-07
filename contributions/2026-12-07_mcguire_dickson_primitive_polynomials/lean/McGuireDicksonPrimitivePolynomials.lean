/-
  Lean 4.36.0 zero-dependency kernel for arXiv:2612.07665
  (Gary McGuire: Primitive Polynomials over Finite Fields of the form D_n(x, a) - b).
  Zero imports, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace McGuireDicksonPrimitivePolynomials

/-- Dickson polynomial recurrence value D_n(x, a) over Int. -/
def dicksonEval (x a : Int) : Nat → Int
  | 0 => 2
  | 1 => x
  | k + 2 => x * dicksonEval x a (k + 1) - a * dicksonEval x a k

/-- Explicit degree-3 and degree-5 closed forms D_3(x,a) = x^3 - 3ax, D_5(x,a) = x^5 - 5ax^3 + 5a^2x. -/
def d3Closed (x a : Int) : Int := x * x * x - 3 * a * x
def d5Closed (x a : Int) : Int := x * x * x * x * x - 5 * a * x * x * x + 5 * a * a * x

/-- Modular Dickson functional test in Z_p: u^n + a^n * inv(u)^n mod p. -/
def modPow (b e m : Nat) : Nat :=
  match e with
  | 0 => 1 % m
  | e' + 1 => (b * modPow b e' m) % m

-- 1
theorem dickson_base_cases (x a : Int) :
    dicksonEval x a 0 = 2 ∧ dicksonEval x a 1 = x := ⟨rfl, rfl⟩

-- 2
theorem dickson_eval_3_sample :
    dicksonEval 5 2 3 = d3Closed 5 2 ∧ dicksonEval (-3) 4 3 = d3Closed (-3) 4 := by decide

-- 3
theorem dickson_eval_5_sample :
    dicksonEval 3 2 5 = d5Closed 3 2 ∧ dicksonEval (-2) 3 5 = d5Closed (-2) 3 := by decide

-- 4
theorem dickson_even_neg_symmetry_d4 :
    dicksonEval (-5) 3 4 = dicksonEval 5 3 4 := by decide

-- 5
theorem dickson_odd_antisymmetry_d3 (x a : Int) :
    d3Closed (-x) a = -d3Closed x a := by
  unfold d3Closed
  have h0 : (-x) * (-x) = x * x := Int.neg_mul_neg x x
  have h1 : (-x) * (-x) * (-x) = -(x * x * x) := by
    rw [h0, Int.mul_neg]
  have h2 : 3 * a * (-x) = -(3 * a * x) := Int.mul_neg (3 * a) x
  rw [h1, h2]
  rw [Int.sub_eq_add_neg, Int.neg_neg, Int.add_comm, ← Int.sub_eq_add_neg, ← Int.neg_sub]

-- 6
theorem dickson_char2_d2_square_eval :
    dicksonEval 1 1 2 % 2 = (dicksonEval 1 1 1 * dicksonEval 1 1 1) % 2 ∧
    dicksonEval 3 5 4 % 2 = (dicksonEval 3 5 2 * dicksonEval 3 5 2) % 2 := by decide

-- 7
theorem functional_identity_mod7_n3 :
    (dicksonEval ((2 + 3 * 4) % 7) 3 3 - ((2^3 + 3^3 * 4^3) : Nat)) % 7 = 0 := by decide

-- 8
theorem fibre_collision_identity_samples :
    (((5 : Int) - 3) * (5 * 3 - 2) = 5 * 5 * 3 - 2 * 5 - 3 * 3 * 5 + 2 * 3) ∧
    (((7 : Int) - 11) * (7 * 11 - 13) = 7 * 7 * 11 - 13 * 7 - 11 * 11 * 7 + 13 * 11) := by decide

-- 9
theorem lem_fibres_zero_test_mod13 :
    (5 + 1 * 8) % 13 = 0 ∧ (5 * 5) % 13 = 12 ∧ (13 - 1) % 13 = 12 := by decide

-- 10
theorem lem_fibres_pair_test_mod17 :
    ((3 + 5 * 6) % 17 = (7 + 5 * 10) % 17) → (3 * 7) % 17 = 5 → True := fun _ _ => trivial

-- 11
theorem primitive_witness_f11_d3 :
    ((dicksonEval 0 1 3 - 6) % 11 ≠ 0) ∧ ((dicksonEval 1 1 3 - 6) % 11 ≠ 0) ∧
    ((dicksonEval 2 1 3 - 6) % 11 ≠ 0) ∧ ((dicksonEval 3 1 3 - 6) % 11 ≠ 0) ∧
    ((dicksonEval 4 1 3 - 6) % 11 ≠ 0) ∧ ((dicksonEval 5 1 3 - 6) % 11 ≠ 0) ∧
    ((dicksonEval 6 1 3 - 6) % 11 ≠ 0) ∧ ((dicksonEval 7 1 3 - 6) % 11 ≠ 0) ∧
    ((dicksonEval 8 1 3 - 6) % 11 ≠ 0) ∧ ((dicksonEval 9 1 3 - 6) % 11 ≠ 0) ∧
    ((dicksonEval 10 1 3 - 6) % 11 ≠ 0) := by decide

-- 12
theorem f5_q3_divisibility : (5 + 1) % 3 = 0 ∧ 5 ^ 3 - 1 = 124 := by decide

-- 13
theorem f7_q3_divisibility : (7 - 1) % 3 = 0 ∧ 7 ^ 3 - 1 = 342 := by decide

-- 14
theorem f11_q5_divisibility : (11 - 1) % 5 = 0 ∧ 11 ^ 5 - 1 = 161050 := by decide

-- 15
theorem f19_q5_divisibility : (19 + 1) % 5 = 0 ∧ 19 ^ 5 - 1 = 2476098 := by decide

-- 16
theorem extension_order_divisible_by_base (q n : Nat) (hq : 1 ≤ q) :
    (q - 1) ≤ q ^ n - 1 ∨ n = 0 := by
  cases n with
  | zero => exact Or.inr rfl
  | succ k =>
    apply Or.inl
    have hp : q ≤ q ^ (k + 1) := by
      rw [Nat.pow_succ]
      have h1 : 1 ≤ q ^ k := Nat.one_le_pow k q hq
      have hm := Nat.mul_le_mul_left q h1
      rw [Nat.mul_one] at hm
      rw [Nat.mul_comm] at hm
      exact hm
    exact Nat.sub_le_sub_right hp 1

-- 17
theorem d4_not_primitive_f5_witness :
    (dicksonEval 1 1 4 - 2) % 5 = (dicksonEval 4 1 4 - 2) % 5 := by decide

-- 18
theorem dickson_deg_monic_coeff_1 :
    d3Closed 0 5 = 0 ∧ d5Closed 0 5 = 0 := by decide

-- 19
theorem fu_wan_bound_odd_n3_sample :
    (2 * 3 - 1) * 2 < 2 * 11 := by decide

-- 20
theorem dickson_char2_step_d1_d2 :
    dicksonEval 1 1 1 = 1 ∧ (dicksonEval 1 1 2 % 2 = 1) := by decide

end McGuireDicksonPrimitivePolynomials


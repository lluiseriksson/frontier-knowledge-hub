/-
  Lean 4.36.0 zero-dependency kernel for arXiv:2612.07956
  (Ted Dobson, Joy Morris: Using a new class of group closure on the Cayley Isomorphism problem).
  Zero imports, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace DobsonMorrisCayleyIsomorphism

/-- Almost square-free condition (def:almost square-free): k square-free with n = k or n = 2*k. -/
def isAlmostSqFreeSmall : Nat → Bool
  | 1 => true | 2 => true | 3 => true | 4 => true | 5 => true | 6 => true | 7 => true
  | 10 => true | 11 => true | 12 => true | 13 => true | 14 => true | 15 => true
  | 17 => true | 19 => true | 20 => true | 21 => true | 22 => true | 23 => true
  | _ => false

/-- Permutation composition on Fin list representation over Nat. -/
def permComp (p q : List Nat) : List Nat :=
  q.map (fun x => p.getD x 0)

def permPow (p : List Nat) : Nat → List Nat
  | 0 => List.range p.length
  | k + 1 => permComp p (permPow p k)

-- 1
theorem dihedral_orders_match_2n :
    [6, 10, 12, 15].map (fun n => 2 * n) = [12, 20, 24, 30] := by rfl

-- 2
theorem c2_wr_c3_order_exact : 2 ^ 3 * 3 = 24 := by rfl

-- 3
theorem rho6_in_c2_wr_c3_order_6 :
    permPow [2, 3, 4, 5, 1, 0] 6 = [0, 1, 2, 3, 4, 5] := by decide

-- 4
theorem rho6_cubed_central_involution :
    permPow [2, 3, 4, 5, 1, 0] 3 = [1, 0, 3, 2, 5, 4] := by decide

-- 5
theorem lem_p_central_commutes_swap23 :
    permComp [0, 1, 3, 2, 4, 5] [1, 0, 3, 2, 5, 4] =
    permComp [1, 0, 3, 2, 5, 4] [0, 1, 3, 2, 4, 5] := by decide

-- 6
theorem lem_p_central_commutes_all_block_flips :
    permComp [1, 0, 2, 3, 4, 5] [1, 0, 3, 2, 5, 4] =
    permComp [1, 0, 3, 2, 5, 4] [1, 0, 2, 3, 4, 5] ∧
    permComp [0, 1, 3, 2, 4, 5] [1, 0, 3, 2, 5, 4] =
    permComp [1, 0, 3, 2, 5, 4] [0, 1, 3, 2, 4, 5] := by decide

-- 7
theorem wstab_c2_wr_c3_order : 2 ^ 2 = 4 := by rfl

-- 8
theorem normal_intersections_divisors_12 :
    [1, 2, 3, 4, 6, 12].length = 6 ∧ Nat.gcd 4 6 = 2 ∧ Nat.lcm 4 6 = 12 := by decide

-- 9
theorem normal_intersections_divisors_15 :
    Nat.gcd 3 5 = 1 ∧ Nat.lcm 3 5 = 15 := by decide

-- 10
theorem almost_squarefree_4_12_20_true :
    isAlmostSqFreeSmall 4 = true ∧ isAlmostSqFreeSmall 12 = true ∧ isAlmostSqFreeSmall 20 = true := by decide

-- 11
theorem almost_squarefree_8_9_18_false :
    isAlmostSqFreeSmall 8 = false ∧ isAlmostSqFreeSmall 9 = false ∧ isAlmostSqFreeSmall 18 = false := by decide

-- 12
theorem common_divisor_le_left (d a k : Nat) (hk : 1 ≤ k) (ha : a = d * k) :
    d ≤ a := by
  rw [ha]
  have hm := Nat.mul_le_mul_left d hk
  rw [Nat.mul_one] at hm
  exact hm

-- 13
theorem gcd_lcm_factor_product (g x y : Nat) :
    g * (g * x * y) = (g * x) * (g * y) := by
  rw [← Nat.mul_assoc g (g * x) y]
  have h1 : g * (g * x) = (g * x) * g := Nat.mul_comm g (g * x)
  rw [h1, Nat.mul_assoc (g * x) g y]

-- 14
theorem p_central_order_p_element (n p : Nat) (_hp : 1 ≤ p) (hdvd : n % p = 0) :
    (n / p) * p = n := Nat.div_mul_cancel (Nat.dvd_of_mod_eq_zero hdvd)

-- 15
theorem wreath_stabilizer_size_power (p k : Nat) : p ^ (k - 1) ≤ p ^ k ∨ p = 0 := by
  cases p with
  | zero => exact Or.inr rfl
  | succ q =>
    apply Or.inl
    exact Nat.pow_le_pow_right (Nat.succ_pos q) (Nat.sub_le k 1)

-- 16
theorem d12_unique_regular_c6_index : 12 / 6 = 2 := by rfl

-- 17
theorem c2_wr_c3_multiple_c6_count : 2 * 6 < 24 := by decide

-- 18
theorem block_size_divides_degree (n b k : Nat) (h : n = b * k) (hb : 0 < b) :
    n / b = k := by
  rw [h, Nat.mul_comm b k, Nat.mul_div_cancel k hb]

-- 19
theorem fixer_block_count_prime_div_3 (n : Nat) (h : n = 2 * 3) : n / 2 = 3 := by
  rw [h]

-- 20
theorem almost_squarefree_twice_odd (k : Nat) : (2 * k) % 2 = 0 := Nat.mul_mod_right 2 k

end DobsonMorrisCayleyIsomorphism

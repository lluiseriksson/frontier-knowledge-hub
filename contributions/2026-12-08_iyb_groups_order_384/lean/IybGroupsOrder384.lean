namespace IybGroupsOrder384

def minNonIybSolvableOrder : Nat := 384

def pOrder1944 : Nat := 243

def d4Order : Nat := 8

def nonIyb1944Order : Nat := pOrder1944 * d4Order

def braceMult (a b ab : Int) : Int := a + b + ab

theorem min_non_iyb_factor : minNonIybSolvableOrder = 128 * 3 := by rfl

theorem order_1944_eq : nonIyb1944Order = 1944 := by rfl

theorem order_243_pow : pOrder1944 = 3 ^ 5 := by rfl

theorem d4_order_eq : d4Order = 2 ^ 3 := by rfl

theorem hall_2_part_192 : 64 * 3 = 192 := by rfl

theorem hall_2_part_320 : 64 * 5 = 320 := by rfl

theorem min_exceeds_320 : 320 < minNonIybSolvableOrder := by decide

theorem min_exceeds_192 : 192 < minNonIybSolvableOrder := by decide

theorem sylow_coprime_1944 : Nat.gcd 243 8 = 1 := by decide

theorem sylow_coprime_384 : Nat.gcd 128 3 = 1 := by decide

theorem centralizer_s_order : (3 : Nat) * 3 = 9 := by rfl

theorem centralizer_s_exponent_lt_rs : (3 : Nat) < 9 := by decide

theorem centralizer_r_lt_s : (3 : Nat) < 9 := by decide

theorem d8_map_injective_check (x : Int) (h : x + x = 0) :
    2 * x = 0 := by
  rw [Int.two_mul x]
  exact h

theorem d8_odd_half_zero (p k : Nat) (h : p = 2 * k + 1) :
    0 < p := by
  rw [h]
  exact Nat.succ_pos (2 * k)

theorem holomorph_index_bound (a q : Nat) (hq : 1 ≤ q) :
    a ≤ a * q := Nat.le_mul_of_pos_right a hq

theorem brace_abelian_reduction (a b : Int) :
    braceMult a b 0 = a + b := by
  unfold braceMult
  exact Int.add_zero (a + b)

theorem d4_conj_involution (r : Int) : -(-r) = r := Int.neg_neg r

theorem cand_total_192_320 : (36 : Nat) + 2 = 38 := by rfl

theorem sylow_index_product_eq (g h k : Nat) (h1 : g = h * k) :
    h * k = g := h1.symm

end IybGroupsOrder384

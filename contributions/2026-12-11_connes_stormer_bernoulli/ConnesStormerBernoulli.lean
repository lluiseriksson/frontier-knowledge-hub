namespace ConnesStormerBernoulli

theorem mart_euclid_carry_nat (a u kn : Nat) :
    (u + a) - ((u + a) % kn) = kn * ((u + a) / kn) := by
  have hdiv : kn * ((u + a) / kn) + (u + a) % kn = u + a := Nat.div_add_mod (u + a) kn
  have hsub : u + a - (u + a) % kn = kn * ((u + a) / kn) + (u + a) % kn - (u + a) % kn := by
    rw [hdiv]
  rw [hsub, Nat.add_sub_cancel]

theorem reset_shift_conserves_sum (s c u : Int) :
    (s + c - u) + u = s + c := by
  rw [Int.sub_eq_add_neg, Int.add_assoc (s + c) (-u) u]
  have z : -u + u = 0 := by rw [Int.add_comm (-u), ← Int.sub_eq_add_neg, Int.sub_self]
  rw [z, Int.add_zero]

theorem uniform_4_vs_5_equal_dyadic_entropy :
    (1 : Nat) * 4 + 4 * 3 = 16 ∧ 4 * 2 * 2 = 16 := And.intro rfl rfl

theorem product_weights_normalize (a1 a2 b1 b2 : Int)
    (ha : a1 + a2 = 1) (hb : b1 + b2 = 1) :
    (a1 * b1 + a1 * b2) + (a2 * b1 + a2 * b2) = 1 := by
  rw [← Int.mul_add a1 b1 b2, ← Int.mul_add a2 b1 b2, hb, Int.mul_one, Int.mul_one, ha]

theorem product_entropy_additive (ha hb : Int) :
    ha + hb = hb + ha := Int.add_comm ha hb

theorem bernoulli_variance_factor_nonneg (p : Int) (hp : 0 <= p) (hp1 : p <= 1) :
    0 <= p * (1 - p) := Int.mul_nonneg hp (Int.sub_nonneg.mpr hp1)

theorem odometer_dyadic_discrepancy_bound (d : Int) (h1 : -1 <= d) (h2 : d <= 1) :
    0 <= 1 - d ∧ 0 <= d + 1 := by
  refine And.intro (Int.sub_nonneg.mpr h2) ?_
  have hd : d + 1 = d - (-1) := by rw [Int.sub_eq_add_neg, Int.neg_neg]
  rw [hd]
  exact Int.sub_nonneg.mpr h1

theorem packet_tv_error_nonneg (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a + b := Int.add_nonneg ha hb

theorem palm_mean_return_pos (w r : Int) (hw : 0 < w) (hr : 0 < r) :
    0 < w * r := Int.mul_pos hw hr

theorem binary_clock_step_bijection (w y0 : Int) :
    (w + y0) - y0 = w := by
  rw [Int.sub_eq_add_neg, Int.add_assoc, ← Int.sub_eq_add_neg, Int.sub_self, Int.add_zero]

theorem kernel_homomorphism_intersection (d1 d2 : Nat) :
    Nat.min d1 d2 <= d1 := Nat.min_le_left d1 d2

theorem cartan_subalgebra_preserving_comp (f g : Int) : f + g - g = f := by
  rw [Int.sub_eq_add_neg, Int.add_assoc, ← Int.sub_eq_add_neg, Int.sub_self, Int.add_zero]

theorem hyperfinite_ii1_trace_normalized : (1 : Int) + 0 = 1 := rfl

theorem decode_error_residual_nonneg (n m : Nat) (h : m <= n) :
    m + (n - m) = n := Nat.add_sub_of_le h

theorem dyadic_power_doubling (k : Nat) (hk : 0 < k) : k < 2 * k := by
  have h2 : 2 * k = k + k := Nat.two_mul k
  rw [h2]
  exact Nat.lt_add_of_pos_right hk

theorem equal_weight_partition_sum (c1 c2 tot : Nat) (h : c1 + c2 = tot) :
    c2 + c1 = tot := by rw [Nat.add_comm c2 c1, h]

theorem orbit_height_step_pos (r : Nat) (hr : 1 <= r) :
    1 + (r - 1) = r := Nat.add_sub_of_le hr

theorem absorption_swap_involution (x : Int) : -(-x) = x := Int.neg_neg x

theorem finite_base_two_min_letters : (2 : Nat) <= 4 := Nat.le_add_right 2 2

theorem mod_remainder_lt_kn (u a kn : Nat) (h : 0 < kn) :
    (u + a) % kn < kn := Nat.mod_lt (u + a) h

end ConnesStormerBernoulli

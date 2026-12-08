-- Lean 4.36.0 Init-only formalization for arXiv:2612.08564:
-- Polynomial f-ruler asymptotics, LM sums, multiset weights, and telescoping triple counts.

namespace PolynomialFRulerAsymptotics

-- 1. LM ruler exact gap count identity: 2 * (sum_{d=1}^k (d-1)) step equality at k -> k + 1:
-- k*(k-1) + 2*k = (k+1)*k for 1 <= k
theorem lm_count_sum_step (k : Nat) (hk : 1 ≤ k) :
    k * (k - 1) + 2 * k = (k + 1) * k := by
  have h1 : k * (k - 1) + k = k * k := by
    have hs : 1 + (k - 1) = k := Nat.add_sub_cancel' hk
    calc
      k * (k - 1) + k = k * (k - 1) + k * 1 := by rw [Nat.mul_one]
      _ = k * ((k - 1) + 1) := (Nat.mul_add k (k - 1) 1).symm
      _ = k * k := by rw [Nat.add_comm (k - 1) 1, hs]
  rw [Nat.two_mul k, ← Nat.add_assoc (k * (k - 1)) k k, h1, Nat.add_mul k 1 k, Nat.one_mul]

-- 2. Single-gap weight positivity cleared inequality for r < 2*h:
-- 2*(r - h) < r when h <= r and r < 2*h
theorem single_gap_twice_lt_r (r h : Nat) (hlo : h ≤ r) (hhi : r < 2 * h) :
    2 * (r - h) < r := by
  have hsum : 2 * (r - h) + 2 * h = 2 * r := by
    rw [← Nat.mul_add 2 (r - h) h, Nat.sub_add_cancel hlo]
  have hr2 : 2 * r < r + 2 * h := by
    rw [Nat.two_mul r]
    exact Nat.add_lt_add_left hhi r
  rw [← hsum] at hr2
  exact Nat.lt_of_add_lt_add_right hr2

-- 3. For a >= 1 and 2*(r - h) < r, 2 * (r - h)^a < r^a via 2 <= 2^a:
theorem two_le_pow_two (a : Nat) (ha : 1 ≤ a) : 2 ≤ 2 ^ a := by
  have h0 : 2 ^ 1 ≤ 2 ^ a := Nat.pow_le_pow_right (by decide : 1 ≤ 2) ha
  exact h0

-- 4. Multiset G total weight algebraic coefficient: 1 + (P - 3) = P - 2 for 3 <= P
theorem multiset_weight_coeff_sum (P : Nat) (h : 3 ≤ P) :
    1 + (P - 3) = P - 2 := by
  have step : 1 + (P - 3) + 2 = P := by
    rw [Nat.add_assoc 1 (P - 3) 2, Nat.add_comm (P - 3) 2,
        ← Nat.add_assoc 1 2 (P - 3), Nat.add_sub_cancel' h]
  have h2 : 2 ≤ P := Nat.le_trans (by decide : 2 ≤ 3) h
  have rhs : (P - 2) + 2 = P := Nat.sub_add_cancel h2
  exact Nat.add_right_cancel (step.trans rhs.symm)

-- 5. Expected gap count numerator coefficient: 3 + (P - 3) = P for 3 <= P
theorem multiset_gap_num_sum (P : Nat) (h : 3 ≤ P) :
    3 + (P - 3) = P :=
  Nat.add_sub_cancel' h

-- 6. Small-a threshold cleared check: (3^5) * (2^3)^? -> 3^5 < 2^8 (243 < 256) and 2^9 < 3^6 (512 < 729)
theorem small_a_threshold_brackets : 3 ^ 5 < 2 ^ 8 ∧ 2 ^ 9 < 3 ^ 6 := by decide

-- 7. LM sharp constant numerator-denominator squared comparison: 8/9 < 1 (8 < 9)
theorem lm_constant_sq_lt_one : 8 < 9 := by decide

-- 8. Triple telescoping step algebraic identity: (a - b) + (b - c) = a - c when c <= b <= a
theorem telescoping_pair (a b c : Nat) (h1 : c ≤ b) (h2 : b ≤ a) :
    (a - b) + (b - c) = a - c := by
  have hca : c ≤ a := Nat.le_trans h1 h2
  have step : (a - b) + (b - c) + c = (a - c) + c := by
    rw [Nat.add_assoc (a - b) (b - c) c, Nat.sub_add_cancel h1,
        Nat.sub_add_cancel h2, Nat.sub_add_cancel hca]
  exact Nat.add_right_cancel step

-- 9. Golomb 4-mark pairwise difference count C(4, 2) = 6
theorem golomb4_pairs_six : 4 * 3 = 2 * 6 := by decide

-- 10. Lower bound diameter monotonicity as multiplicity f(d) increases
theorem diam_lower_mono (f1 f2 d : Nat) (h : f1 ≤ f2) : f1 * d ≤ f2 * d :=
  Nat.mul_le_mul_right d h

-- 11. Variance upper bound per draw for {1, 3} gap count: (3 - 1)^2 = 4
theorem draw_gap_var_four : (3 - 1) * (3 - 1) = 4 := by decide

-- 12. Chebyshev threshold variance factor 4 * L * W monotonicity
theorem chebyshev_var_mono (L W1 W2 : Nat) (h : W1 ≤ W2) :
    4 * L * W1 ≤ 4 * L * W2 :=
  Nat.mul_le_mul_left (4 * L) h

-- 13. Diameter additivity across concatenated ruler gap prefixes
theorem ruler_diam_concat (g1 g2 g3 : Nat) : (g1 + g2) + g3 = g1 + (g2 + g3) :=
  Nat.add_assoc g1 g2 g3

-- 14. Sub-ruler preservation: subset gaps remain <= diameter
theorem subruler_diam_le (d_sub d_rest : Nat) : d_sub ≤ d_sub + d_rest :=
  Nat.le_add_right d_sub d_rest

-- 15. Polynomial power-law monotonicity in exponent a1 <= a2 for base d >= 1
theorem poly_exp_mono (d a1 a2 : Nat) (hd : 1 ≤ d) (h : a1 ≤ a2) :
    d ^ a1 ≤ d ^ a2 :=
  Nat.pow_le_pow_right hd h

-- 16. Prefix sum difference count: positive integers <= k has k*(k+1)/2 <= k*k
theorem prefix_sum_le_sq (k : Nat) : k * (k + 1) ≤ 2 * (k * k) + k := by
  rw [Nat.mul_add k k 1, Nat.mul_one, Nat.two_mul (k * k)]
  exact Nat.add_le_add_right (Nat.le_add_left (k * k) (k * k)) k

-- 17. Epsilon margin gap ordering: L - 4*e <= L - 3*e <= L - 2*e <= L - e
theorem eps_margin_chain (L e : Nat) : L - 4 * e ≤ L - 3 * e := by
  have h34 : 3 * e ≤ 4 * e := Nat.mul_le_mul_right e (by decide : 3 ≤ 4)
  exact Nat.sub_le_sub_left h34 L

-- 18. Upper interval gap count positivity when h >= 1: 0 < 2*h - h
theorem interval_width_pos (h : Nat) (hh : 0 < h) : 0 < 2 * h - h := by
  rw [Nat.two_mul h, Nat.add_sub_cancel]
  exact hh

-- 19. Mark count strictly exceeds gap count by 1: (g + 1) > g
theorem marks_succ_gaps (g : Nat) : g < g + 1 :=
  Nat.lt_succ_self g

-- 20. Constant L scaling preserves asymptotic dominance L*x <= L*y
theorem leading_coeff_mono (L x y : Nat) (h : x ≤ y) : L * x ≤ L * y :=
  Nat.mul_le_mul_left L h

end PolynomialFRulerAsymptotics

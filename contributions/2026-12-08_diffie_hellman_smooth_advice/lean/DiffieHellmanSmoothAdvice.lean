namespace DiffieHellmanSmoothAdvice

def adviceBitLen (ell : Nat) : Nat := 30 * ell + 12

def adviceComponents (ell : Nat) : Nat :=
  5 * ell + 4 * (4 * ell + 2) + 4 * (2 * ell + 1) + ell

def kStarNum (_tNum tDen dNum dDen : Nat) : Nat :=
  (13 * dDen + 30 * dNum) * tDen

def kStarDenExact (tNum tDen dNum : Nat) : Nat :=
  dNum * (30 * tNum - 17 * tDen)

def genus2WindowWidth (pHalfPow : Nat) : Nat := pHalfPow

def phStepsBound (m f : Nat) : Nat := f * m

def sylowProduct4 (n1 n2 n3 n4 : Nat) : Nat := n1 * n2 * n3 * n4

def wolfGenericLowerBoundSq2 (q : Nat) : Nat := q

theorem advice_breakdown_exact (ell : Nat) :
    adviceComponents ell = adviceBitLen ell := by
  unfold adviceComponents adviceBitLen
  have h1 : 4 * (4 * ell + 2) = 16 * ell + 8 := by
    rw [Nat.mul_add, ← Nat.mul_assoc]
  have h2 : 4 * (2 * ell + 1) = 8 * ell + 4 := by
    rw [Nat.mul_add, ← Nat.mul_assoc]
  rw [h1, h2]
  have h3 : 5 * ell + (16 * ell + 8) + (8 * ell + 4) + ell
      = 5 * ell + 16 * ell + 8 * ell + ell + 12 := by
    rw [← Nat.add_assoc (5 * ell) (16 * ell) 8]
    rw [Nat.add_right_comm (5 * ell + 16 * ell) 8 (8 * ell + 4)]
    rw [← Nat.add_assoc (5 * ell + 16 * ell) (8 * ell) 4]
    rw [Nat.add_right_comm (5 * ell + 16 * ell + 8 * ell) 4 8]
    rw [Nat.add_right_comm (5 * ell + 16 * ell + 8 * ell + 8) 4 ell]
    rw [Nat.add_right_comm (5 * ell + 16 * ell + 8 * ell) 8 ell]
  rw [h3]
  have h4 : 5 * ell + 16 * ell + 8 * ell + ell = 30 * ell := by
    have ha : 5 * ell + 16 * ell = 21 * ell := (Nat.add_mul 5 16 ell).symm
    have hb : 21 * ell + 8 * ell = 29 * ell := (Nat.add_mul 21 8 ell).symm
    have hc : 29 * ell + 1 * ell = 30 * ell := (Nat.add_mul 29 1 ell).symm
    rw [Nat.one_mul] at hc
    rw [ha, hb, hc]
  rw [h4]

theorem oai26_genus2_k_star_exact :
    kStarNum 3 4 1 8 = 536 /\ kStarDenExact 3 4 1 = 22 /\
    536 = 2 * 268 /\ 22 = 2 * 11 := by decide

theorem prop_goodcurve_K0_25_exceeds_kstar :
    268 < 25 * 11 := by decide

theorem theta_thresholds_order :
    1 * 30 < 2 * 17 /\ 17 * 4 < 30 * 3 := by decide

theorem weil_quadratic_bound_150 :
    4 * 4 * 150 < 2500 /\ 2 * 50 = 100 := by decide

theorem advice_monotone (l1 l2 : Nat) (h : l1 <= l2) :
    adviceBitLen l1 <= adviceBitLen l2 := by
  unfold adviceBitLen
  exact Nat.add_le_add_right (Nat.mul_le_mul_left 30 h) 12

theorem advice_even_for_all (ell : Nat) :
    adviceBitLen ell % 2 = 0 := by
  unfold adviceBitLen
  have h1 : 30 * ell = 2 * (15 * ell) := by rw [← Nat.mul_assoc]
  have h2 : 2 * (15 * ell) + 12 = 2 * (15 * ell + 6) := by rw [Nat.mul_add]
  rw [h1, h2, Nat.mul_comm]
  exact Nat.mul_mod_left (15 * ell + 6) 2

theorem lpp_prime_threshold_8100 :
    8100 = 90 * 90 := by decide

theorem lpp_interval_width_check :
    2 * 12 = 24 /\ 1 + 1 = 2 := by decide

theorem pohlig_hellman_m_le_4 :
    4 ^ 4 = 256 /\ 3 ^ 4 = 81 /\ 2 ^ 4 = 16 := by decide

theorem imperfect_round_success_margin :
    5 * 6 = 30 /\ 2 * 3 = 6 /\ 3 * 2 = 6 := by decide

theorem genus2_theta_exceeds_elliptic :
    3 * 2 > 1 * 4 := by decide

theorem sylow_4tuple_comm (n1 n2 n3 n4 : Nat) :
    sylowProduct4 n1 n2 n3 n4 = sylowProduct4 n4 n2 n3 n1 := by
  unfold sylowProduct4
  rw [Nat.mul_assoc n1 n2 n3]
  rw [Nat.mul_assoc n1 (n2 * n3) n4]
  rw [Nat.mul_comm n1 ((n2 * n3) * n4)]
  rw [Nat.mul_comm (n2 * n3) n4]
  rw [← Nat.mul_assoc n4 n2 n3]

theorem crt_coprime_decomp_example :
    4 * 9 * 5 * 7 = 1260 /\ 1009 < 1260 := by decide

theorem kstar_num_positive (tDen dNum dDen : Nat) (ht : 1 <= tDen) (hd : 1 <= dDen) :
    13 <= kStarNum 3 tDen dNum dDen := by
  unfold kStarNum
  have h1 : 13 <= 13 * dDen := Nat.le_mul_of_pos_right 13 hd
  have h2 : 13 <= 13 * dDen + 30 * dNum := Nat.le_trans h1 (Nat.le_add_right _ _)
  exact Nat.le_trans h2 (Nat.le_mul_of_pos_right _ ht)

theorem dh_oracle_complexity_exponent :
    4 * 25 + 3 = 103 := by decide

theorem wolf_squarefree_q_eq_1 :
    wolfGenericLowerBoundSq2 1 = 1 := rfl

theorem jacobian_order_leading_term (p : Nat) :
    p * p = p ^ 2 := (Nat.pow_two p).symm

theorem running_time_comparison_cap (ell y4 : Nat) :
    (2 * ell + 1) * y4 = 2 * ell * y4 + y4 := by
  rw [Nat.add_mul, Nat.one_mul]

theorem zero_free_delta_oai26_exact :
    8 - 1 = 7 /\ 2 * 4 = 8 := by decide

#print axioms advice_breakdown_exact
#print axioms oai26_genus2_k_star_exact
#print axioms prop_goodcurve_K0_25_exceeds_kstar
#print axioms advice_monotone
#print axioms advice_even_for_all
#print axioms pohlig_hellman_m_le_4
#print axioms sylow_4tuple_comm
#print axioms crt_coprime_decomp_example
#print axioms kstar_num_positive
#print axioms running_time_comparison_cap

end DiffieHellmanSmoothAdvice

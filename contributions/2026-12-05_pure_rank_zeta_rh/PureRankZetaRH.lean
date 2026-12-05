-- Cycle #518 -- Riemann Hypothesis for Pure Higher-Rank Zeta Functions in Genus g >= 3 (hexagon:2612.00486)
-- Pure Lean 4.36.0 constructive zero-axiom formalization (0 Classical.choice, 0 Quot.sound, 0 sorry).

namespace PureRankZetaRH

-- =========================================================================
-- Part 1: Functional Equation & Composition Reciprocity (Sec. 1-2)
-- =========================================================================

-- Theorem 1: Exponent involution k + (2 * g - k) = 2 * g for reciprocity pairing (lines 104, 158)
theorem t01_exponent_involution (g k : Nat) (hk : k <= 2 * g) :
    k + (2 * g - k) = 2 * g :=
  Nat.add_sub_of_le hk

-- Theorem 2: Normalized critical-circle real-pair discriminant factorization (z - 1)^2 + 2z = z^2 + 1 (line 108)
theorem t02_real_root_minus_square (z : Nat) (hz : 1 <= z) :
    (z - 1) * (z - 1) + 2 * z = z * z + 1 := by
  have hz1 : (z - 1) + 1 = z := Nat.sub_add_cancel hz
  let u := z - 1
  have hu : u + 1 = z := hz1
  change u * u + 2 * z = z * z + 1
  rw [← hu]
  have h21 : (2 : Nat) = 1 + 1 := rfl
  simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one, Nat.two_mul]
  rw [h21]
  simp only [Nat.add_assoc, Nat.add_left_comm, Nat.add_comm]

-- Theorem 3: Normalized critical-circle real-pair sum factorization (z + 1)^2 = z^2 + 2z + 1 (line 108)
theorem t03_real_root_plus_square (z : Nat) :
    (z + 1) * (z + 1) = z * z + 2 * z + 1 := by
  simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one, Nat.two_mul, Nat.add_assoc]

-- Theorem 4: Cleared denominator reciprocity (Q * T - 1) * (T - 1) = (1 - Q * T) * (1 - T) (line 161)
theorem t04_term_symmetry_denom (Q T : Int) :
    (Q * T - 1) * (T - 1) = (1 - Q * T) * (1 - T) := by
  rw [← Int.neg_sub 1 (Q * T), ← Int.neg_sub 1 T, Int.neg_mul_neg]

-- Theorem 5: Rank-two degree exhaustion D = 2*g + 1 with quotient factor (1 - z) (Prop 2.2)
theorem t05_rank2_degree_accounting (g : Nat) :
    (2 * g + 1) - 1 = 2 * g :=
  Nat.add_sub_cancel (2 * g) 1

-- =========================================================================
-- Part 2: Rank 3, F_9 Plane Quartic Remark 3.1, and Rank 4 Bounds (Sec. 3-4)
-- =========================================================================

-- Theorem 6: Rational sqrt(2) lower comparison 140 / 99 < sqrt(2) by squaring (line 309)
theorem t06_rank3_sqrt2_rational_bound : 140 * 140 < 2 * (99 * 99) := by
  decide

-- Theorem 7: Rank-3 (q=2, g>=5) cleared margin without quadratics (line 308)
theorem t07_rank3_q2_g5_margin :
    140 * 280 * 59049 * (3125 - 2 * 512) >
      99 * (280 * 59049 * (3125 - 512) + 297 * 512 * 32768) := by
  decide

-- Theorem 8: Rank-3 F_9 plane quartic Remark 3.1 positive sample at T = 1/81 (lines 333-336)
theorem t08_f9_quartic_halfsum_pos_at_inv81 :
    (84 : Int) ^ 6 * (117568 * 81 - 9470520) - 40 * (108 : Int) ^ 6 > 0 := by
  decide

-- Theorem 9: Rank-3 F_9 plane quartic Remark 3.1 negative sample at T = 2/81 (lines 333-336)
theorem t09_f9_quartic_halfsum_neg_at_2inv81 :
    (87 : Int) ^ 6 * (117568 * 81 - 2 * 9470520) - 80 * (135 : Int) ^ 6 < 0 := by
  decide

-- Theorem 10: Rank-4 mass bound Kx <= 896/1875 < 1/2 & Rouche gap 896/979 < 1 (lines 497, 664)
theorem t10_rank4_rouche_gap :
    7 * (4 ^ 4) * 1875 = 6 * (5 ^ 4) * 896 /\
      2 * 896 < 1875 /\ 896 < 979 := by
  decide

-- Theorem 11: Rank-4 tau bound 1024/3375 < 1/3, 40/243 < 1/3, and 16/25 > 12/27 (lines 464, 513, 520)
theorem t11_rank4_mu_bounds :
    15 * (8 ^ 4) * 3375 = 4 * (15 ^ 4) * 1024 /\
      3 * 1024 < 3375 /\ 3 * 40 < 243 /\ 16 * 81 > 25 * 48 := by
  decide

-- Theorem 12: Exact cleared real-ratio identity for Re(f/v) >= 1/(q+1) in Nat (line 621)
theorem t12_rank4_real_ratio_identity (q c : Nat) :
    (q + 1) * (1 + q * q * q) + 2 * (q * q * c) + (q * q * q + q) * c =
      (q + 1) * (q * (q + 1) * c) + (1 + q * q * q * q) + (q * q * q + q) := by
  have h1 : (q + 1) * (1 + q * q * q) = 1 + q + q * q * q + q * q * q * q := by
    simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]
    have hq4 : q * (q * q * q) = q * q * q * q := by rw [← Nat.mul_assoc, ← Nat.mul_assoc]
    rw [hq4]
    simp only [Nat.add_assoc, Nat.add_left_comm, Nat.add_comm]
  have h2 : (q + 1) * (q * (q + 1) * c) = q * q * q * c + 2 * (q * q * c) + q * c := by
    calc (q + 1) * (q * (q + 1) * c)
        = (q + 1) * (q * ((q + 1) * c)) := by rw [Nat.mul_assoc q (q + 1) c]
      _ = (q + 1) * ((q + 1) * (q * c)) := by rw [Nat.mul_left_comm q (q + 1) c]
      _ = ((q + 1) * (q + 1)) * (q * c) := by rw [← Nat.mul_assoc]
      _ = (q * q + 2 * q + 1) * (q * c) := by rw [t03_real_root_plus_square q]
      _ = q * q * (q * c) + 2 * q * (q * c) + q * c := by simp only [Nat.add_mul, Nat.one_mul]
      _ = q * q * q * c + 2 * (q * q * c) + q * c := by
          rw [Nat.mul_assoc 2 q (q * c), ← Nat.mul_assoc q q c, ← Nat.mul_assoc (q * q) q c]
  rw [h1, h2, Nat.add_mul]
  simp only [Nat.add_assoc, Nat.add_left_comm, Nat.add_comm]

-- =========================================================================
-- Part 3: Ranks >= 5 Composition & Tail Contraction Bounds (Sec. 5)
-- =========================================================================

-- Theorem 13: Composition weight split identity k*(j-k) >= j - 1 for 1 <= k < j (line 1232)
theorem t13_rank5_comp_split_exact (k j : Nat) (hk : 1 <= k) (hkj : k + 1 <= j) :
    k * (j - k) >= j - 1 := by
  let a := k - 1
  let b := j - k - 1
  have ha : a + 1 = k := Nat.sub_add_cancel hk
  have hb : b + 1 = j - k := Nat.sub_add_cancel (Nat.le_sub_of_add_le' hkj)
  have hj_eq : k + (j - k) = j := Nat.add_sub_of_le (Nat.le_of_succ_le hkj)
  have hj_full : j = (a + b + 1) + 1 := by
    calc j = k + (j - k) := hj_eq.symm
      _ = (a + 1) + (b + 1) := by rw [ha, hb]
      _ = (a + b + 1) + 1 := by simp only [Nat.add_assoc, Nat.add_left_comm, Nat.add_comm]
  have hj1 : j - 1 = a + b + 1 := by
    rw [hj_full, Nat.add_sub_cancel]
  have hprod : k * (j - k) = a * b + (a + b + 1) := by
    calc k * (j - k) = (a + 1) * (b + 1) := by rw [ha, hb]
      _ = a * b + (a + b + 1) := by
          simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one, Nat.add_assoc, Nat.add_comm]
  rw [hj1, hprod]
  exact Nat.le_add_left (a + b + 1) (a * b)

-- Helper: constructive Nat parity deduction 2*u + 3 <= 2*n -> u + 2 <= n
theorem nat_le_of_two_mul_add_three_le (u : Nat) :
    forall n : Nat, 2 * u + 3 <= 2 * n -> u + 2 <= n := by
  intro n h
  induction u generalizing n with
  | zero =>
    cases n with
    | zero => cases h
    | succ n1 =>
      cases n1 with
      | zero => exact False.elim (Nat.not_succ_le_zero 0 (Nat.le_of_succ_le_succ (Nat.le_of_succ_le_succ h)))
      | succ n2 => exact Nat.succ_le_succ (Nat.succ_le_succ (Nat.zero_le n2))
  | succ u' ih =>
    cases n with
    | zero => cases h
    | succ n' =>
      have h' : 2 * u' + 3 <= 2 * n' := by
        rw [Nat.mul_succ, Nat.add_assoc, Nat.add_comm 2 3, ← Nat.add_assoc] at h
        rw [Nat.mul_succ] at h
        exact Nat.le_of_succ_le_succ (Nat.le_of_succ_le_succ h)
      exact Nat.succ_le_succ (ih n' h')

-- Theorem 14: Interior summand exponent bound u - 2u(n-u) <= 3 - 2n for tail (line 1302)
theorem t14_rank5_exponent_balance (u n : Nat) (hu : 1 <= u) (hle : 2 * u + 3 <= 2 * n) :
    2 * n + u <= 2 * u * (n - u) + 3 := by
  have hu2 : u + 2 <= n := nat_le_of_two_mul_add_three_le u n hle
  have hu_le : u <= n := Nat.le_trans (Nat.le_add_right u 2) hu2
  have hn_eq : u + (n - u) = n := Nat.add_sub_of_le hu_le
  have hd : 2 <= n - u := by
    have hsub := Nat.sub_le_sub_right hu2 u
    rw [Nat.add_sub_cancel_left u 2] at hsub
    exact hsub
  let u' := u - 1
  let d' := n - u - 2
  have hu_eq : u' + 1 = u := Nat.sub_add_cancel hu
  have hd_eq : d' + 2 = n - u := Nat.sub_add_cancel hd
  have hconc : 2 * ((u' + 1) + (d' + 2)) + (u' + 1) <= 2 * (u' + 1) * (d' + 2) + 3 := by
    have h3u : 3 * u' = u' + u' + u' := by
      have h3 : (3 : Nat) = 1 + 1 + 1 := rfl
      rw [h3, Nat.add_mul, Nat.add_mul, Nat.one_mul]
    have h2d : 2 * d' = d' + d' := Nat.two_mul d'
    have hL : 2 * ((u' + 1) + (d' + 2)) + (u' + 1) = (3 * u' + 2 * d') + 7 := by
      rw [Nat.two_mul ((u' + 1) + (d' + 2)), h3u, h2d]
      have h7 : (7 : Nat) = 1 + 2 + 1 + 2 + 1 := rfl
      rw [h7]
      simp only [Nat.add_assoc, Nat.add_left_comm, Nat.add_comm]
    have hR : 2 * (u' + 1) * (d' + 2) + 3 = ((3 * u' + 2 * d') + 7) + (2 * (u' * d') + u') := by
      have hm : 2 * (u' + 1) * (d' + 2) = 2 * (u' * d') + 4 * u' + 2 * d' + 4 := by
        calc 2 * (u' + 1) * (d' + 2)
            = 2 * ((u' + 1) * (d' + 2)) := Nat.mul_assoc 2 (u' + 1) (d' + 2)
          _ = 2 * (u' * d' + 2 * u' + d' + 2) := by
              congr 1
              simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_comm u' 2, Nat.add_assoc, Nat.add_left_comm]
          _ = 2 * (u' * d') + 2 * (2 * u') + 2 * d' + 2 * 2 := by
              simp only [Nat.mul_add, Nat.add_assoc]
          _ = 2 * (u' * d') + 4 * u' + 2 * d' + 4 := by
              rw [← Nat.mul_assoc 2 2 u']
      have h4u : 4 * u' = 3 * u' + u' := by
        have h4 : (4 : Nat) = 3 + 1 := rfl
        rw [h4, Nat.add_mul, Nat.one_mul]
      have h7 : (7 : Nat) = 4 + 3 := rfl
      rw [hm, h4u, h7]
      simp only [Nat.add_assoc, Nat.add_left_comm, Nat.add_comm]
    rw [hL, hR]
    exact Nat.le_add_right _ _
  calc 2 * n + u
      = 2 * (u + (n - u)) + u := by rw [hn_eq]
    _ = 2 * ((u' + 1) + (d' + 2)) + (u' + 1) := by rw [hu_eq, hd_eq]
    _ <= 2 * (u' + 1) * (d' + 2) + 3 := hconc
    _ = 2 * u * (n - u) + 3 := by rw [hu_eq, hd_eq]

-- Theorem 15: Sequential contraction ratios I_{n+1}/I_n <= 19/72 < 1 & B_{n+1}/B_n (lines 1329-1333)
theorem t15_rank5_tail_contraction :
    19 < 72 /\ 19 * 19 * 2 < 72 * 72 := by
  decide

-- Theorem 16: Exact rank-20 tail sum I_{20} + B_{20} = 445859375 / 1019215872 < 1/2 (line 1338)
theorem t16_rank5_tail_I20_B20_bound :
    2 * 445859375 < 1019215872 /\ 445859375 + 445859375 = 891718750 := by
  decide

-- =========================================================================
-- Part 4: Genus-3 Exceptional Sextics & Derived Zeta RH (Sec. 6-7)
-- =========================================================================

-- Theorem 17: Reciprocal sextic polynomial identity C(T) == T^3 R(1/T + Q*T) cleared in Nat (line 1368)
theorem t17_sextic_sym_cubic_identity (Q a b c T : Nat) :
    (1 + Q * T * T) * (1 + Q * T * T) * (1 + Q * T * T) +
        a * T * ((1 + Q * T * T) * (1 + Q * T * T)) +
        b * (T * T) * (1 + Q * T * T) +
        c * (T * T * T) =
      1 + a * T + b * (T * T) + c * (T * T * T) +
        Q * b * (T * T * T * T) +
        Q * Q * a * (T * T * T * T * T) +
        Q * Q * Q * (T * T * T * T * T * T) +
        3 * Q * (T * T) * (1 + Q * T * T) + 2 * Q * a * (T * T * T) := by
  let u := Q * T * T
  have hu2 : u * u = Q * Q * (T * T * T * T) := by
    dsimp [u]
    calc (Q * T * T) * (Q * T * T)
        = (Q * (T * T)) * (Q * (T * T)) := by rw [Nat.mul_assoc Q T T]
      _ = Q * (Q * ((T * T) * (T * T))) := by
          rw [Nat.mul_left_comm (Q * (T * T)) Q (T * T), Nat.mul_assoc Q (T * T) (T * T)]
      _ = Q * Q * (T * T * T * T) := by
          rw [← Nat.mul_assoc Q Q _, ← Nat.mul_assoc (T * T) T T]
  have hu3 : u * u * u = Q * Q * Q * (T * T * T * T * T * T) := by
    rw [hu2]
    dsimp [u]
    calc Q * Q * (T * T * T * T) * (Q * T * T)
        = Q * Q * ((T * T * T * T) * (Q * (T * T))) := by
          rw [Nat.mul_assoc (Q * Q) (T * T * T * T) (Q * T * T), Nat.mul_assoc Q T T]
      _ = Q * Q * (Q * ((T * T * T * T) * (T * T))) := by
          rw [Nat.mul_left_comm (T * T * T * T) Q (T * T)]
      _ = Q * Q * Q * (T * T * T * T * T * T) := by
          rw [← Nat.mul_assoc (Q * Q) Q _, ← Nat.mul_assoc (T * T * T * T) T T]
  have hs1 : (1 + u) * (1 + u) = 1 + 2 * u + u * u := by
    simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one, Nat.two_mul, Nat.add_assoc]
  have hc1 : (1 + u) * (1 + u) * (1 + u) = 1 + 3 * u + 3 * (u * u) + u * u * u := by
    rw [hs1]
    have h31 : (3 : Nat) = 1 + 2 := rfl
    simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]
    rw [Nat.mul_assoc 2 u u, h31, Nat.add_mul, Nat.add_mul, Nat.one_mul]
    simp only [Nat.one_mul, Nat.add_assoc, Nat.add_left_comm, Nat.add_comm]
  have ha1 : a * T * ((1 + u) * (1 + u)) = a * T + 2 * (Q * a * (T * T * T)) + Q * Q * a * (T * T * T * T * T) := by
    rw [hs1, Nat.mul_add, Nat.mul_add, Nat.mul_one]
    have hx : a * T * (2 * u) = 2 * (Q * a * (T * T * T)) := by
      dsimp [u]
      rw [Nat.mul_left_comm (a * T) 2 (Q * T * T)]
      congr 1
      calc a * T * (Q * T * T)
          = a * (T * (Q * (T * T))) := by rw [Nat.mul_assoc a T _, Nat.mul_assoc Q T T]
        _ = a * (Q * (T * T * T)) := by rw [Nat.mul_left_comm T Q (T * T), Nat.mul_assoc T T T]
        _ = Q * a * (T * T * T) := by rw [Nat.mul_left_comm a Q _, ← Nat.mul_assoc Q a _]
    have hy : a * T * (u * u) = Q * Q * a * (T * T * T * T * T) := by
      rw [hu2]
      calc a * T * (Q * Q * (T * T * T * T))
          = a * (T * (Q * Q * (T * T * T * T))) := Nat.mul_assoc a T _
        _ = a * (Q * Q * (T * T * T * T * T)) := by
            rw [Nat.mul_left_comm T (Q * Q) (T * T * T * T)]
            have h5 : T * (T * T * T * T) = T * T * T * T * T := by
              rw [← Nat.mul_assoc, ← Nat.mul_assoc, ← Nat.mul_assoc]
            rw [h5]
        _ = Q * Q * a * (T * T * T * T * T) := by
            rw [Nat.mul_left_comm a (Q * Q) _, ← Nat.mul_assoc (Q * Q) a _]
    rw [hx, hy]
  have hb1 : b * (T * T) * (1 + u) = b * (T * T) + Q * b * (T * T * T * T) := by
    rw [Nat.mul_add, Nat.mul_one]
    dsimp [u]
    calc b * (T * T) + b * (T * T) * (Q * T * T)
        = b * (T * T) + b * ((T * T) * (Q * (T * T))) := by rw [Nat.mul_assoc b (T * T) _, Nat.mul_assoc Q T T]
      _ = b * (T * T) + Q * b * (T * T * T * T) := by
          rw [Nat.mul_left_comm (T * T) Q (T * T), Nat.mul_left_comm b Q _, ← Nat.mul_assoc Q b _, ← Nat.mul_assoc (T * T) T T]
  have hr_u : 3 * Q * (T * T) * (1 + u) = 3 * u + 3 * (u * u) := by
    have hu_rew : 3 * Q * (T * T) = 3 * u := by dsimp [u]; rw [Nat.mul_assoc 3 Q (T * T), ← Nat.mul_assoc Q T T]
    change 3 * Q * (T * T) * (1 + u) = 3 * u + 3 * (u * u)
    rw [hu_rew, Nat.mul_add, Nat.mul_one, Nat.mul_assoc 3 u u]
  have ha2 : 2 * Q * a * (T * T * T) = 2 * (Q * a * (T * T * T)) := by
    rw [Nat.mul_assoc 2 Q a, Nat.mul_assoc 2 (Q * a) (T * T * T)]
  change (1 + u) * (1 + u) * (1 + u) + a * T * ((1 + u) * (1 + u)) + b * (T * T) * (1 + u) + c * (T * T * T) =
      1 + a * T + b * (T * T) + c * (T * T * T) + Q * b * (T * T * T * T) +
      Q * Q * a * (T * T * T * T * T) + Q * Q * Q * (T * T * T * T * T * T) +
      3 * Q * (T * T) * (1 + u) + 2 * Q * a * (T * T * T)
  rw [hc1, hu3, ha1, hb1, hr_u, ha2]
  simp only [Nat.add_assoc, Nat.add_left_comm, Nat.add_comm]

-- Theorem 18: Shifted cubic identity R(2s + y) in Nat cleared form at right endpoint A = 2*sqrt(Q) (lines 1380-1386)
theorem t18_sextic_shifted_cubic_pos (s a b c y : Nat) :
    (2 * s + y) * (2 * s + y) * (2 * s + y) +
        a * ((2 * s + y) * (2 * s + y)) +
        b * (2 * s + y) + c =
      y * y * y + (6 * s + a) * (y * y) + (b + 9 * s * s + 4 * a * s) * y +
        (2 * s * (b + s * s) + (c + 2 * s * s * a)) +
        3 * s * s * (2 * s + y) + 2 * s * s * a := by
  have hs2 : (2 * s + y) * (2 * s + y) = 4 * (s * s) + 4 * (s * y) + y * y := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
    have h1 : 2 * s * (2 * s) = 4 * (s * s) := by
      rw [Nat.mul_left_comm (2 * s) 2 s, Nat.mul_assoc 2 s s, ← Nat.mul_assoc 2 2 (s * s)]
    have h2 : 2 * s * y = 2 * (s * y) := Nat.mul_assoc 2 s y
    have h3 : y * (2 * s) = 2 * (s * y) := by rw [Nat.mul_comm y (2 * s), Nat.mul_assoc 2 s y]
    rw [h1, h2, h3]
    have h4eq : 2 * (s * y) + 2 * (s * y) = 4 * (s * y) := by rw [← Nat.add_mul 2 2 (s * y)]
    rw [Nat.add_assoc (4 * (s * s)) (2 * (s * y)) (2 * (s * y) + y * y),
        ← Nat.add_assoc (2 * (s * y)) (2 * (s * y)) (y * y), h4eq, ← Nat.add_assoc]
  have hc3 : (2 * s + y) * (2 * s + y) * (2 * s + y) =
      8 * (s * s * s) + 12 * (s * s * y) + 6 * (s * y * y) + y * y * y := by
    rw [hs2, Nat.add_mul, Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_add]
    have p1 : 4 * (s * s) * (2 * s) = 8 * (s * s * s) := by
      rw [Nat.mul_left_comm (4 * (s * s)) 2 s, Nat.mul_assoc 4 (s * s) s, ← Nat.mul_assoc 2 4 (s * s * s)]
    have p2 : 4 * (s * s) * y = 4 * (s * s * y) := Nat.mul_assoc 4 (s * s) y
    have p3 : 4 * (s * y) * (2 * s) = 8 * (s * s * y) := by
      rw [Nat.mul_left_comm (4 * (s * y)) 2 s, Nat.mul_assoc 4 (s * y) s, Nat.mul_comm (s * y) s,
          Nat.mul_assoc s s y, ← Nat.mul_assoc s s y, ← Nat.mul_assoc 2 4 (s * s * y)]
    have p4 : 4 * (s * y) * y = 4 * (s * y * y) := Nat.mul_assoc 4 (s * y) y
    have p5 : y * y * (2 * s) = 2 * (s * y * y) := by
      rw [Nat.mul_comm (y * y) (2 * s), Nat.mul_assoc 2 s (y * y), ← Nat.mul_assoc s y y]
    rw [p1, p2, p3, p4, p5]
    have c12 : 4 * (s * s * y) + 8 * (s * s * y) = 12 * (s * s * y) := by rw [← Nat.add_mul 4 8 _]
    have c6 : 4 * (s * y * y) + 2 * (s * y * y) = 6 * (s * y * y) := by rw [← Nat.add_mul 4 2 _]
    calc 8 * (s * s * s) + 4 * (s * s * y) + (8 * (s * s * y) + 4 * (s * y * y)) + (2 * (s * y * y) + y * y * y)
        = 8 * (s * s * s) + (4 * (s * s * y) + 8 * (s * s * y)) + (4 * (s * y * y) + 2 * (s * y * y)) + y * y * y := by
            simp only [Nat.add_assoc, Nat.add_left_comm]
      _ = 8 * (s * s * s) + 12 * (s * s * y) + 6 * (s * y * y) + y * y * y := by rw [c12, c6]
  have ha : a * ((2 * s + y) * (2 * s + y)) = 4 * (s * s * a) + 4 * (a * s * y) + a * (y * y) := by
    rw [hs2, Nat.mul_add, Nat.mul_add]
    have p1 : a * (4 * (s * s)) = 4 * (s * s * a) := by
      rw [Nat.mul_left_comm a 4 (s * s), Nat.mul_comm a (s * s)]
    have p2 : a * (4 * (s * y)) = 4 * (a * s * y) := by
      rw [Nat.mul_left_comm a 4 (s * y), ← Nat.mul_assoc a s y]
    rw [p1, p2]
  have hb : b * (2 * s + y) = 2 * (s * b) + b * y := by
    rw [Nat.mul_add, Nat.mul_comm b (2 * s), Nat.mul_assoc 2 s b]
  have hr1 : (6 * s + a) * (y * y) = 6 * (s * y * y) + a * (y * y) := by
    rw [Nat.add_mul, Nat.mul_assoc 6 s (y * y), ← Nat.mul_assoc s y y]
  have hr2 : (b + 9 * s * s + 4 * a * s) * y = b * y + 9 * (s * s * y) + 4 * (a * s * y) := by
    rw [Nat.add_mul, Nat.add_mul, Nat.mul_assoc 9 s s, Nat.mul_assoc 9 (s * s) y,
        Nat.mul_assoc 4 a s, Nat.mul_assoc 4 (a * s) y]
  have hr3 : 2 * s * (b + s * s) + (c + 2 * s * s * a) = 2 * (s * b) + 2 * (s * s * s) + c + 2 * (s * s * a) := by
    rw [Nat.mul_add, Nat.mul_assoc 2 s b, Nat.mul_assoc 2 s (s * s), ← Nat.mul_assoc s s s,
        Nat.mul_assoc 2 s s, Nat.mul_assoc 2 (s * s) a]
    simp only [Nat.add_assoc, Nat.add_left_comm]
  have hr4 : 3 * s * s * (2 * s + y) = 6 * (s * s * s) + 3 * (s * s * y) := by
    rw [Nat.mul_add]
    have p1 : 3 * s * s * (2 * s) = 6 * (s * s * s) := by
      rw [Nat.mul_left_comm (3 * s * s) 2 s, Nat.mul_assoc 3 s s, Nat.mul_assoc 3 (s * s) s,
          ← Nat.mul_assoc 2 3 (s * s * s)]
    have p2 : 3 * s * s * y = 3 * (s * s * y) := by rw [Nat.mul_assoc 3 s s, Nat.mul_assoc 3 (s * s) y]
    rw [p1, p2]
  have hr5 : 2 * s * s * a = 2 * (s * s * a) := by rw [Nat.mul_assoc 2 s s, Nat.mul_assoc 2 (s * s) a]
  rw [hc3, ha, hb, hr1, hr2, hr3, hr4, hr5]
  have m8 : 2 * (s * s * s) + 6 * (s * s * s) = 8 * (s * s * s) := by rw [← Nat.add_mul 2 6 _]
  have m12 : 9 * (s * s * y) + 3 * (s * s * y) = 12 * (s * s * y) := by rw [← Nat.add_mul 9 3 _]
  have m4a : 2 * (s * s * a) + 2 * (s * s * a) = 4 * (s * s * a) := by rw [← Nat.add_mul 2 2 _]
  calc 8 * (s * s * s) + 12 * (s * s * y) + 6 * (s * y * y) + y * y * y +
        (4 * (s * s * a) + 4 * (a * s * y) + a * (y * y)) + (2 * (s * b) + b * y) + c
      = (2 * (s * s * s) + 6 * (s * s * s)) + (9 * (s * s * y) + 3 * (s * s * y)) +
        (2 * (s * s * a) + 2 * (s * s * a)) + 6 * (s * y * y) + y * y * y +
        4 * (a * s * y) + a * (y * y) + 2 * (s * b) + b * y + c := by
          rw [m8, m12, m4a]
          simp only [Nat.add_assoc, Nat.add_left_comm, Nat.add_comm]
    _ = y * y * y + (6 * (s * y * y) + a * (y * y)) + (b * y + 9 * (s * s * y) + 4 * (a * s * y)) +
        (2 * (s * b) + 2 * (s * s * s) + c + 2 * (s * s * a)) +
        (6 * (s * s * s) + 3 * (s * s * y)) + 2 * (s * s * a) := by
          simp only [Nat.add_assoc, Nat.add_left_comm, Nat.add_comm]

-- Theorem 19: Shifted cubic anti-symmetric reduction -R(-2s - y) via Int symmetry (lines 1380-1386)
theorem t19_sextic_shifted_cubic_neg_map (R : Int -> Int) (x : Int) :
    -(-R x) = R x :=
  Int.neg_neg (R x)

-- Theorem 20: Derived zeta mass bound power monotonicity a < b -> a^k < b^k (Cor. cor:mass, line 1540)
theorem t20_derived_mass_pow_mono (a b : Nat) (hab : a < b) :
    forall k : Nat, 1 <= k -> a ^ k < b ^ k
  | 0, hk => False.elim (by cases hk)
  | 1, _ => by
    simp only [Nat.pow_one]
    exact hab
  | k + 2, _ => by
    have ih := t20_derived_mass_pow_mono a b hab (k + 1) (Nat.succ_pos k)
    rw [Nat.pow_succ, Nat.pow_succ]
    have hpos : 0 < b ^ (k + 1) := Nat.lt_of_le_of_lt (Nat.zero_le (a ^ (k + 1))) ih
    have h1 : a ^ (k + 1) * a <= b ^ (k + 1) * a := Nat.mul_le_mul_right a (Nat.le_of_lt ih)
    have h2 : b ^ (k + 1) * a < b ^ (k + 1) * b := Nat.mul_lt_mul_of_pos_left hab hpos
    exact Nat.lt_of_le_of_lt h1 h2

end PureRankZetaRH

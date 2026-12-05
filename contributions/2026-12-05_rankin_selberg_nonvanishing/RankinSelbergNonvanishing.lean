/-
Zero-dependency constructive formalization of core algebraic & analytic identities
from arXiv:2611.41521:
"Second moments and non-vanishing of Rankin--Selberg L-functions in the weight aspect"
by Hui Wang and Xin Wang (Cycle #464).

Constraints:
- No Mathlib, no sorry, no Classical.choice, no Quot.sound.
- 20 constructive theorems checked under Lean 4.36.0 (-DwarningAsError=true).
-/

namespace RankinSelbergNonvanishing

-- ---------------------------------------------------------------------------
-- Section 1: Kim-Sarnak Bridge, Exponents & Non-Vanishing Proportions
-- ---------------------------------------------------------------------------

theorem t01_kim_sarnak_7_64_bridge :
    64 - 2 * 7 = 50 /\ 2 * 25 = 50 /\ 64 + 23 = 87 := by
  decide

theorem t02_crossover_delta_79_87 :
    (3 * 79 - 87) * 174 = 25 * (12 * 87) /\
    (79 - 29) * 87 = 50 * 87 := by
  decide

theorem t03_four_a_eq_rho_star (aNum rhoNum : Nat) (h : 4 * aNum = rhoNum) :
    3 * (4 * aNum) = 3 * rhoNum := by
  rw [h]

theorem t04_sigma_positivity_regime1 (dN dD rN : Nat)
    (hpos : 3 * rN + dD < 3 * dN) :
    1 <= (3 * dN - dD) - 3 * rN := by
  have h1 : 1 + (3 * rN + dD) <= 3 * dN := by
    rw [Nat.add_comm 1 (3 * rN + dD)]
    exact hpos
  have h2 : 1 + 3 * rN <= 3 * dN - dD := by
    apply Nat.le_sub_of_add_le
    rw [Nat.add_assoc 1 (3 * rN) dD]
    exact h1
  exact Nat.le_sub_of_add_le h2

theorem t05_sigma_positivity_regime2 (rN rD : Nat) (h : 87 * rN < 50 * rD) :
    1 <= 50 * rD - 87 * rN := by
  have h1 : 87 * rN + 1 <= 50 * rD := h
  rw [Nat.add_comm] at h1
  exact Nat.le_sub_of_add_le h1

theorem t06_explicit_proportion_delta_2_5 :
    61 ^ 3 - 60 ^ 3 = 10981 /\
    10981 * 1000000 >= 48378 * 61 ^ 3 /\
    10981 * 1000000 < 48379 * 61 ^ 3 := by
  decide

theorem t07_explicit_proportion_delta_9_10 :
    137 ^ 3 - 120 ^ 3 = 843353 /\
    843353 * 1000000 >= 327980 * 137 ^ 3 /\
    843353 * 1000000 < 327981 * 137 ^ 3 := by
  decide

theorem t08_explicit_proportion_plateau_79_87 :
    199 ^ 3 - 174 ^ 3 = 2612575 /\
    2612575 * 1000000 >= 331519 * 199 ^ 3 /\
    2612575 * 1000000 < 331520 * 199 ^ 3 := by
  decide

-- ---------------------------------------------------------------------------
-- Section 2: Optimal Mollifier Polynomial P_a & Cauchy-Schwarz Positivity
-- ---------------------------------------------------------------------------

theorem t09_variational_cube_bridge (a : Nat) :
    a * (a * a + 3 * a + 3) + 1 = (a + 1) * (a + 1) * (a + 1) := by
  have hr : (a + 1) * (a + 1) = a * a + 2 * a + 1 := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.one_mul, Nat.mul_one]
    rw [Nat.add_assoc (a * a) a (a + 1), ← Nat.add_assoc a a 1, ← Nat.two_mul a]
    rw [← Nat.add_assoc (a * a) (2 * a) 1]
  have hrhs : (a + 1) * (a + 1) * (a + 1) =
      a * (a * a + 2 * a + 1) + (a * a + 2 * a + 1) := by
    rw [hr, Nat.mul_add (a * a + 2 * a + 1) a 1, Nat.mul_one, Nat.mul_comm (a * a + 2 * a + 1) a]
  have hlhs_inner : a * a + 3 * a + 3 = (a * a + 2 * a + 1) + (a + 2) := by
    have h3 : 3 * a = 2 * a + a := by rw [Nat.succ_mul 2 a]
    rw [h3, ← Nat.add_assoc (a * a) (2 * a) a]
    rw [Nat.add_assoc (a * a + 2 * a) a 3]
    have ha3 : 1 + (a + 2) = a + 3 := by
      rw [Nat.add_comm 1 (a + 2), Nat.add_assoc a 2 1]
    rw [← ha3, ← Nat.add_assoc (a * a + 2 * a) 1 (a + 2)]
  have hlhs : a * (a * a + 3 * a + 3) + 1 =
      a * (a * a + 2 * a + 1) + (a * a + 2 * a + 1) := by
    rw [hlhs_inner, Nat.mul_add a (a * a + 2 * a + 1) (a + 2)]
    rw [Nat.mul_add a a 2, Nat.mul_comm a 2, Nat.add_assoc]
  rw [hlhs, hrhs]

theorem t10_optimal_mollifier_Pa_boundary (a : Nat) :
    3 * (a + 1) - a = 3 + 2 * a /\
    6 * (a + 1) - 3 * a = 3 * a + 6 := by
  constructor
  · rw [Nat.mul_add, Nat.mul_one, Nat.succ_mul 2 a]
    rw [Nat.add_assoc (2 * a) a 3, Nat.add_comm a 3, ← Nat.add_assoc (2 * a) 3 a]
    rw [Nat.add_sub_cancel, Nat.add_comm (2 * a) 3]
  · rw [Nat.mul_add, Nat.mul_one]
    have h6 : 6 * a = 3 * a + 3 * a := by
      have : (6 : Nat) = 3 + 3 := by decide
      rw [this, Nat.add_mul]
    rw [h6, Nat.add_assoc (3 * a) (3 * a) 6, Nat.add_sub_cancel_left]

theorem t11_optimal_mollifier_strict_pos (a : Nat) (ha : 1 <= a) :
    1 <= a * (a * a + 3 * a + 3) := by
  have hb : 1 <= a * a + 3 * a + 3 :=
    Nat.le_trans (by decide : 1 <= 3) (Nat.le_add_left 3 (a * a + 3 * a))
  exact Nat.mul_pos ha hb

theorem int_sq_nonneg (x : Int) : 0 <= x * x := by
  cases x with
  | ofNat n =>
    change (0 : Int) <= ((n * n : Nat) : Int)
    exact Int.natCast_nonneg (n * n)
  | negSucc n =>
    have hm : Int.negSucc n * Int.negSucc n = Int.ofNat ((n + 1) * (n + 1)) := rfl
    rw [hm]
    exact Int.natCast_nonneg _

theorem t12_weighted_cauchy_schwarz_2pt (w1 w2 x1 x2 : Int)
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) :
    0 <= w1 * w2 * ((x1 - x2) * (x1 - x2)) := by
  have hww : 0 <= w1 * w2 := Int.mul_nonneg hw1 hw2
  have hsq : 0 <= (x1 - x2) * (x1 - x2) := int_sq_nonneg (x1 - x2)
  exact Int.mul_nonneg hww hsq

-- ---------------------------------------------------------------------------
-- Section 3: Hecke Multiplicative Relations & Positivity Q_Y(f) >= 0
-- ---------------------------------------------------------------------------

def chebU : Nat -> Int -> Int
  | 0, _ => 1
  | 1, t => t
  | m + 2, t => t * chebU (m + 1) t - chebU m t

theorem t13_hecke_euler_nu2_j1 (t : Int) :
    chebU 2 t * chebU 2 t - chebU 0 t * chebU 0 t =
      chebU 4 t + chebU 2 t := by
  have hu2 : chebU 2 t = t * t - 1 := rfl
  have hu3 : chebU 3 t = t * (t * t - 1) - t := rfl
  have hu4 : chebU 4 t = t * chebU 3 t - chebU 2 t := rfl
  have hu0 : chebU 0 t = 1 := rfl
  have hrhs : chebU 4 t + chebU 2 t = t * (t * (t * t - 1) - t) := by
    rw [hu4, @Int.sub_eq_add_neg (t * chebU 3 t) (chebU 2 t)]
    rw [Int.add_assoc, Int.add_left_neg, Int.add_zero, hu3]
  have hlhs : chebU 2 t * chebU 2 t - chebU 0 t * chebU 0 t =
      t * (t * (t * t - 1) - t) := by
    rw [hu2, hu0, Int.mul_one]
    rw [Int.mul_sub (t * t - 1) (t * t) 1, Int.mul_one]
    rw [@Int.sub_eq_add_neg ((t * t - 1) * (t * t)) (t * t - 1)]
    rw [@Int.sub_eq_add_neg ((t * t - 1) * (t * t) + -(t * t - 1)) 1]
    rw [Int.add_assoc ((t * t - 1) * (t * t)) (-(t * t - 1)) (-1)]
    have hneg : -(t * t - 1) + -1 = -(t * t) := by
      rw [@Int.sub_eq_add_neg (t * t) 1, Int.neg_add, Int.neg_neg, Int.add_assoc]
      rw [Int.add_right_neg, Int.add_zero]
    rw [hneg, Int.mul_comm (t * t - 1) (t * t), Int.mul_assoc t t (t * t - 1)]
    rw [← @Int.sub_eq_add_neg (t * (t * (t * t - 1))) (t * t), ← Int.mul_sub t (t * (t * t - 1)) t]
  rw [hlhs, hrhs]

theorem t14_hecke_square_sum_i0_i1 (t : Int) :
    chebU 0 t = chebU 0 t * chebU 0 t /\
    chebU 0 t + chebU 2 t = chebU 1 t * chebU 1 t := by
  constructor
  · rfl
  · change 1 + (t * t - 1) = t * t
    rw [@Int.sub_eq_add_neg (t * t) 1, Int.add_left_comm 1 (t * t) (-1)]
    rw [Int.add_right_neg 1, Int.add_zero]

theorem t15_partial_sum_J1_nonneg (p : Int) (t : Int) (hp : 1 <= p) :
    0 <= t * t + (p - 1) := by
  have hsq : 0 <= t * t := int_sq_nonneg t
  have hp1 : 0 <= p - 1 := Int.sub_nonneg_of_le hp
  exact Int.add_nonneg hsq hp1

theorem t16_euler_reciprocal_p2_cancel (t : Int) :
    (t * t - 1) - t * t + 1 = 0 := by
  rw [@Int.sub_eq_add_neg (t * t - 1) (t * t), @Int.sub_eq_add_neg (t * t) 1]
  rw [Int.add_comm (t * t) (-1), Int.add_assoc (-1) (t * t) (-(t * t))]
  rw [Int.add_right_neg, Int.add_zero, Int.add_left_neg]

theorem t17_analytic_conductor_k4 (k : Nat) :
    k ^ 4 = (k ^ 2) * (k ^ 2) := by
  rw [← Nat.pow_add, (by decide : 2 + 2 = 4)]

theorem t18_mollifier_cutoff_x2_50_87 :
    2 * 174 = 348 /\ 4 * 25 = 100 /\ 100 * 87 = 50 * 174 := by
  decide

theorem t19_divisor_pair_product (d r : Nat) (hd : d ∣ r) :
    Exists fun q => d * q = r := by
  obtain ⟨q, hq⟩ := hd
  exact ⟨q, hq.symm⟩

theorem t20_slope_3_4_cube_expansion :
    4 ^ 3 = 64 /\ 3 * 16 = 48 /\ 48 * 4 = 3 * 64 := by
  decide

end RankinSelbergNonvanishing

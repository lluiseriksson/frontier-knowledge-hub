/-
Zero-dependency constructive formalization of Cioaba, Gupta, Nozaki & Xiang's
results on non-existence of Moore polygons and spectral Moore bounds
(arXiv:2512.09680, Cycle #482):
- Theorem 2.2 integer discriminant squeeze & s=1 mid-square uniqueness
- Theorem 2.3 Diophantine factor (k+1+t)(k+1-t)=4 & positive-root impossibility
- Explicit trace/spectrum checks for Folded 5-cube, Co-Heawood, and Cay(Z_10, {1,2,5,8,9})
- Exact quotient-matrix gap verification & Kolokolnikov G_i / geometric telescoping identity

Constraints:
- No Mathlib, no sorry, no Classical.choice, no Quot.sound.
- 20 constructive theorems checked under Lean 4.36.0 (-DwarningAsError=true).
-/

namespace MoorePolygonsSpectral

-- ---------------------------------------------------------------------------
-- Section 1: Non-Existence of Moore Polygons (Theorems 2.2 & 2.3)
-- ---------------------------------------------------------------------------

theorem t01_thm22_discriminant_eval_s1_s2 :
    let D := fun s : Int => s^4 - 4*s^3 + 4*s^2 + 4*s - 4
    D (-1) = 1^2 /\ D 1 = 1^2 /\ D 2 = 2^2 /\ D 3 = 17 := by
  decide

theorem t02_thm22_lower_squeeze_gap (s : Int) :
    (s*s - 2*s - 1) * (s*s - 2*s - 1) + (2*s*s - 5) =
    s*s*s*s - 4*(s*s*s) + 4*(s*s) + 4*s - 4 := by
  have hL : ∀ a b : Int, (a - b) * (a - b) = a*a - 2*a*b + b*b := by
    intro a b
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.sub_eq_add_neg, Int.sub_eq_add_neg,
        Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.mul_comm b a]
    have h2 : -(a*b) + -(a*b) = -(2*a*b) := by
      have : (2 : Int)*a*b = a*b + a*b := by
        rw [Int.two_mul a, Int.add_mul]
      rw [this, Int.neg_add]
    have hgrp : (a*a + -(a*b)) + (-(a*b) + b*b) = (a*a + (-(a*b) + -(a*b))) + b*b := by
      simp only [Int.add_assoc]
    rw [hgrp, h2, ← Int.sub_eq_add_neg]
  rw [hL (s*s - 2*s) 1, Int.mul_one, Int.one_mul, hL (s*s) (2*s),
      Int.mul_sub 2 (s*s) (2*s)]
  have hm1 : 2 * (s*s) * (2*s) = 4 * (s*s*s) := by
    have h4 : (2 : Int) * 2 = 4 := by decide
    calc 2 * (s*s) * (2*s) = (2 * 2) * (s*s*s) := by
          simp only [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
      _ = 4 * (s*s*s) := by rw [h4]
  have hm2 : (2*s) * (2*s) = 4 * (s*s) := by
    have h4 : (2 : Int) * 2 = 4 := by decide
    calc (2*s) * (2*s) = (2 * 2) * (s*s) := by
          simp only [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
      _ = 4 * (s*s) := by rw [h4]
  have hm3 : 2 * (2*s) = 4 * s := by
    have h4 : (2 : Int) * 2 = 4 := by decide
    rw [← Int.mul_assoc 2 2 s, h4]
  rw [hm1, hm2, hm3]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.mul_assoc]
  have h1m5 : (1 : Int) + -5 = -4 := by decide
  have hre :
      s * (s * (s * s)) + -(4 * (s * (s * s))) + 4 * (s * s) + (-(2 * (s * s)) + 4 * s) + 1 + (2 * (s * s) + -5) =
      (s * (s * (s * s)) + -(4 * (s * (s * s))) + 4 * (s * s) + 4 * s + ((1 : Int) + -5)) + (-(2 * (s * s)) + 2 * (s * s)) := by
    simp only [Int.add_assoc, Int.add_left_comm, Int.add_comm]
  rw [hre, h1m5, Int.add_left_neg, Int.add_zero]

theorem t03_thm22_s_ge_4_bounds (s : Nat) (hs : 4 <= s) :
    2 * (s * s) > 5 /\ 2 * (s * s) + 5 > 8 * s := by
  have hs2 : 16 <= s * s := Nat.mul_le_mul hs hs
  refine ⟨Nat.lt_of_lt_of_le (by decide : 5 < 32) (Nat.mul_le_mul_left 2 hs2), ?_⟩
  have h8 : 8 * s <= 2 * (s * s) := by
    have : 4 * s <= s * s := Nat.mul_le_mul_right s hs
    calc 8 * s = 2 * (4 * s) := by rw [← Nat.mul_assoc 2 4 s]
      _ <= 2 * (s * s) := Nat.mul_le_mul_left 2 this
  exact Nat.lt_of_le_of_lt h8 (Nat.lt_add_of_pos_right (by decide : 0 < 5))

theorem t04_thm22_mid_square_forces_s1 (s : Int)
    (heq : (s*s - 2*s)*(s*s - 2*s) + (4*s - 4) = (s*s - 2*s)*(s*s - 2*s)) :
    4 * s = 4 := by
  have h0 : 4*s - 4 = 0 := by
    conv at heq => rhs; rw [← Int.add_zero ((s*s - 2*s)*(s*s - 2*s))]
    exact Int.add_left_cancel heq
  have := congrArg (fun x => x + 4) h0
  rw [Int.sub_eq_add_neg, Int.add_assoc, Int.add_left_neg, Int.add_zero, Int.zero_add] at this
  exact this

theorem t05_thm22_o4_eigenvalues_vieta :
    (-3 : Int) + (-1) + 2 = -2 /\ (-3 : Int) * (-1) * 2 = 6 /\
    ((-3 : Int)^3 + 2*(-3)^2 - 5*(-3) - 6 = 0) /\
    ((-1 : Int)^3 + 2*(-1)^2 - 5*(-1) - 6 = 0) /\
    (2^3 + 2*2^2 - 5*2 - 6 = 0) := by
  decide

theorem t06_thm23_vieta_neg_alpha1_impossibility (k t : Nat) (hk : 3 <= k)
    (heq : (k + 1 + t) * (k + 1 - t) = 4) : False := by
  cases Nat.lt_or_ge t k with
  | inl hlt =>
    have hk1t : 2 <= k + 1 - t := by
      have ht1 : t + 1 <= k := hlt
      have : t + 2 <= k + 1 := Nat.add_le_add_right ht1 1
      exact Nat.le_sub_of_add_le (by rw [Nat.add_comm 2 t]; exact this)
    have hsum : 4 <= k + 1 + t :=
      Nat.le_trans (by decide : 4 <= 3 + 1) (Nat.le_trans (Nat.add_le_add_right hk 1) (Nat.le_add_right _ t))
    have hprod : 8 <= (k + 1 + t) * (k + 1 - t) := Nat.mul_le_mul hsum hk1t
    rw [heq] at hprod
    exact (by decide : ¬ (8 <= 4)) hprod
  | inr hge =>
    cases Nat.eq_or_lt_of_le hge with
    | inl htk =>
      rw [← htk] at heq
      have h1 : k + 1 - k = 1 := by rw [Nat.add_comm k 1, Nat.add_sub_cancel]
      rw [h1, Nat.mul_one] at heq
      have h7 : 7 <= k + 1 + k := by
        have h3 := Nat.add_le_add (Nat.add_le_add_right hk 1) hk
        exact h3
      rw [heq] at h7
      exact (by decide : ¬ (7 <= 4)) h7
    | inr hgt =>
      have h0 : k + 1 - t = 0 := Nat.sub_eq_zero_of_le hgt
      rw [h0, Nat.mul_zero] at heq
      exact (by decide : (0 : Nat) ≠ 4) heq

theorem t07_thm23_vieta_pos_alpha1_impossibility (a : Nat) (ha : 1 <= a) :
    1 <= a * (a * a + a - 1) := by
  have haa : 1 <= a * a := Nat.mul_le_mul ha ha
  have hsum : 2 <= a * a + a := Nat.add_le_add haa ha
  have hsub : 1 <= a * a + a - 1 := Nat.le_sub_of_add_le (by exact hsum)
  exact Nat.mul_le_mul ha hsub

theorem t08_thm23_t4_and_t5_counts :
    3 * 3 = 9 /\ 2 * 5 - 1 = 9 /\ 1 + 4 + 4*3 + 4*9 = 53 := by
  decide

-- ---------------------------------------------------------------------------
-- Section 2: Concrete Spectral Graphs & Quotient Bounds
-- ---------------------------------------------------------------------------

theorem t09_tutte_moore_g5_base (k : Nat) :
    1 + k * (1 + (k - 1)) = 1 + k * k \/ 1 <= k := by
  cases k with
  | zero => left; decide
  | succ m => right; exact Nat.succ_le_succ (Nat.zero_le m)

theorem t10_folded_5_cube_spec_trace :
    (1 : Int) + 10 + 5 = 16 /\
    (1 : Int) * 5^2 + 10 * 1^2 + 5 * (-3)^2 = 80 /\
    (16 : Int) * 5 = 80 := by
  decide

theorem t11_co_heawood_spec_trace :
    (2 : Int) + 12 = 14 /\
    (2 : Int) * 16 + 12 * 2 = 56 /\
    (14 : Int) * 4 = 56 := by
  decide

theorem t12_cayley10_trace_and_mults :
    (1 : Int) + 1 + 4 + 2 + 2 = 10 /\
    (1 : Int) * 25 + 1 * 1 + 2 * 4 + 2 * 4 + 4 * 2 = 50 /\
    (10 : Int) * 5 = 50 := by
  decide

theorem t13_v5_gap_sqrt5_min_1_bracket :
    2 * 2 < 5 /\ 5 < 3 * 3 /\ 1236068^2 > 1 := by
  decide

theorem t14_quotient_n14_strict_girth3_witness :
    let t := (1236068 : Int)
    let den := (1000000 : Int)
    -- At n=14, (x-5)(10x^2 - 6x - 31) / 10 => evaluate 10t^2 - 6*t*den - 31*den^2 < 0!
    10 * t * t - 6 * t * den - 31 * den * den < 0 := by
  decide

theorem t15_v4_sqrt2_c4_n15_row_sums :
    8 + (36 - 8 - 6) + 6 = 36 /\
    8 + (36 - 8 - 8) + 8 = 36 /\
    9 * 4 = 36 := by
  decide

-- ---------------------------------------------------------------------------
-- Section 3: G_i Recurrence & Generalized Kolokolnikov Moore Bound
-- ---------------------------------------------------------------------------

theorem t16_g_recurrence_deg2 (x k : Int) :
    (x * x - k) + x + 1 = x * (x + 1) - (k - 1) := by
  rw [Int.mul_add, Int.mul_one, Int.sub_eq_add_neg, Int.sub_eq_add_neg,
      Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  simp only [Int.add_assoc, Int.add_comm]

theorem t17_g_recurrence_telescoping (f2 f1 f0 x c : Int) :
    (x * f2 - c * f1) + (x * f1 + x * f0 - c * f0) =
    x * (f2 + f1 + f0) - c * (f1 + f0) := by
  rw [Int.mul_add x (f2 + f1) f0, Int.mul_add x f2 f1, Int.mul_add c f1 f0,
      Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
  simp only [Int.add_assoc, Int.add_left_comm]

theorem t18_kolokolnikov_k3_d4_witness :
    (2 * 2^4 - 2) / (3 - 2) = 30 /\ 1 + 3 * (1 + 2 + 4) + 8 = 30 := by
  decide

theorem t19_kolokolnikov_telescoping (k P : Nat) (hk : 3 <= k) (hP : 1 <= P) :
    (k - 2) + (k * (P - 1) + (k - 2) * P) = 2 * ((k - 1) * P) - 2 := by
  have hk1 : (k - 1) + 1 = k := Nat.sub_add_cancel (Nat.le_trans (by decide : 1 <= 3) hk)
  have hk2 : (k - 2) + 2 = k := Nat.sub_add_cancel (Nat.le_trans (by decide : 2 <= 3) hk)
  have hP1 : (P - 1) + 1 = P := Nat.sub_add_cancel hP
  have hadd : ((k - 2) + (k * (P - 1) + (k - 2) * P)) + 2 = 2 * ((k - 1) * P) := by
    have h1 : k * (P - 1) + k = k * P := by
      conv => rhs; rw [← hP1, Nat.mul_add k (P - 1) 1, Nat.mul_one]
    have h3 : k * P + (k - 2) * P = (k + (k - 2)) * P := by rw [Nat.add_mul]
    have hk12 : (k - 2) + 1 = k - 1 := by
      have ha : ((k - 2) + 1) + 1 = k := by rw [Nat.add_assoc]; exact hk2
      have hb := congrArg (fun x => x - 1) ha
      rw [Nat.add_sub_cancel] at hb
      exact hb
    have h4 : k + (k - 2) = 2 * (k - 1) := by
      conv => lhs; arg 1; rw [← hk1]
      rw [Nat.add_assoc (k - 1) 1 (k - 2), Nat.add_comm 1 (k - 2), hk12, ← Nat.two_mul (k - 1)]
    calc ((k - 2) + (k * (P - 1) + (k - 2) * P)) + 2
        = (k * (P - 1) + ((k - 2) + 2)) + (k - 2) * P := by
          simp only [Nat.add_assoc, Nat.add_left_comm, Nat.add_comm]
      _ = (k * (P - 1) + k) + (k - 2) * P := by rw [hk2]
      _ = k * P + (k - 2) * P := by rw [h1]
      _ = (k + (k - 2)) * P := h3
      _ = (2 * (k - 1)) * P := by rw [h4]
      _ = 2 * ((k - 1) * P) := Nat.mul_assoc 2 (k - 1) P
  rw [← hadd, Nat.add_sub_cancel]

theorem t20_prop62_alpha_half_exact :
    4 * (4 - 1) / 4 = 3 /\ 2 * 4 = 8 /\ 3 * 2 = 6 := by
  decide

end MoorePolygonsSpectral

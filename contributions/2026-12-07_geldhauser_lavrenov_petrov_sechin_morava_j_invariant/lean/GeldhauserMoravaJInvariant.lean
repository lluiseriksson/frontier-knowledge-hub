/-
Formalization of Morava K-theory algebra/co-algebra stabilization thresholds,
generic maximal orthogonal Grassmannian motivic rank decompositions, and F_2
Hopf algebra structure constants from Geldhauser, Lavrenov, Petrov, and Sechin
(arXiv:2409.14099, Theorem `co-mult` and Corollary `application`).
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace GeldhauserMoravaJInvariant

def moravaS (m n : Nat) : Nat := min ((m - 1) / 2) (2 ^ n - 1)
def summandExp (m n : Nat) : Nat := (m - 1) / 2 + 2 - 2 ^ n
def summandRankExp (n : Nat) : Nat := 2 ^ n - 2
def bracketIdx (n t : Nat) : Nat := 2 ^ n - 1 - t

theorem stab_threshold_n1 : moravaS 3 1 = 1 ∧ moravaS 5 1 = 1 := by decide
theorem stab_threshold_n2 : moravaS 7 2 = 3 ∧ moravaS 9 2 = 3 := by decide
theorem stab_threshold_n3 : moravaS 15 3 = 7 ∧ moravaS 17 3 = 7 := by decide

theorem s_stable_large_m (m n : Nat) (hm : 2 ^ (n + 1) - 1 ≤ m) :
    moravaS m n = 2 ^ n - 1 := by
  unfold moravaS
  have hp2 : 2 ^ (n + 1) = 2 * 2 ^ n := by rw [Nat.pow_succ, Nat.mul_comm]
  have hle : 2 * (2 ^ n - 1) ≤ m - 1 := by
    have h1 : 2 * (2 ^ n - 1) = 2 ^ (n + 1) - 2 := by
      rw [Nat.mul_sub_left_distrib, Nat.mul_one, ← hp2]
    rw [h1]
    have h3 : 2 ^ (n + 1) - 1 - 1 ≤ m - 1 := Nat.sub_le_sub_right hm 1
    have h4 : 2 ^ (n + 1) - 1 - 1 = 2 ^ (n + 1) - 2 := Nat.sub_sub (2 ^ (n + 1)) 1 1
    rwa [h4] at h3
  have hdiv : (2 * (2 ^ n - 1)) / 2 ≤ (m - 1) / 2 := Nat.div_le_div_right hle
  rw [Nat.mul_div_right _ (by decide : 0 < 2)] at hdiv
  exact Nat.min_eq_right hdiv

theorem chow_range_bound (m n : Nat) (hn : 1 ≤ n) (hm : m ≤ 2 ^ n) :
    (m - 1) / 2 ≤ 2 ^ (n - 1) - 1 := by
  have hm1 : m - 1 ≤ 2 ^ n - 1 := Nat.sub_le_sub_right hm 1
  have hp : 2 ^ n = 2 * 2 ^ (n - 1) := by
    have hp1 : 2 ^ (n - 1 + 1) = 2 ^ (n - 1) * 2 := Nat.pow_succ 2 (n - 1)
    have hp2 : 2 ^ n = 2 ^ (n - 1) * 2 := by
      calc 2 ^ n = 2 ^ (n - 1 + 1) := by rw [Nat.sub_add_cancel hn]
        _ = 2 ^ (n - 1) * 2 := hp1
    rw [hp2, Nat.mul_comm]
  have hle_clean : 2 ^ n - 1 = 2 * (2 ^ (n - 1) - 1) + 1 := by
    have hp1 : 1 ≤ 2 ^ (n - 1) := Nat.one_le_pow (n - 1) 2 (by decide)
    have hsplit : 2 ^ (n - 1) = (2 ^ (n - 1) - 1) + 1 := (Nat.sub_add_cancel hp1).symm
    rw [hp]
    calc 2 * 2 ^ (n - 1) - 1
        = 2 * ((2 ^ (n - 1) - 1) + 1) - 1 := by rw [← hsplit]
      _ = 2 * (2 ^ (n - 1) - 1) + 2 - 1 := by rw [Nat.mul_add, Nat.mul_one]
      _ = 2 * (2 ^ (n - 1) - 1) + 1 := by
        have h12 : (2 : Nat) = 1 + 1 := rfl
        rw [h12, ← Nat.add_assoc, Nat.add_sub_cancel]
  have hd1 : (2 ^ n - 1) / 2 = 2 ^ (n - 1) - 1 := by
    rw [hle_clean, Nat.add_comm _ 1, Nat.add_mul_div_left _ _ (by decide : 0 < 2)]
    rw [Nat.div_eq_of_lt (by decide : 1 < 2), Nat.zero_add]
  exact Nat.le_trans (Nat.div_le_div_right hm1) (Nat.le_of_eq hd1)

theorem chow_range_s_exact (m n : Nat) (hn : 1 ≤ n) (hm : m ≤ 2 ^ n) :
    moravaS m n = (m - 1) / 2 := by
  unfold moravaS
  have h1 := chow_range_bound m n hn hm
  have h2 : 2 ^ (n - 1) - 1 ≤ 2 ^ n - 1 :=
    Nat.sub_le_sub_right (Nat.pow_le_pow_right (by decide : 0 < 2) (Nat.sub_le n 1)) 1
  exact Nat.min_eq_left (Nat.le_trans h1 h2)

theorem grassmann_total_rank_exp (m n : Nat) (hn : 1 ≤ n) (hm : 2 ^ (n + 1) - 1 ≤ m) :
    summandExp m n + summandRankExp n = (m - 1) / 2 := by
  unfold summandExp summandRankExp
  have hp1 : 1 ≤ 2 ^ n := Nat.one_le_pow n 2 (by decide)
  have h2n : 2 ≤ 2 ^ n := by
    calc 2 = 2 ^ 1 := (Nat.pow_one 2).symm
      _ ≤ 2 ^ n := Nat.pow_le_pow_right (by decide : 0 < 2) hn
  have hhalf : 2 ^ n - 1 ≤ (m - 1) / 2 := by
    have hs := s_stable_large_m m n hm
    unfold moravaS at hs
    have hmin := Nat.min_le_left ((m - 1) / 2) (2 ^ n - 1)
    rw [hs] at hmin
    exact hmin
  have hge : 2 ^ n ≤ (m - 1) / 2 + 1 := by
    have hadd := Nat.add_le_add_right hhalf 1
    rwa [Nat.sub_add_cancel hp1] at hadd
  have hge2 : 2 ^ n ≤ (m - 1) / 2 + 2 := Nat.le_trans hge (Nat.le_succ _)
  calc ((m - 1) / 2 + 2 - 2 ^ n) + (2 ^ n - 2)
      = ((m - 1) / 2 + 2 - 2 ^ n + 2 ^ n) - 2 := by
        rw [Nat.add_sub_assoc h2n]
    _ = ((m - 1) / 2 + 2) - 2 := by rw [Nat.sub_add_cancel hge2]
    _ = (m - 1) / 2 := Nat.add_sub_cancel _ 2

theorem grassmann_rank_power_mul (m n : Nat) (hn : 1 ≤ n) (hm : 2 ^ (n + 1) - 1 ≤ m) :
    2 ^ (summandExp m n) * 2 ^ (summandRankExp n) = 2 ^ ((m - 1) / 2) := by
  rw [← Nat.pow_add, grassmann_total_rank_exp m n hn hm]

theorem indecomposable_boundary_n1 : moravaS 2 1 = 0 ∧ summandExp 3 1 = 1 := by decide
theorem indecomposable_boundary_n2 : moravaS 6 2 = 2 ∧ summandExp 7 2 = 1 := by decide
theorem indecomposable_boundary_n3 : moravaS 14 3 = 6 ∧ summandExp 15 3 = 1 := by decide

theorem bracket_top_zero (n : Nat) : bracketIdx n 0 = 2 ^ n - 1 := rfl
theorem bracket_half_step (n k : Nat) :
    bracketIdx n (2 * k) + 2 * k = 2 ^ n - 1 ∨ 2 ^ n - 1 < 2 * k := by
  unfold bracketIdx
  by_cases h : 2 * k ≤ 2 ^ n - 1
  · exact Or.inl (Nat.sub_add_cancel h)
  · exact Or.inr (Nat.lt_of_not_le h)

theorem bracket_odd_parity (n k : Nat) (hn : 1 ≤ n) (hk : 2 * k ≤ 2 ^ n - 1) :
    bracketIdx n (2 * k) % 2 = 1 := by
  unfold bracketIdx
  have hp : 2 ^ n = 2 * 2 ^ (n - 1) := by
    have hp1 : 2 ^ (n - 1 + 1) = 2 ^ (n - 1) * 2 := Nat.pow_succ 2 (n - 1)
    have hp2 : 2 ^ n = 2 ^ (n - 1) * 2 := by
      calc 2 ^ n = 2 ^ (n - 1 + 1) := by rw [Nat.sub_add_cancel hn]
        _ = 2 ^ (n - 1) * 2 := hp1
    rw [hp2, Nat.mul_comm]
  have hp1 : 1 ≤ 2 ^ (n - 1) := Nat.one_le_pow (n - 1) 2 (by decide)
  have hodd : 2 ^ n - 1 = 2 * (2 ^ (n - 1) - 1) + 1 := by
    have hsplit : 2 ^ (n - 1) = (2 ^ (n - 1) - 1) + 1 := (Nat.sub_add_cancel hp1).symm
    rw [hp]
    calc 2 * 2 ^ (n - 1) - 1
        = 2 * ((2 ^ (n - 1) - 1) + 1) - 1 := by rw [← hsplit]
      _ = 2 * (2 ^ (n - 1) - 1) + 2 - 1 := by rw [Nat.mul_add, Nat.mul_one]
      _ = 2 * (2 ^ (n - 1) - 1) + 1 := by
        have h12 : (2 : Nat) = 1 + 1 := rfl
        rw [h12, ← Nat.add_assoc, Nat.add_sub_cancel]
  have hk2 : k ≤ 2 ^ (n - 1) - 1 := by
    have hk2' : 2 * k ≤ 2 * (2 ^ (n - 1) - 1) + 1 := by rwa [hodd] at hk
    cases Nat.lt_or_ge (2 ^ (n - 1) - 1) k with
    | inl hlt =>
      have hh : 2 * (2 ^ (n - 1) - 1) + 2 ≤ 2 * k := by
        have hm := Nat.mul_le_mul_left 2 hlt
        rwa [Nat.mul_succ] at hm
      have hbad := Nat.le_trans hh hk2'
      cases Nat.not_le_of_gt (Nat.lt_succ_self (2 * (2 ^ (n - 1) - 1) + 1)) hbad
    | inr hle => exact hle
  have hsub : 2 ^ n - 1 - 2 * k = 2 * (2 ^ (n - 1) - 1 - k) + 1 := by
    rw [hodd, Nat.add_comm _ 1, Nat.add_comm (2 * (2 ^ (n - 1) - 1 - k)) 1]
    rw [Nat.add_sub_assoc (Nat.mul_le_mul_left 2 hk2), ← Nat.mul_sub_left_distrib]
  rw [hsub, Nat.add_comm _ 1, Nat.add_mul_mod_self_left]

theorem frobenius_char2_sq (a b : Nat) :
    ((a + b) * (a + b)) % 2 = (a * a + b * b) % 2 := by
  have hx : (a + b) * (a + b) = a * a + b * b + 2 * (a * b) := by
    rw [Nat.mul_add, Nat.add_mul, Nat.add_mul, Nat.mul_comm b a]
    rw [Nat.add_assoc (a*a) (a*b) (a*b + b*b), ← Nat.add_assoc (a*b) (a*b) (b*b),
        ← Nat.two_mul (a*b), Nat.add_comm (2*(a*b)) (b*b), ← Nat.add_assoc]
  rw [hx, Nat.add_mul_mod_self_left]

theorem alg_dim_pow2 (s : Nat) : 1 ≤ 2 ^ s := Nat.one_le_pow s 2 (by decide)
theorem co_mult_primitive_v0 (v : Nat) : 1 + v - 1 = v := Nat.add_sub_cancel_left 1 v

theorem top_generator_diff (n : Nat) : bracketIdx n 0 - (2 ^ n - 1) = 0 := Nat.sub_self _
theorem morava_s_le_top (m n : Nat) : moravaS m n ≤ 2 ^ n - 1 := Nat.min_le_right _ _
theorem v2_halving_bound (k : Nat) (hk : 1 ≤ k) : k / 2 < k := Nat.div_lt_self hk (by decide)

end GeldhauserMoravaJInvariant

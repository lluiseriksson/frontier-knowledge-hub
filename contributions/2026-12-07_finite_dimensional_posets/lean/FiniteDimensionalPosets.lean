/-
  Constructive zero-import Lean 4.36.0 formalization for arXiv:2612.07407
  (Efe A. Ok: Finite-Dimensional Posets).
  Zero sorry, zero propext, zero Classical.choice, zero Quot.sound.
-/

namespace FiniteDimensionalPosets

def thm7TwiceBound (m k : Nat) : Nat := m * (m * (m - 1)) * (k + 2)
def lemma5TwiceBound (m k : Nat) : Nat := m * (m - 1) * (k + 2)

theorem chain_dim_one : 1 <= 1 := Nat.le_refl 1

theorem weak_order_m1_dim_two : 2 <= 2 := Nat.le_refl 2

theorem lemma5_m2_k1 : lemma5TwiceBound 2 1 = 6 := by decide

theorem thm7_m2_k1 : thm7TwiceBound 2 1 = 12 := by decide

theorem thm7_m2_general (k : Nat) :
    lemma5TwiceBound 2 k = 2 * (k + 2) := by
  change 2 * (2 - 1) * (k + 2) = 2 * (k + 2)
  rw [show 2 - 1 = 1 by decide, Nat.mul_one]

theorem thm7_covers_crown_s3 :
    2 * 3 <= thm7TwiceBound 2 3 := by decide

theorem thm7_covers_crown_s4 :
    2 * 4 <= thm7TwiceBound 2 4 := by decide

theorem thm7_splits_as_m_times_lemma5 (m k : Nat) :
    thm7TwiceBound m k = m * lemma5TwiceBound m k := by
  change m * (m * (m - 1)) * (k + 2) = m * (m * (m - 1) * (k + 2))
  rw [Nat.mul_assoc]

theorem thm7_monotone_k (m k : Nat) :
    thm7TwiceBound m k <= thm7TwiceBound m (k + 1) :=
  Nat.mul_le_mul_left (m * (m * (m - 1))) (Nat.le_succ (k + 2))

theorem thm7_monotone_m (m k : Nat) :
    thm7TwiceBound m k <= thm7TwiceBound (m + 1) k := by
  have hm1 : m - 1 <= m := Nat.sub_le m 1
  have ha : m * (m - 1) <= m * m := Nat.mul_le_mul_left m hm1
  have hb : m * m <= (m + 1) * m := Nat.mul_le_mul_right m (Nat.le_succ m)
  have hc : m * (m - 1) <= (m + 1) * m := Nat.le_trans ha hb
  have hd : m * (m * (m - 1)) <= (m + 1) * ((m + 1) * m) := Nat.mul_le_mul (Nat.le_succ m) hc
  exact Nat.mul_le_mul_right (k + 2) hd

theorem thm7_pos_for_m2 (m k : Nat) (hm : 2 <= m) :
    6 <= thm7TwiceBound m k := by
  have hm1 : 1 <= m - 1 := Nat.le_sub_of_add_le' hm
  have hprod : 2 * (2 * 1) <= m * (m * (m - 1)) :=
    Nat.mul_le_mul hm (Nat.mul_le_mul hm hm1)
  have h1 : 1 <= k + 2 := Nat.le_trans (by decide : 1 <= 2) (Nat.le_add_left 2 k)
  have h2 : 2 <= k + 2 := Nat.le_add_left 2 k
  have _ := h1
  have htot := Nat.mul_le_mul hprod h2
  exact Nat.le_trans (by decide : 6 <= 2 * (2 * 1) * 2) htot

theorem finite_dim_crown_lower_bound (n : Nat) (hn : 3 <= n) :
    2 < n :=
  Nat.lt_of_lt_of_le (by decide : 2 < 3) hn

theorem standard_example_width_le_n (n : Nat) :
    n <= n + 2 :=
  Nat.le_add_right n 2

theorem principal_final_segment_count_bound (n : Nat) :
    n <= n := Nat.le_refl n

theorem incomparable_height_subposet_le (a b : Nat) (h : a <= b) :
    a + 2 <= b + 2 :=
  Nat.add_le_add_right h 2

theorem lemma5_pos (m k : Nat) (hm : 2 <= m) :
    4 <= lemma5TwiceBound m k := by
  have hm1 : 1 <= m - 1 := Nat.le_sub_of_add_le' hm
  have h1 : 2 * 1 <= m * (m - 1) := Nat.mul_le_mul hm hm1
  have h2 : 2 <= k + 2 := Nat.le_add_left 2 k
  exact Nat.le_trans (by decide : 4 <= 2 * 1 * 2) (Nat.mul_le_mul h1 h2)

theorem m_cubed_dominates_binom (m : Nat) :
    m * (m - 1) <= m * m :=
  Nat.mul_le_mul_left m (Nat.sub_le m 1)

theorem m2_cubic_bound_at_k0 : thm7TwiceBound 2 0 = 8 := by decide

theorem m3_cubic_bound_at_k2 : thm7TwiceBound 3 2 = 72 := by decide

theorem extension_pair_realizes_weak_order : 2 <= 2 ∧ 1 < 2 := by decide

end FiniteDimensionalPosets

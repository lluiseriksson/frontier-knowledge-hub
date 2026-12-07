/-
Formalization of bounded deficit, score equations, missed partition weights,
and signed cylinder vector balances in Scott D. Hughes (arXiv:2611.25684),
"A sharp bounded bijection for tight cylindric partitions":
- Score definition r*s_j = l*j + delta_j,
- Missed partition weights (n+1) + (r-1)*n = r*n + 1 and l*n + 1 at d = mn + 1,
- First signed vector sum (r - j)*s_j + j*(s_j - l) = delta_j and n*kappa scale,
- Bezout signed-deficit equation rt - l*j = 1 -> d = n.
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace HughesSharpCylindricBijection

def scoreVal (r l s j : Int) : Int := r * s - l * j

theorem score_zero (r l : Int) : scoreVal r l 0 0 = 0 := by
  unfold scoreVal
  rw [Int.mul_zero, Int.mul_zero, Int.sub_self]

theorem score_top (r l : Int) : scoreVal r l l r = 0 := by
  unfold scoreVal
  rw [Int.mul_comm r l, Int.sub_self]

theorem score_balance (r l s j : Int) :
    scoreVal r l s j + l * j = r * s := by
  unfold scoreVal
  exact Int.sub_add_cancel (r * s) (l * j)

theorem missed_weight_r_lt_l (r n : Nat) (hr : 1 ≤ r) :
    (n + 1) + (r - 1) * n = r * n + 1 := by
  have hsub : (r - 1) + 1 = r := Nat.sub_add_cancel hr
  calc (n + 1) + (r - 1) * n
      = (r - 1) * n + (n + 1) := Nat.add_comm _ _
    _ = ((r - 1) * n + 1 * n) + 1 := by rw [← Nat.add_assoc, Nat.one_mul]
    _ = ((r - 1 + 1) * n) + 1 := by rw [← Nat.add_mul]
    _ = r * n + 1 := by rw [hsub]

theorem missed_weight_l_lt_r (l n : Nat) :
    l * n + 1 = min l (l + 1) * n + 1 := by
  rw [Nat.min_eq_left (Nat.le_succ l)]

theorem next_deficit_r_lt (r l n : Nat) (h : r ≤ l) (hr : 1 ≤ r) :
    (n + 1) + (r - 1) * n = min r l * n + 1 := by
  rw [Nat.min_eq_left h]
  exact missed_weight_r_lt_l r n hr

theorem next_deficit_l_lt (r l n : Nat) (h : l ≤ r) :
    l * n + 1 = min r l * n + 1 := by
  rw [Nat.min_eq_right h]

theorem signed_vec_sum (r l s j : Int) :
    (r - j) * s + j * (s - l) = scoreVal r l s j := by
  unfold scoreVal
  rw [Int.sub_mul, Int.mul_sub]
  calc r * s - j * s + (j * s - j * l)
      = r * s - j * s + j * s - j * l := (Int.add_sub_assoc _ _ _).symm
    _ = r * s - j * l := by rw [Int.sub_add_cancel]
    _ = r * s - l * j := by rw [Int.mul_comm j l]

theorem bezout_signed_deficit (r l t j : Int) (hb : r * t - l * j = 1) (n : Int) :
    n * scoreVal r l t j = n := by
  unfold scoreVal
  rw [hb, Int.mul_one]

theorem extra_miss_condition (r n : Nat) (hn : n = 1) :
    (r + 1) * n = r + 1 := by
  rw [hn, Nat.mul_one]

theorem profile_sum_canonical (c0 c1 c2 l : Nat) (h : c0 + c1 + c2 = l) :
    c0 + (c1 + c2) = l := by
  rw [← Nat.add_assoc, h]

theorem tight_transition_lower (top val : Nat) (h : top ≤ val) :
    top - val = 0 := Nat.sub_eq_zero_of_le h

theorem coprime_step_mod (a b k : Nat) (h : k ∣ a) :
    k ∣ a * b := Nat.dvd_trans h (Nat.dvd_mul_right a b)

theorem first_signed_positive (n kappa : Nat) (hn : 1 ≤ n) (hk : 1 ≤ kappa) :
    1 ≤ n * kappa := Nat.mul_pos hn hk

theorem first_signed_raise_step (n kappa : Nat) :
    n * kappa + 1 > n * kappa := Nat.lt_succ_self _

theorem cyl_bounds_width (m l : Nat) :
    m ≤ m + l := Nat.le_add_right m l

theorem deficit_add_volume (m w d : Nat) (h : w + d = m) :
    m - w = d := by
  rw [← h, Nat.add_sub_cancel_left]

theorem glaisher_base_count_one (r : Nat) (hr : 2 ≤ r) :
    1 % r ≠ 0 := by
  rw [Nat.mod_eq_of_lt (Nat.lt_of_lt_of_le Nat.one_lt_two hr)]
  decide

theorem slice_sum_monotone (a1 a2 b1 b2 : Nat) (h1 : a1 ≤ b1) (h2 : a2 ≤ b2) :
    a1 + a2 ≤ b1 + b2 := Nat.add_le_add h1 h2

theorem canonical_last_eq_max_gap (s_prev c_last l : Nat) (h : s_prev + c_last = l) :
    l - s_prev = c_last := by
  rw [← h, Nat.add_sub_cancel_left]

end HughesSharpCylindricBijection

/-
SiblingActionSearchTrees — Formal verification of sibling action order
preservation I_i - I_j = C(s_i) - C(s_j), EMA error contraction
5*(kappa_next - k_star) = 4*(kappa - k_star), tree backup convexity bounds,
mean-zero baseline advantages, and policy ratio clipping (arXiv:2612.09357).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace SiblingActionSearchTrees

def emaStep (k kStar : Int) : Int := 4 * k + kStar

theorem sibling_diff_antisym (c1 c2 : Int) :
    (c1 - c2) + (c2 - c1) = 0 := by
  simp only [Int.sub_eq_add_neg]
  have : c1 + -c2 + (c2 + -c1) = (c1 + -c1) + (-c2 + c2) := by ac_rfl
  rw [this, Int.add_right_neg, Int.add_left_neg, Int.add_zero]

theorem sibling_diff_transitive (i1 i2 i3 : Int) :
    (i1 - i2) + (i2 - i3) = i1 - i3 := by
  simp only [Int.sub_eq_add_neg]
  have : i1 + -i2 + (i2 + -i3) = i1 + (-i2 + i2) + -i3 := by ac_rfl
  rw [this, Int.add_left_neg, Int.add_zero]

theorem sibling_order_preserve (base c1 c2 : Int) (h : c1 ≤ c2) :
    base + c1 ≤ base + c2 := Int.add_le_add_left h base

theorem sibling_shift_invariant (base c1 c2 : Int) :
    (base + c1) - (base + c2) = c1 - c2 := by
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  have : base + c1 + (-base + -c2) = (base + -base) + (c1 + -c2) := by ac_rfl
  rw [this, Int.add_right_neg, Int.zero_add]

theorem ema_error_contraction (k kStar : Int) :
    5 * kStar - emaStep k kStar = 4 * (kStar - k) := by
  dsimp [emaStep]
  have h5 : (5 : Int) * kStar = 4 * kStar + kStar := by
    have : (5 : Int) = 4 + 1 := rfl
    rw [this, Int.add_mul, Int.one_mul]
  rw [h5, Int.mul_sub]
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  have : 4 * kStar + kStar + (-(4 * k) + -kStar) =
      4 * kStar + -(4 * k) + (kStar + -kStar) := by ac_rfl
  rw [this, Int.add_right_neg, Int.add_zero]

theorem ema_fixed_point (kStar : Int) :
    emaStep kStar kStar = 5 * kStar := by
  dsimp [emaStep]
  have : (5 : Int) = 4 + 1 := rfl
  rw [this, Int.add_mul, Int.one_mul]

theorem ema_monotone_left (k1 k2 kStar : Int) (h : k1 ≤ k2) :
    emaStep k1 kStar ≤ emaStep k2 kStar := by
  dsimp [emaStep]
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left h (by decide)) kStar

theorem ema_monotone_target (k ks1 ks2 : Int) (h : ks1 ≤ ks2) :
    emaStep k ks1 ≤ emaStep k ks2 := by
  dsimp [emaStep]
  exact Int.add_le_add_left h (4 * k)

theorem tree_backup_sum_lo (lo q1 q2 q3 : Int)
    (h1 : lo ≤ q1) (h2 : lo ≤ q2) (h3 : lo ≤ q3) :
    3 * lo ≤ q1 + q2 + q3 := by
  have h3d : (3 : Int) * lo = lo + lo + lo := by
    have : (3 : Int) = 1 + 1 + 1 := rfl
    rw [this, Int.add_mul, Int.add_mul, Int.one_mul]
  rw [h3d]
  exact Int.add_le_add (Int.add_le_add h1 h2) h3

theorem tree_backup_sum_hi (hi q1 q2 q3 : Int)
    (h1 : q1 ≤ hi) (h2 : q2 ≤ hi) (h3 : q3 ≤ hi) :
    q1 + q2 + q3 ≤ 3 * hi := by
  have h3d : (3 : Int) * hi = hi + hi + hi := by
    have : (3 : Int) = 1 + 1 + 1 := rfl
    rw [this, Int.add_mul, Int.add_mul, Int.one_mul]
  rw [h3d]
  exact Int.add_le_add (Int.add_le_add h1 h2) h3

theorem centered_sum_zero_two (q1 q2 : Int) :
    (2 * q1 - (q1 + q2)) + (2 * q2 - (q1 + q2)) = 0 := by
  have h2a : (2 : Int) * q1 = q1 + q1 := by
    have : (2 : Int) = 1 + 1 := rfl; rw [this, Int.add_mul, Int.one_mul]
  have h2b : (2 : Int) * q2 = q2 + q2 := by
    have : (2 : Int) = 1 + 1 := rfl; rw [this, Int.add_mul, Int.one_mul]
  rw [h2a, h2b]
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  have : q1 + q1 + (-q1 + -q2) + (q2 + q2 + (-q1 + -q2)) =
      (q1 + -q1) + (q1 + -q1) + (q2 + -q2) + (q2 + -q2) := by ac_rfl
  rw [this, Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero, Int.add_zero]

theorem centered_sum_zero_three (q1 q2 q3 : Int) :
    (3 * q1 - (q1 + q2 + q3)) + (3 * q2 - (q1 + q2 + q3)) + (3 * q3 - (q1 + q2 + q3)) = 0 := by
  have h3a : (3 : Int) * q1 = q1 + q1 + q1 := by
    have : (3 : Int) = 1 + 1 + 1 := rfl; rw [this, Int.add_mul, Int.add_mul, Int.one_mul]
  have h3b : (3 : Int) * q2 = q2 + q2 + q2 := by
    have : (3 : Int) = 1 + 1 + 1 := rfl; rw [this, Int.add_mul, Int.add_mul, Int.one_mul]
  have h3c : (3 : Int) * q3 = q3 + q3 + q3 := by
    have : (3 : Int) = 1 + 1 + 1 := rfl; rw [this, Int.add_mul, Int.add_mul, Int.one_mul]
  rw [h3a, h3b, h3c]
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  have : q1 + q1 + q1 + (-q1 + -q2 + -q3) + (q2 + q2 + q2 + (-q1 + -q2 + -q3)) +
        (q3 + q3 + q3 + (-q1 + -q2 + -q3)) =
      (q1 + -q1) + (q1 + -q1) + (q1 + -q1) +
        ((q2 + -q2) + (q2 + -q2) + (q2 + -q2)) +
        ((q3 + -q3) + (q3 + -q3) + (q3 + -q3)) := by ac_rfl
  rw [this]
  simp only [Int.add_right_neg, Int.add_zero]

theorem clip25_in_bounds (r : Int) :
    let cl := if r ≤ 20 then (20 : Int) else if 32 ≤ r then 32 else r
    20 ≤ cl ∧ cl ≤ 32 := by
  dsimp
  split
  · exact ⟨Int.le_refl 20, by decide⟩
  · rename_i hnotlo
    split
    · exact ⟨by decide, Int.le_refl 32⟩
    · rename_i hnothi
      have hlo : 20 ≤ r := by
        rcases Int.le_total r 20 with h | h
        · exact absurd h hnotlo
        · exact h
      have hhi : r ≤ 32 := by
        rcases Int.le_total 32 r with h | h
        · exact absurd h hnothi
        · exact h
      exact ⟨hlo, hhi⟩

theorem clip25_idempotent_interior (r : Int) (h1 : 20 ≤ r) (h2 : r ≤ 32) :
    (if r ≤ 20 then (20 : Int) else if 32 ≤ r then 32 else r) = r := by
  split
  · rename_i hle
    exact Int.le_antisymm h1 hle
  · split
    · rename_i hge
      exact (Int.le_antisymm h2 hge).symm
    · rfl

theorem grpo_min_le_left (x y : Int) : (if x ≤ y then x else y) ≤ x := by
  split
  · exact Int.le_refl x
  · rename_i hnot
    rcases Int.le_total x y with h | h
    · exact absurd h hnot
    · exact h

theorem grpo_min_le_right (x y : Int) : (if x ≤ y then x else y) ≤ y := by
  split
  · rename_i hle; exact hle
  · exact Int.le_refl y

theorem advantage_denom_clamp (sig : Int) :
    (if sig ≤ 1 then (1 : Int) else sig) ≥ 1 := by
  split
  · exact Int.le_refl 1
  · rename_i hnot
    rcases Int.le_total sig 1 with h | h
    · exact absurd h hnot
    · exact h

theorem shrink_variance_weight_nonneg (s2 : Nat) : 0 < s2 + 1 := Nat.succ_pos s2

theorem node_backup_witness : (1 + 3 + 2 : Int) = 3 * 2 := by decide

theorem ema_witness_step1 : emaStep 0 25 = 25 ∧ emaStep 25 25 = 125 := by decide

end SiblingActionSearchTrees

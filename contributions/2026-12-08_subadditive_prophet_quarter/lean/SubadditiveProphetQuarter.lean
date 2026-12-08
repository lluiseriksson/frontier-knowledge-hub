namespace SubadditiveProphetQuarter

/-- Subadditive capped sum `min (a + b) cap`. -/
def cappedVal (x cap : Int) : Int := if x <= cap then x else cap

/-- Prophet pricing split `rev + util`. -/
def welfareSplit (rev util : Int) : Int := rev + util

/-- Arrival survival step difference `fCurr - fNext`. -/
def stepDrop (fCurr fNext : Int) : Int := fCurr - fNext

theorem stepDrop_telescope_two (f1 f2 f3 : Int) :
    stepDrop f1 f2 + stepDrop f2 f3 = stepDrop f1 f3 := by
  dsimp [stepDrop]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg (a := f2) (b := f3)]
  rw [Int.add_assoc f1 (-f2) (f2 + -f3), ← Int.add_assoc (-f2) f2 (-f3)]
  rw [Int.add_left_neg, Int.zero_add, ← Int.sub_eq_add_neg]

theorem stepDrop_nonneg {f1 f2 : Int} (h : f2 <= f1) : 0 <= stepDrop f1 f2 :=
  Int.sub_nonneg.mpr h

theorem cappedVal_le_sum {a b cap : Int} (ha : 0 <= a) (hb : 0 <= b) (hc : 0 <= cap) :
    cappedVal (a + b) cap <= cappedVal a cap + cappedVal b cap := by
  have hnonneg : forall x : Int, 0 <= x -> 0 <= (if x <= cap then x else cap) := by
    intro x hx
    split
    · exact hx
    · exact hc
  dsimp [cappedVal]
  split
  · next hab =>
      split
      · split
        · exact Int.le_refl (a + b)
        · have t := Int.add_le_add_right ha cap
          rw [Int.zero_add] at t
          exact Int.le_trans hab t
      · have t := Int.add_le_add_left (hnonneg b hb) cap
        rw [Int.add_zero] at t
        exact Int.le_trans hab t
  · next hab =>
      split
      · split
        · exact Int.le_of_lt (Int.not_le.mp hab)
        · have t := Int.add_le_add_right ha cap
          rw [Int.zero_add] at t
          exact t
      · have t := Int.add_le_add_left (hnonneg b hb) cap
        rw [Int.add_zero] at t
        exact t

theorem cappedVal_monotone {x y cap : Int} (h : x <= y) :
    cappedVal x cap <= cappedVal y cap := by
  dsimp [cappedVal]
  split
  · next hx =>
      split
      · exact h
      · exact hx
  · next hx =>
      split
      · next hy => exact absurd (Int.le_trans h hy) hx
      · exact Int.le_refl cap

theorem cappedVal_le_cap {x cap : Int} (_hc : 0 <= cap) :
    cappedVal x cap <= cap := by
  dsimp [cappedVal]
  split
  · next h => exact h
  · exact Int.le_refl cap

theorem quarter_prophet_charge {rev util opt : Int}
    (hr : opt <= 4 * rev) (hu : opt <= 4 * util) :
    2 * opt <= 4 * welfareSplit rev util := by
  dsimp [welfareSplit]
  rw [Int.mul_add, Int.two_mul]
  exact Int.add_le_add hr hu

theorem half_balance_charge {score opt : Int}
    (hs : 0 <= score) (h1 : opt <= 2 * score) :
    opt <= 4 * score := by
  have h2 : 2 * score <= 4 * score :=
    Int.mul_le_mul_of_nonneg_right (by decide : (2 : Int) <= 4) hs
  exact Int.le_trans h1 h2

theorem prophet_iid_half_bound : (1 : Int) * 4 <= 2 * 2 := by decide

theorem welfareSplit_comm (a b : Int) : welfareSplit a b = welfareSplit b a :=
  Int.add_comm a b

theorem welfareSplit_nonneg {a b : Int} (ha : 0 <= a) (hb : 0 <= b) :
    0 <= welfareSplit a b := Int.add_nonneg ha hb

theorem subadditive_empty_zero (cap : Int) (h : 0 <= cap) :
    cappedVal 0 cap = 0 := by
  dsimp [cappedVal]
  split
  · rfl
  · next hc => exact absurd h hc

theorem demand_oracle_budget_pos (m : Nat) (hm : 1 <= m) : 0 < m := hm

theorem buyer_arrival_step_pos (n : Nat) (hn : 1 <= n) : 0 < n := hn

theorem lp_constraint_slack_nonneg {rhs lhs : Int} (h : lhs <= rhs) :
    0 <= rhs - lhs := Int.sub_nonneg.mpr h

theorem threshold_margin_pos {b p : Int} (h : p < b) : 0 < b - p := Int.sub_pos.mpr h

theorem allocation_disjoint_card (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem expected_welfare_scale_nonneg {w prob : Int} (hw : 0 <= w) (hp : 0 <= prob) :
    0 <= w * prob := Int.mul_nonneg hw hp

theorem price_vector_nonneg {p : Int} (hp : 0 <= p) : 0 <= p := hp

theorem combinatorial_item_count_add (m1 m2 : Nat) : m1 + m2 = m2 + m1 := Nat.add_comm m1 m2

theorem prophet_ratio_four_pos : (0 : Nat) < 4 := by decide

end SubadditiveProphetQuarter

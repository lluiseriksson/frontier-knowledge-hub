/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11485
  Pandey et al. — GRB Afterglow Image Energy-Growth Constraints
  (20 theorems, Init-only).
-/

namespace GrbAfterglowEnergyGrowth

def eGrowth (k r : Int) : Int := (4 - k) * r - 1

def hFloor (h : Int) : Int := 4 * h - 3

def aspectMax2 (x : Int) : Int := if 2 <= x then x else 2

theorem eGrowth_eq_wind_at_k2 (r : Int) : eGrowth 2 r = 2 * r - 1 := by
  unfold eGrowth
  have h : (4 : Int) - 2 = 2 := rfl
  rw [h]

theorem eGrowth_ge_wind {k r : Int} (hk : k <= 2) (hr : 0 <= r) :
    2 * r - 1 <= eGrowth k r := by
  unfold eGrowth
  have h1 : 2 <= 4 - k := by
    have ha := Int.sub_le_sub_left hk 4
    have hc : (4 : Int) - 2 = 2 := rfl
    rw [hc] at ha
    exact ha
  exact Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_right h1 hr) 1

theorem wind_eq_hFloor_cleared (r : Int) : 2 * r - 1 = 2 * (1 + r) - 3 := by
  rw [@Int.mul_add 2 1 r, Int.mul_one, Int.add_comm 2 (2 * r)]
  rw [@Int.sub_eq_add_neg (2 * r + 2) 3, Int.add_assoc (2 * r) 2 (-3)]
  have h : (2 : Int) + -3 = -1 := rfl
  rw [h]
  exact (@Int.sub_eq_add_neg (2 * r) 1).symm

theorem eGrowth_at_k0 (r : Int) : eGrowth 0 r = 4 * r - 1 := by
  unfold eGrowth
  rw [Int.sub_zero]

theorem eGrowth_mono_r {k r1 r2 : Int} (hk : k <= 4) (hr : r1 <= r2) :
    eGrowth k r1 <= eGrowth k r2 :=
  Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left hr (Int.sub_nonneg_of_le hk)) 1

theorem eGrowth_anti_k {k1 k2 r : Int} (hk : k1 <= k2) (hr : 0 <= r) :
    eGrowth k2 r <= eGrowth k1 r :=
  Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_right (Int.sub_le_sub_left hk 4) hr) 1

theorem eGrowth_zero_r (k : Int) : eGrowth k 0 = -1 := by
  unfold eGrowth
  rw [Int.mul_zero, Int.zero_sub]

theorem hFloor_at_one : hFloor 1 = 1 := rfl

theorem hFloor_nonneg {h : Int} (hh : 1 <= h) : 0 <= hFloor h := by
  unfold hFloor
  have hm : 4 <= 4 * h := by
    have h1 := Int.mul_le_mul_of_nonneg_left hh (by decide : (0 : Int) <= 4)
    rw [Int.mul_one] at h1
    exact h1
  exact Int.sub_nonneg_of_le (Int.le_trans (by decide : (3 : Int) <= 4) hm)

theorem hFloor_mono {h1 h2 : Int} (h : h1 <= h2) : hFloor h1 <= hFloor h2 :=
  Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left h (by decide : (0 : Int) <= 4)) 3

theorem aspectMax2_ge_two (x : Int) : 2 <= aspectMax2 x := by
  unfold aspectMax2
  split
  · next h => exact h
  · exact Int.le_refl 2

theorem aspectMax2_ge_x (x : Int) : x <= aspectMax2 x := by
  unfold aspectMax2
  split
  · exact Int.le_refl x
  · next hn => exact Int.le_of_lt (Int.lt_of_not_ge hn)

theorem aspectMax2_eq_x {x : Int} (h : 2 <= x) : aspectMax2 x = x := by
  unfold aspectMax2
  split
  · rfl
  · next hn => exact absurd h hn

theorem aspectMax2_eq_two {x : Int} (h : x <= 2) : aspectMax2 x = 2 := by
  unfold aspectMax2
  split
  · next h2 => exact (Int.le_antisymm h2 h).symm
  · rfl

theorem aspectMax2_mono {a b : Int} (h : a <= b) : aspectMax2 a <= aspectMax2 b := by
  unfold aspectMax2
  split
  · next ha =>
    split
    · exact h
    · next hnb => exact absurd (Int.le_trans ha h) hnb
  · split
    · next hb => exact hb
    · exact Int.le_refl 2

theorem aspectMax2_idem (x : Int) : aspectMax2 (aspectMax2 x) = aspectMax2 x :=
  aspectMax2_eq_x (aspectMax2_ge_two x)

theorem eGrowth_nonneg_k2_r1 : 0 <= eGrowth 2 1 := by decide

theorem eGrowth_sample : eGrowth 0 2 = 7 := rfl

theorem hFloor_sample : hFloor 3 = 9 := rfl

theorem aspectMax2_sample : aspectMax2 5 = 5 := rfl

end GrbAfterglowEnergyGrowth

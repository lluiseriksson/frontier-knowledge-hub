-- PrefixReversalsSymmetricGroup.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09987

namespace PrefixReversalsSymmetricGroup

def prefRev (i x : Int) : Int :=
  if x <= i then i + 1 - x else x

def invCount2 (i : Int) : Int := i * (i - 1)

def revPairSum (i x : Int) : Int := prefRev i x + x

theorem prefRev_fixed_tail (i x : Int) (h : i < x) :
    prefRev i x = x := by
  dsimp [prefRev]
  split
  · next hle => exact False.elim (Int.not_le.mpr h hle)
  · rfl

theorem prefRev_le_branch (i x : Int) (h : x <= i) :
    prefRev i x = i + 1 - x := by
  dsimp [prefRev]
  split
  · rfl
  · next hn => exact False.elim (hn h)

theorem prefRev_maps_into_prefix (i x : Int) (hx1 : 1 <= x) (hxi : x <= i) :
    prefRev i x <= i := by
  rw [prefRev_le_branch i x hxi]
  rw [Int.sub_eq_add_neg, Int.add_assoc]
  have h1x : 1 + -x <= 0 := by
    have hstep := Int.add_le_add_left (Int.neg_le_neg hx1) 1
    simpa [Int.add_right_neg] using hstep
  have ha := Int.add_le_add_left h1x i
  simpa [Int.add_zero] using ha

theorem prefRev_involutive (i x : Int) (hx1 : 1 <= x) :
    prefRev i (prefRev i x) = x := by
  if hxi : x <= i then
    have hy : prefRev i x <= i := prefRev_maps_into_prefix i x hx1 hxi
    rw [prefRev_le_branch i (prefRev i x) hy, prefRev_le_branch i x hxi]
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    have ha : i + 1 + (-(i + 1) + x) = (i + 1 + -(i + 1)) + x := by ac_rfl
    rw [ha, Int.add_right_neg, Int.zero_add]
  else
    have hgt : i < x := Int.lt_of_not_ge hxi
    rw [prefRev_fixed_tail i x hgt, prefRev_fixed_tail i x hgt]

theorem prefRev_one_at_1 (x : Int) (hx1 : 1 <= x) :
    prefRev 1 x = x := by
  if h : x <= 1 then
    have hx : x = 1 := Int.le_antisymm h hx1
    rw [hx]
    decide
  else
    exact prefRev_fixed_tail 1 x (Int.lt_of_not_ge h)

theorem prefRev_endpoint_1 (i : Int) (hi : 1 <= i) :
    prefRev i 1 = i := by
  rw [prefRev_le_branch i 1 hi, Int.add_sub_cancel]

theorem prefRev_endpoint_i (i : Int) :
    prefRev i i = 1 := by
  rw [prefRev_le_branch i i (Int.le_refl i)]
  rw [Int.add_comm i 1, Int.add_sub_cancel]

theorem prefRev_pair_sum_branch (i x : Int) (h : x <= i) :
    revPairSum i x = i + 1 := by
  dsimp [revPairSum]
  rw [prefRev_le_branch i x h, Int.sub_eq_add_neg, Int.add_assoc, Int.add_left_neg, Int.add_zero]

theorem prefRev_antitone_prefix (i x y : Int) (hxy : x <= y) (hx : x <= i) (hy : y <= i) :
    prefRev i y <= prefRev i x := by
  rw [prefRev_le_branch i y hy, prefRev_le_branch i x hx]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add_left (Int.neg_le_neg hxy) (i + 1)

theorem prefRev_dist_preserving (i x y : Int) (hx : x <= i) (hy : y <= i) :
    prefRev i x - prefRev i y = y - x := by
  rw [prefRev_le_branch i x hx, prefRev_le_branch i y hy]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have ha : i + 1 + -x + (-i + -1 + y) = (i + -i) + (1 + -1) + (y + -x) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_right_neg, Int.zero_add, Int.zero_add]

theorem prefRev_preserves_ge_one (i x : Int) (hxi : x <= i) :
    1 <= prefRev i x := by
  rw [prefRev_le_branch i x hxi]
  rw [Int.sub_eq_add_neg, Int.add_comm i 1, Int.add_assoc]
  have hix : 0 <= i + -x := Int.sub_nonneg.mpr hxi
  have ha := Int.add_le_add_left hix 1
  simpa [Int.add_zero] using ha

theorem invCount2_zero : invCount2 0 = 0 := rfl

theorem invCount2_one : invCount2 1 = 0 := rfl

theorem invCount2_nonneg (i : Int) (hi : 1 <= i) :
    0 <= invCount2 i := by
  dsimp [invCount2]
  have hi0 : (0 : Int) <= i := Int.le_trans (by decide : (0 : Int) <= 1) hi
  exact Int.mul_nonneg hi0 (Int.sub_nonneg.mpr hi)

theorem invCount2_step (i : Int) :
    invCount2 (i + 1) - invCount2 i = 2 * i := by
  dsimp [invCount2]
  have h1 : i + 1 - 1 = i := Int.add_sub_cancel i 1
  rw [h1, Int.add_mul, Int.one_mul, Int.mul_sub, Int.mul_one, Int.sub_eq_add_neg, Int.sub_eq_add_neg,
    Int.neg_add, Int.neg_neg]
  have ha : i * i + i + (-(i * i) + i) = (i * i + -(i * i)) + (i + i) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.zero_add]
  have h2 : (2 : Int) = 1 + 1 := rfl
  rw [h2, Int.add_mul, Int.one_mul]

theorem invCount2_mod4_step (i : Int) :
    invCount2 (i + 4) - invCount2 i = 4 * (2 * i + 3) := by
  dsimp [invCount2]
  have h41 : i + 4 - 1 = i + 3 := by
    rw [Int.sub_eq_add_neg, Int.add_assoc]
    rfl
  rw [h41, Int.mul_sub, Int.mul_one]
  have hl : (i + 4) * (i + 3) = i * i + 3 * i + (4 * i + 12) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have c12 : (4 : Int) * 3 = 12 := rfl
    rw [c12, Int.mul_comm i 3]
  have hr : 4 * (2 * i + 3) = 8 * i + 12 := by
    rw [Int.mul_add, ← Int.mul_assoc]
    have c8 : (4 : Int) * 2 = 8 := rfl
    have c12 : (4 : Int) * 3 = 12 := rfl
    rw [c8, c12]
  rw [hl, hr]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have ha : i * i + 3 * i + (4 * i + 12) + (-(i * i) + i) =
      (i * i + -(i * i)) + (3 * i + 4 * i + i) + 12 := by ac_rfl
  rw [ha, Int.add_right_neg, Int.zero_add]
  rw [← Int.add_mul]
  have h34 : (3 : Int) + 4 = 7 := rfl
  rw [h34]
  have h71 : 7 * i + i = 8 * i := by
    have h8 : (8 : Int) = 7 + 1 := rfl
    rw [h8, Int.add_mul, Int.one_mul]
  rw [h71]

theorem prefRev_five_involutive_check :
    prefRev 5 (prefRev 5 2) = 2 := rfl

theorem prefRev_r2_swaps_1_2 :
    prefRev 2 1 = 2 ∧ prefRev 2 2 = 1 := by
  exact ⟨rfl, rfl⟩

theorem cycle_coprime_gap_3_5 :
    3 * 2 - 5 * 1 = (1 : Int) := rfl

theorem alt5_r5_r4_inv2_even :
    invCount2 5 = 20 ∧ invCount2 4 = 12 := by
  exact ⟨rfl, rfl⟩

end PrefixReversalsSymmetricGroup

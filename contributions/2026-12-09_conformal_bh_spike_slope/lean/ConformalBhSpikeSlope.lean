/-
  arXiv:2612.10768 — Conformal Regular Black Hole & Dark-Matter Spike Slope Laws
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace ConformalBhSpikeSlope

def spikeNum (g : Int) : Int := 9 - 2 * g
def spikeDen (g : Int) : Int := 4 - g
def rSq (x l : Int) : Int := x * x + l * l
def confNum (x l : Int) : Int := rSq x l + l * l
def horizonSq (m l : Int) : Int := 4 * (m * m) - l * l

private theorem sq_nonneg_int (x : Int) : 0 <= x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 <= -x := Int.neg_nonneg.mpr h
    have hm : 0 <= (-x) * (-x) := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem spike_excess_over_two (g : Int) :
    spikeNum g - 2 * spikeDen g = 1 := by
  unfold spikeNum spikeDen
  rw [Int.mul_sub 2 4 g]
  have h8 : 2 * 4 = (8 : Int) := rfl
  have hs1 : (9 - 2 * g) - (8 - 2 * g) = (9 - 2 * g) + -(8 - 2 * g) := Int.sub_eq_add_neg
  have hs2 : (9 : Int) - 2 * g = 9 + -(2 * g) := Int.sub_eq_add_neg
  have hs3 : (2 * g : Int) - 8 = 2 * g + -8 := Int.sub_eq_add_neg
  rw [h8, hs1, Int.neg_sub, hs2, hs3]
  rw [Int.add_assoc 9 (-(2 * g)) (2 * g + -8), ← Int.add_assoc (-(2 * g)) (2 * g) (-8)]
  rw [Int.add_left_neg, Int.zero_add]
  exact rfl

theorem spike_num_decomp (g : Int) : spikeNum g = 2 * spikeDen g + 1 := by
  have h := spike_excess_over_two g
  have h2 : 2 * spikeDen g + (spikeNum g - 2 * spikeDen g) = spikeNum g := by
    rw [Int.sub_eq_add_neg, Int.add_comm (spikeNum g) (-(2 * spikeDen g))]
    rw [← Int.add_assoc (2 * spikeDen g) (-(2 * spikeDen g)) (spikeNum g), Int.add_right_neg, Int.zero_add]
  rw [h] at h2
  exact h2.symm

theorem spike_cross_monotone (g1 g2 : Int) :
    spikeNum g2 * spikeDen g1 - spikeNum g1 * spikeDen g2 = g2 - g1 := by
  rw [spike_num_decomp g2, spike_num_decomp g1]
  rw [Int.add_mul (2 * spikeDen g2) 1 (spikeDen g1), Int.one_mul]
  rw [Int.add_mul (2 * spikeDen g1) 1 (spikeDen g2), Int.one_mul]
  rw [Int.mul_assoc 2 (spikeDen g2) (spikeDen g1), Int.mul_comm (spikeDen g2) (spikeDen g1)]
  rw [← Int.mul_assoc 2 (spikeDen g1) (spikeDen g2)]
  have hs :
      2 * spikeDen g1 * spikeDen g2 + spikeDen g1 - (2 * spikeDen g1 * spikeDen g2 + spikeDen g2) =
      spikeDen g1 - spikeDen g2 := by
    rw [Int.sub_eq_add_neg, Int.neg_add]
    rw [Int.add_assoc (2 * spikeDen g1 * spikeDen g2) (spikeDen g1) (-(2 * spikeDen g1 * spikeDen g2) + -spikeDen g2)]
    rw [Int.add_comm (spikeDen g1) (-(2 * spikeDen g1 * spikeDen g2) + -spikeDen g2)]
    rw [← Int.add_assoc (2 * spikeDen g1 * spikeDen g2) (-(2 * spikeDen g1 * spikeDen g2) + -spikeDen g2) (spikeDen g1)]
    rw [← Int.add_assoc (2 * spikeDen g1 * spikeDen g2) (-(2 * spikeDen g1 * spikeDen g2)) (-spikeDen g2)]
    rw [Int.add_right_neg, Int.zero_add, Int.add_comm (-spikeDen g2) (spikeDen g1), ← Int.sub_eq_add_neg]
  rw [hs]
  unfold spikeDen
  have ha1 : (4 : Int) - g1 = 4 + -g1 := Int.sub_eq_add_neg
  have ha2 : (4 : Int) - g2 = 4 + -g2 := Int.sub_eq_add_neg
  have ha3 : ((4 + -g1) : Int) - (4 + -g2) = (4 + -g1) + -(4 + -g2) := Int.sub_eq_add_neg
  rw [ha1, ha2, ha3, Int.neg_add, Int.neg_neg]
  rw [Int.add_assoc 4 (-g1) (-4 + g2), Int.add_comm (-g1) (-4 + g2)]
  rw [Int.add_assoc (-4) g2 (-g1), ← Int.add_assoc 4 (-4) (g2 + -g1), Int.add_right_neg, Int.zero_add]
  rw [← Int.sub_eq_add_neg]

theorem spike_den_pos {g : Int} (h : g < 4) : 0 < spikeDen g :=
  Int.sub_pos.mpr h

theorem spike_num_pos {g : Int} (h : g <= 4) : 0 < spikeNum g := by
  rw [spike_num_decomp]
  have hd : 0 <= 2 * spikeDen g :=
    Int.mul_nonneg (Int.le_of_lt (by decide : (0 : Int) < 2)) (Int.sub_nonneg.mpr h)
  exact Int.add_pos_of_nonneg_of_pos hd (by decide : (0 : Int) < 1)

theorem spike_slope_gt_two {g : Int} (_h : g < 4) : 2 * spikeDen g < spikeNum g := by
  have hd : 0 < spikeNum g - 2 * spikeDen g := by
    rw [spike_excess_over_two]
    exact (by decide : (0 : Int) < 1)
  exact Int.sub_pos.mp hd

theorem spike_at_zero_num : spikeNum 0 = 9 := by
  unfold spikeNum
  rw [Int.mul_zero, Int.sub_zero]

theorem spike_at_zero_den : spikeDen 0 = 4 := by
  unfold spikeDen
  rw [Int.sub_zero]

theorem spike_antitone_den {g1 g2 : Int} (h : g1 <= g2) : spikeDen g2 <= spikeDen g1 :=
  Int.sub_le_sub_left h 4

theorem spike_monotone_cross {g1 g2 : Int} (h : g1 <= g2) :
    spikeNum g1 * spikeDen g2 <= spikeNum g2 * spikeDen g1 := by
  have hd : 0 <= spikeNum g2 * spikeDen g1 - spikeNum g1 * spikeDen g2 := by
    rw [spike_cross_monotone]
    exact Int.sub_nonneg.mpr h
  exact Int.sub_nonneg.mp hd

theorem r_sq_nonneg (x l : Int) : 0 <= rSq x l :=
  Int.add_nonneg (sq_nonneg_int x) (sq_nonneg_int l)

theorem conf_ge_one (x l : Int) : rSq x l <= confNum x l := by
  unfold confNum
  exact Int.le_add_of_nonneg_right (sq_nonneg_int l)

theorem conf_le_two (x l : Int) : confNum x l <= 2 * rSq x l := by
  unfold confNum rSq
  rw [Int.two_mul]
  exact Int.add_le_add_left (Int.le_add_of_nonneg_left (sq_nonneg_int x)) (x * x + l * l)

theorem conf_at_origin (l : Int) : confNum 0 l = 2 * rSq 0 l := by
  unfold confNum rSq
  rw [Int.zero_mul, Int.zero_add, Int.two_mul]

theorem conf_zero_reg (x : Int) : confNum x 0 = rSq x 0 := by
  unfold confNum
  rw [Int.mul_zero, Int.add_zero]

theorem conf_nonneg (x l : Int) : 0 <= confNum x l :=
  Int.le_trans (r_sq_nonneg x l) (conf_ge_one x l)

theorem horizon_sq_nonneg {m l : Int} (hm : 0 <= m) (hl : 0 <= l) (hle : l <= 2 * m) :
    0 <= horizonSq m l := by
  unfold horizonSq
  have hl2 : l * l <= (2 * m) * (2 * m) :=
    Int.mul_le_mul hle hle hl (Int.mul_nonneg (Int.le_of_lt (by decide : (0 : Int) < 2)) hm)
  have hm2 : (2 * m) * (2 * m) = 4 * (m * m) := by
    rw [Int.mul_assoc 2 m (2 * m), ← Int.mul_assoc m 2 m, Int.mul_comm m 2]
    rw [Int.mul_assoc 2 m m, ← Int.mul_assoc 2 2 (m * m)]
    exact rfl
  rw [hm2] at hl2
  exact Int.sub_nonneg.mpr hl2

theorem horizon_sq_le_schwarzschild (m l : Int) : horizonSq m l <= 4 * (m * m) := by
  unfold horizonSq
  exact Int.sub_le_self (4 * (m * m)) (sq_nonneg_int l)

theorem horizon_sq_zero_reg (m : Int) : horizonSq m 0 = 4 * (m * m) := by
  unfold horizonSq
  rw [Int.mul_zero, Int.sub_zero]

theorem horizon_sq_antitone_l {m l1 l2 : Int} (h1 : 0 <= l1) (h12 : l1 <= l2) :
    horizonSq m l2 <= horizonSq m l1 := by
  unfold horizonSq
  have hl2 : 0 <= l2 := Int.le_trans h1 h12
  exact Int.sub_le_sub_left (Int.mul_le_mul h12 h12 h1 hl2) (4 * (m * m))

end ConformalBhSpikeSlope

/-
  arXiv:2612.10454 — PRISM: Frequency-Aware Partial Mixing for Time Series
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace PrismFrequencyMask

def dft4F0 (x0 x1 x2 x3 : Int) : Int := x0 + x1 + x2 + x3
def dft4F2 (x0 x1 x2 x3 : Int) : Int := (x0 + x2) - (x1 + x3)
def timeEnergy4 (x0 x1 x2 x3 : Int) : Int := x0 * x0 + x1 * x1 + x2 * x2 + x3 * x3

theorem dft4_f0_f2_sum (x0 x1 x2 x3 : Int) :
    dft4F0 x0 x1 x2 x3 + dft4F2 x0 x1 x2 x3 = 2 * (x0 + x2) := by
  unfold dft4F0 dft4F2
  have hs : (x0 + x2) - (x1 + x3) = (x0 + x2) + -(x1 + x3) := Int.sub_eq_add_neg
  have hr : x0 + x1 + x2 + x3 = (x0 + x2) + (x1 + x3) := by
    rw [Int.add_assoc (x0 + x1) x2 x3, Int.add_assoc x0 x1 (x2 + x3), Int.add_comm x1 (x2 + x3)]
    rw [Int.add_assoc x2 x3 x1, Int.add_comm x3 x1, ← Int.add_assoc x0 x2 (x1 + x3)]
  rw [hs, hr]
  rw [Int.add_assoc (x0 + x2) (x1 + x3) ((x0 + x2) + -(x1 + x3))]
  rw [Int.add_comm (x1 + x3) ((x0 + x2) + -(x1 + x3)), Int.add_assoc (x0 + x2) (-(x1 + x3)) (x1 + x3)]
  rw [Int.add_left_neg, Int.add_zero]
  have h2 : (2 : Int) = 1 + 1 := rfl
  rw [h2, Int.add_mul, Int.one_mul]

theorem dft4_constant_zero_nyquist (c : Int) : dft4F2 c c c c = 0 := by
  unfold dft4F2
  exact Int.sub_self (c + c)

theorem time_energy4_nonneg (x0 x1 x2 x3 : Int) : 0 <= timeEnergy4 x0 x1 x2 x3 := by
  unfold timeEnergy4
  have sq (z : Int) : 0 <= z * z := by
    rcases Int.le_total 0 z with h | h
    · exact Int.mul_nonneg h h
    · have hn : 0 <= -z := Int.neg_nonneg_of_nonpos h
      have hs : z * z = (-z) * (-z) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [hs]; exact Int.mul_nonneg hn hn
  exact Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (sq x0) (sq x1)) (sq x2)) (sq x3)

theorem dft4_f1_norm_nonneg (x0 x1 x2 x3 : Int) :
    0 <= (x0 - x2) * (x0 - x2) + (x3 - x1) * (x3 - x1) := by
  have sq (z : Int) : 0 <= z * z := by
    rcases Int.le_total 0 z with h | h
    · exact Int.mul_nonneg h h
    · have hn : 0 <= -z := Int.neg_nonneg_of_nonpos h
      have hs : z * z = (-z) * (-z) := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [hs]; exact Int.mul_nonneg hn hn
  exact Int.add_nonneg (sq (x0 - x2)) (sq (x3 - x1))

theorem spectral_mask_zero (h : Int) : 0 * h = 0 := Int.zero_mul h

theorem spectral_mask_one (h : Int) : 1 * h = h := Int.one_mul h

theorem low_pass_energy_le_total {eLow eHigh : Int} (hh : 0 <= eHigh) :
    eLow <= eLow + eHigh := Int.le_add_of_nonneg_right hh

theorem channel_dim_pos {c : Int} (hc : 1 <= c) : 0 < c :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hc

theorem freq_bin_shift (k1 k2 s : Int) : (k1 + s) - (k2 + s) = k1 - k2 := by
  have ha : (k1 + s) - (k2 + s) = (k1 + s) + -(k2 + s) := Int.sub_eq_add_neg
  have hb : k1 - k2 = k1 + -k2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc k1 s (-k2 + -s)]
  rw [Int.add_comm (-k2) (-s), ← Int.add_assoc s (-s) (-k2), Int.add_right_neg, Int.zero_add]

theorem conjugate_symmetry_even (a : Int) : (-a) * (-a) = a * a := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem patch_partition_split (kLow kHigh tot : Int) (h : kLow + kHigh = tot) (hh : 0 <= kHigh) :
    kLow <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hh

theorem horizon_len_step {t : Int} (ht : 0 <= t) : 0 < t + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left ht)

theorem weight_mixing_scale {w1 w2 g : Int} (hw : w1 <= w2) (hg : 0 <= g) :
    w1 * g <= w2 * g := Int.mul_le_mul_of_nonneg_right hw hg

theorem phase_cancel_zero (p : Int) : p + -p = 0 := Int.add_right_neg p

theorem fft_len_sq_pos {n : Int} (hn : 1 <= n) : 0 < n * n := by
  have hp := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hn
  exact Int.mul_pos hp hp

theorem energy_gap_nonneg {e1 e2 : Int} (h : e1 <= e2) : 0 <= e2 - e1 := Int.sub_nonneg.mpr h

theorem amp_prod_comm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem mode_sum_comm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem positive_freq_add {a b : Int} (ha : 0 < a) (hb : 0 < b) : 0 < a + b := Int.add_pos ha hb

theorem prism_energy_chain {e1 e2 cap : Int} (h1 : e1 <= e2) (h2 : e2 <= cap) :
    e1 <= cap := Int.le_trans h1 h2

end PrismFrequencyMask

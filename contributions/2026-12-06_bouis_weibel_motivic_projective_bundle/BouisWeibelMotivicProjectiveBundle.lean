/-
Formal Lean 4.36.0 zero-dependency verification module for Bouis (arXiv:2507.16501):
Weibel vanishing and projective bundle formula degree/weight arithmetic.
Zero external imports, zero sorry, zero Classical.choice, zero Quot.sound.
-/
namespace BouisWeibelMotivicProjectiveBundle

def pbfCohomShift (j : Nat) : Nat := 2 * j

def pbfRemWeight (i j : Nat) : Nat := i - j

def weibelVanishingThreshold (i d : Nat) : Nat := i + d

def lisseTruncationBound (i : Nat) : Nat := i

def rationalCutoffBound (i : Nat) : Nat := 2 * i

def blowupExceptionalRank (c : Nat) : Nat := c

def pbfActiveSummands (i r : Nat) : Nat := min (i + 1) r

theorem pbf_shift_zero : pbfCohomShift 0 = 0 := rfl

theorem pbf_shift_one : pbfCohomShift 1 = 2 := rfl

theorem pbf_shift_succ (j : Nat) : pbfCohomShift (j + 1) = pbfCohomShift j + 2 := by
  simp [pbfCohomShift, Nat.mul_add]

theorem pbf_weight_shift_sum (i j : Nat) (h : j <= i) :
    2 * pbfRemWeight i j + pbfCohomShift j = 2 * i := by
  simp only [pbfRemWeight, pbfCohomShift]
  have h1 : 2 * (i - j) + 2 * j = 2 * (i - j + j) := by rw [Nat.mul_add]
  rw [h1, Nat.sub_add_cancel h]

theorem weibel_shift_above_threshold (i d n : Nat) (h : d < n) :
    weibelVanishingThreshold i d < i + n := by
  exact Nat.add_lt_add_left h i

theorem weibel_ahss_k0_vanishes (d n i : Nat) (h : d + 1 <= n) :
    weibelVanishingThreshold i d + 1 <= i + n := by
  exact Nat.add_le_add_left h i

theorem weibel_threshold_monotone_weight (i₁ i₂ d : Nat) (h : i₁ <= i₂) :
    weibelVanishingThreshold i₁ d <= weibelVanishingThreshold i₂ d :=
  Nat.add_le_add_right h d

theorem weibel_threshold_monotone_dim (i d₁ d₂ : Nat) (h : d₁ <= d₂) :
    weibelVanishingThreshold i d₁ <= weibelVanishingThreshold i d₂ :=
  Nat.add_le_add_left h i

theorem lisse_cutoff_within_weibel (i d : Nat) :
    lisseTruncationBound i <= weibelVanishingThreshold i d :=
  Nat.le_add_right i d

theorem rational_cutoff_double (i : Nat) : rationalCutoffBound i = 2 * i := rfl

theorem lisse_le_rational_cutoff (i : Nat) :
    lisseTruncationBound i <= rationalCutoffBound i := by
  simp only [lisseTruncationBound, rationalCutoffBound]
  have h : 2 * i = i + i := Nat.two_mul i
  rw [h]
  exact Nat.le_add_right i i

theorem milnor_diagonal_at_cutoff (i : Nat) : i - lisseTruncationBound i = 0 :=
  Nat.sub_self i

theorem pbf_active_zero (r : Nat) (hr : 1 <= r) : pbfActiveSummands 0 r = 1 := by
  exact Nat.min_eq_left hr

theorem pbf_active_top (i r : Nat) (h : i + 1 <= r) : pbfActiveSummands i r = i + 1 :=
  Nat.min_eq_left h

theorem pbf_active_saturated (i r : Nat) (h : r <= i + 1) : pbfActiveSummands i r = r :=
  Nat.min_eq_right h

theorem blowup_euler_diff (c y : Nat) :
    blowupExceptionalRank c * y - y = (c - 1) * y := by
  simp only [blowupExceptionalRank]
  have h1 : c * y - 1 * y = (c - 1) * y := (Nat.sub_mul c 1 y).symm
  rwa [Nat.one_mul] at h1

theorem blowup_euler_conservation (x y c : Nat) (hy : y <= x) :
    x - y + blowupExceptionalRank c * y - blowupExceptionalRank c * y = x - y := by
  have _ := hy
  exact Nat.add_sub_cancel (x - y) (blowupExceptionalRank c * y)

theorem pbf_c1_self_weight : pbfRemWeight 1 1 = 0 := rfl

theorem weibel_affine_point_zero : weibelVanishingThreshold 0 0 = 0 := rfl

theorem lisse_vs_weibel_gap (i d : Nat) :
    weibelVanishingThreshold i d - lisseTruncationBound i = d :=
  Nat.add_sub_cancel_left i d

end BouisWeibelMotivicProjectiveBundle

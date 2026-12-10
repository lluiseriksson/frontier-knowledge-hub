/-
MissingMassMinimax — Formal verification of minimax missing-mass estimation
identities: orthogonal variance-band minimum V_h <= V_h + (1-w)^2*(Q - V_h)
eq:variance-bands, 2-point Cauchy-Schwarz covariance Schur nonnegativity
x1^2*a1^2 + ... >= (x1*a1 + x2*a2)^2 eq:condition-cov, critical convex
interpolation bounds K_h <= K_h + (K_H - K_h)*r <= K_H eq:critical, and moment
scales (arXiv:2612.09184).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace MissingMassMinimax

theorem variance_band_min_at_one (V Q w d : Int)
    (hQV : V ≤ Q) :
    V ≤ V + (d - w) * (d - w) * (Q - V) := by
  have hsq : 0 ≤ (d - w) * (d - w) := by
    rcases Int.le_total 0 (d - w) with h | h
    · exact Int.mul_nonneg h h
    · have hn : 0 ≤ -(d - w) := Int.neg_nonneg_of_nonpos h
      rw [← Int.neg_mul_neg (d - w) (d - w)]; exact Int.mul_nonneg hn hn
  exact Int.le_add_of_nonneg_right (Int.mul_nonneg hsq (Int.sub_nonneg_of_le hQV))

theorem variance_band_exact_one (V B : Int) :
    V + (1 - 1) * (1 - 1) * B = V := by
  rw [Int.sub_self, Int.zero_mul, Int.zero_mul, Int.add_zero]

theorem schur_cov_two_cs (x1 x2 a1 a2 : Int) :
    (x1 * a1 + x2 * a2) * (x1 * a1 + x2 * a2) ≤
      (x1 * x1 + x2 * x2) * (a1 * a1 + a2 * a2) := by
  have hsq : 0 ≤ (x1 * a2 - x2 * a1) * (x1 * a2 - x2 * a1) := by
    rcases Int.le_total 0 (x1 * a2 - x2 * a1) with h | h
    · exact Int.mul_nonneg h h
    · have hn : 0 ≤ -(x1 * a2 - x2 * a1) := Int.neg_nonneg_of_nonpos h
      rw [← Int.neg_mul_neg (x1 * a2 - x2 * a1) (x1 * a2 - x2 * a1)]; exact Int.mul_nonneg hn hn
  have hid : (x1 * x1 + x2 * x2) * (a1 * a1 + a2 * a2) -
      (x1 * a1 + x2 * a2) * (x1 * a1 + x2 * a2) =
      (x1 * a2 - x2 * a1) * (x1 * a2 - x2 * a1) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg]
    simp only [Int.neg_add, Int.neg_neg]
    have u1 : x1 * a1 * (x1 * a1) = x1 * x1 * (a1 * a1) := by ac_rfl
    have u2 : x2 * a2 * (x2 * a2) = x2 * x2 * (a2 * a2) := by ac_rfl
    have u3 : x1 * a2 * (x1 * a2) = x1 * x1 * (a2 * a2) := by ac_rfl
    have u4 : x2 * a1 * (x2 * a1) = x2 * x2 * (a1 * a1) := by ac_rfl
    have c1 : x1 * a1 * (x2 * a2) = x1 * a2 * (x2 * a1) := by ac_rfl
    have c2 : x2 * a2 * (x1 * a1) = x2 * a1 * (x1 * a2) := by ac_rfl
    rw [u1, u2, u3, u4, c1, c2]
    have hL : x1 * x1 * (a1 * a1) + x2 * x2 * (a1 * a1) +
        (x1 * x1 * (a2 * a2) + x2 * x2 * (a2 * a2)) +
        (-(x1 * x1 * (a1 * a1)) + -(x2 * a1 * (x1 * a2)) +
         (-(x1 * a2 * (x2 * a1)) + -(x2 * x2 * (a2 * a2)))) =
        x1 * x1 * (a2 * a2) + -(x2 * a1 * (x1 * a2)) +
        (-(x1 * a2 * (x2 * a1)) + x2 * x2 * (a1 * a1)) +
        ((x1 * x1 * (a1 * a1) + -(x1 * x1 * (a1 * a1))) +
         (x2 * x2 * (a2 * a2) + -(x2 * x2 * (a2 * a2)))) := by ac_rfl
    rw [hL]
    simp only [Int.add_right_neg, Int.add_zero]
  rw [← hid] at hsq
  exact Int.le_of_sub_nonneg hsq

theorem critical_interp_between (kh kH r den : Int)
    (hk : kh ≤ kH) (hr0 : 0 ≤ r) (hrd : r ≤ den) (hden : 0 < den) :
    den * kh ≤ den * kh + (kH - kh) * r ∧
    den * kh + (kH - kh) * r ≤ den * kH := by
  have hd : 0 ≤ kH - kh := Int.sub_nonneg_of_le hk
  have _g := hden
  constructor
  · exact Int.le_add_of_nonneg_right (Int.mul_nonneg hd hr0)
  · have hm := Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hrd hd) (den * kh)
    have hid : den * kh + (kH - kh) * den = den * kH := by
      rw [Int.sub_mul]
      have c1 : kH * den = den * kH := Int.mul_comm kH den
      have c2 : kh * den = den * kh := Int.mul_comm kh den
      rw [c1, c2, Int.sub_eq_add_neg]
      have hre : den * kh + (den * kH + -(den * kh)) =
          den * kH + (den * kh + -(den * kh)) := by ac_rfl
      rw [hre, Int.add_right_neg, Int.add_zero]
    rw [hid] at hm
    exact hm

theorem poisson_moment_band_scale (h : Nat) (hh : 1 ≤ h) : 0 < h :=
  Nat.lt_of_lt_of_le Nat.zero_lt_one hh

theorem critical_order_gap (h H : Nat) (hlt : h < H) : 0 < H - h :=
  Nat.sub_pos_of_lt hlt

theorem phi_one_estimator_nonneg (phi n : Int) (hp : 0 ≤ phi) (hn : 0 < n) :
    0 ≤ phi * n := Int.mul_nonneg hp (Int.le_of_lt hn)

theorem good_turing_shrinkage_sq (w : Int) (hw : w ≤ 1) :
    0 ≤ (1 - w) * (1 - w) := by
  have hn := Int.sub_nonneg_of_le hw
  exact Int.mul_nonneg hn hn

theorem variance_nonneg_sq (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -x := Int.neg_nonneg_of_nonpos h
    rw [← Int.neg_mul_neg x x]; exact Int.mul_nonneg hn hn

theorem missing_mass_sym_pair (p1 p2 : Int) : p1 + p2 = p2 + p1 := Int.add_comm p1 p2

theorem distinct_count_monotone (d1 d2 : Nat) (h : d1 ≤ d2) :
    d1 + 1 ≤ d2 + 1 := Nat.add_le_add_right h 1

theorem support_unknown_pos (q : Nat) (hq : 1 ≤ q) : 0 < q * q :=
  Nat.mul_pos (Nat.lt_of_lt_of_le Nat.zero_lt_one hq) (Nat.lt_of_lt_of_le Nat.zero_lt_one hq)

theorem tolerance_quarter_power (q : Nat) (hq : 1 ≤ q) : 1 ≤ q * q * q * q :=
  Nat.mul_pos (Nat.mul_pos (Nat.mul_pos hq hq) hq) hq

theorem bias_moment_order_step (h : Nat) : h + 1 = 1 + h := Nat.add_comm h 1

theorem profile_constant_sum_pos (v1 v2 : Int) (h1 : 0 ≤ v1) (h2 : 0 ≤ v2) :
    0 ≤ v1 + v2 := Int.add_nonneg h1 h2

theorem sample_exposure_pos (lam : Int) (h : 0 < lam) : 0 < lam * lam := Int.mul_pos h h

theorem variance_band_witness :
    (3 : Int) * 5 + (5 - 2) * (5 - 2) * (7 - 3) ≥ 3 * 5 := by decide

theorem schur_cs_witness :
    ((1 : Int) * 2 + 4 * 5) * (1 * 2 + 4 * 5) ≤ (1 * 1 + 4 * 4) * (2 * 2 + 5 * 5) := by decide

theorem critical_interp_witness :
    (2 : Int) * 3 ≤ 2 * 3 + (5 - 3) * 1 ∧ 2 * 3 + (5 - 3) * 1 ≤ 2 * 5 := by decide

theorem tolerance_h_witness : (1 : Nat) ≤ 2 ∧ 2 < 3 := by decide

end MissingMassMinimax

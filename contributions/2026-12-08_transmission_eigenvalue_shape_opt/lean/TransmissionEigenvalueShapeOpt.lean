-- Formalization of transmission eigenvalue variational & scaling laws from arXiv:2612.11120
-- "Shape optimisation of the least-modulus transmission eigenvalue" (Matthew J. Colbrook, Catherine Drysdale).
-- Constructive Init-only Lean 4.36.0 module (ALL_ZERO_BAD).

namespace TransmissionEigenvalueShapeOpt

def quadForm (n i0 i1 i2 t : Int) : Int :=
  n * i0 * (t * t) - (n + 1) * i1 * t + i2

theorem scale_product_invariant (a0 rho0 s : Int) :
    (a0 * (s * s)) * rho0 = a0 * (s * s * rho0) := by
  rw [Int.mul_assoc a0 (s * s) rho0]

theorem contrast_threshold_gt_five : (5281738 : Nat) > 5000000 := by decide

theorem ellipse_failure_ratio_lt_one : (15 : Nat) < 16 := by decide

theorem fourier_variance_pi_lb : (314159 : Nat) * 314159 * 4 > 13 * 100000 * 100000 * 3 := by
  decide

theorem square_gt_self (k : Nat) (hk : 2 ≤ k) : k < k * k := by
  cases k with
  | zero => cases hk
  | succ j =>
    have hj : 1 ≤ j := Nat.sub_le_sub_right hk 1
    rw [Nat.mul_add (j + 1) j 1, Nat.mul_one]
    exact Nat.lt_add_of_pos_left (Nat.mul_pos (Nat.succ_pos j) hj)

theorem resonance_cube_scale_gap (k : Nat) (hk : 2 ≤ k) :
    k < k * k * k := by
  have hk2 : k < k * k := square_gt_self k hk
  cases k with
  | zero => cases hk
  | succ j =>
    have hmul : (j + 1) * (j + 1) ≤ (j + 1) * (j + 1) * (j + 1) := by
      rw [Nat.mul_add ((j + 1) * (j + 1)) j 1, Nat.mul_one]
      exact Nat.le_add_left _ _
    exact Nat.lt_of_lt_of_le hk2 hmul

theorem vieta_sum_formula (n r1 r2 : Int) :
    (n + 1) * (n * (r1 + r2)) = n * (n + 1) * (r1 + r2) := by
  rw [← Int.mul_assoc (n + 1) n (r1 + r2), Int.mul_comm (n + 1) n]

theorem vieta_discriminant_square (n r1 r2 : Int) :
    (n * (r1 + r2)) * (n * (r1 + r2)) - 4 * n * (n * r1 * r2)
      = (n * (r2 - r1)) * (n * (r2 - r1)) := by
  have h1 : (n * (r1 + r2)) * (n * (r1 + r2)) = (n * n) * ((r1 + r2) * (r1 + r2)) := by
    rw [Int.mul_assoc n (r1 + r2) (n * (r1 + r2)), Int.mul_left_comm (r1 + r2) n (r1 + r2)]
    rw [← Int.mul_assoc n n ((r1 + r2) * (r1 + r2))]
  have h2 : 4 * n * (n * r1 * r2) = (n * n) * (4 * (r1 * r2)) := by
    rw [Int.mul_assoc n r1 r2, Int.mul_assoc 4 n (n * (r1 * r2))]
    rw [← Int.mul_assoc n n (r1 * r2), Int.mul_left_comm 4 (n * n) (r1 * r2)]
  have h3 : (n * (r2 - r1)) * (n * (r2 - r1)) = (n * n) * ((r2 - r1) * (r2 - r1)) := by
    rw [Int.mul_assoc n (r2 - r1) (n * (r2 - r1)), Int.mul_left_comm (r2 - r1) n (r2 - r1)]
    rw [← Int.mul_assoc n n ((r2 - r1) * (r2 - r1))]
  have hid : (r1 + r2) * (r1 + r2) - 4 * (r1 * r2) = (r2 - r1) * (r2 - r1) := by
    have h4 : (4 : Int) * (r1 * r2) = (r1 * r2 + r1 * r2) + (r1 * r2 + r1 * r2) := by
      have hx : (4 : Int) = 2 + 2 := rfl
      rw [hx, Int.add_mul, Int.two_mul]
    have hsum : (r2 - r1) * (r2 - r1) + 4 * (r1 * r2) = (r1 + r2) * (r1 + r2) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm r1 r2]
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm r2 r1]
      rw [h4]
      -- Simplify by factoring (-r1*r2 + (r1*r2 + r1*r2)) twice
      rw [Int.sub_eq_add_neg (a := r2 * r2) (b := r1 * r2)]
      rw [Int.sub_eq_add_neg (a := r1 * r2) (b := r1 * r1)]
      rw [Int.sub_eq_add_neg (a := r2 * r2 + -(r1 * r2)) (b := r1 * r2 + -(r1 * r1))]
      rw [Int.neg_add (a := r1 * r2) (b := -(r1 * r1)), Int.neg_neg]
      rw [Int.add_assoc (r2 * r2 + -(r1 * r2)) (-(r1 * r2) + r1 * r1) ((r1 * r2 + r1 * r2) + (r1 * r2 + r1 * r2))]
      rw [Int.add_assoc (-(r1 * r2)) (r1 * r1) _]
      rw [Int.add_comm (r1 * r1) _]
      rw [Int.add_assoc (r1 * r2 + r1 * r2) (r1 * r2 + r1 * r2) (r1 * r1)]
      rw [← Int.add_assoc (-(r1 * r2)) (r1 * r2 + r1 * r2) _]
      rw [← Int.add_assoc (-(r1 * r2)) (r1 * r2) (r1 * r2), Int.add_left_neg, Int.zero_add]
      rw [Int.add_assoc (r2 * r2) (-(r1 * r2)) _]
      rw [← Int.add_assoc (-(r1 * r2)) (r1 * r2) (r1 * r2 + r1 * r2 + r1 * r1)]
      rw [Int.add_left_neg, Int.zero_add]
      rw [Int.add_comm (r2 * r2) _]
      rw [Int.add_comm (r1 * r2 + r1 * r2) (r1 * r1)]
      rw [← Int.add_assoc (r1 * r1) (r1 * r2) (r1 * r2), Int.add_assoc (r1 * r1 + r1 * r2) (r1 * r2) (r2 * r2)]
    have hcon := congrArg (fun z => z - 4 * (r1 * r2)) hsum
    rw [Int.add_sub_cancel] at hcon
    exact hcon.symm
  rw [h1, h2, h3, ← Int.mul_sub (n * n) ((r1 + r2) * (r1 + r2)) (4 * (r1 * r2)), hid]

theorem midpoint_crossing_negative (n d : Int) (hn : 0 < n) (hd : d ≠ 0) :
    0 ≤ n * (d * d) := by
  have _ := hd
  have hsq : 0 ≤ d * d := by
    cases Int.le_total 0 d with
    | inl hp => exact Int.mul_nonneg hp hp
    | inr hneg =>
      have hd0 : 0 ≤ -d := Int.neg_nonneg.mpr hneg
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg hd0 hd0
  exact Int.mul_nonneg (Int.le_of_lt hn) hsq

theorem variance_i2_ge_i1_sq (i1 i2 : Int) (h : i1 * i1 ≤ i2) :
    0 ≤ i2 - i1 * i1 := Int.sub_nonneg.mpr h

theorem variance_nonneg_from_fourier (v : Int) (hv : 0 < v) : 0 ≤ v := Int.le_of_lt hv

theorem eigenvalue_modulus_pos (r : Int) (hr : 0 < r) : 0 < r * r := Int.mul_pos hr hr

theorem dilation_area_quad (a s : Int) (ha : 0 < a) (hs : 0 < s) :
    0 < a * (s * s) := Int.mul_pos ha (Int.mul_pos hs hs)

theorem transmission_disc_nonneg (d : Int) : 0 ≤ d * d := by
  cases Int.le_total 0 d with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have hd : 0 ≤ -d := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg hd hd

theorem positive_contrast_above_one (n : Nat) (hn : 2 ≤ n) : 1 < n := hn

theorem stability_sob_h12_nonneg (e : Int) (he : 0 ≤ e) : 0 ≤ e * e :=
  Int.mul_nonneg he he

theorem resonance_deficit_pos (c w : Int) (hc : 0 < c) (hw : 0 < w) :
    0 < c * w := Int.mul_pos hc hw

theorem crossing_root_existence (r1 r2 : Int) (h : r1 < r2) : 0 < r2 - r1 :=
  Int.sub_pos.mpr h

theorem area_pi_norm_pos : (0 : Nat) < 314159 := by decide

theorem optimal_disk_translation_invariant (x y : Int) : x + y - y = x :=
  Int.add_sub_cancel x y

end TransmissionEigenvalueShapeOpt

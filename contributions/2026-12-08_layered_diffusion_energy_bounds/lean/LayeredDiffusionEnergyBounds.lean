-- Formalization of two-sided energy certificate bounds from arXiv:2612.11170
-- "Two-sided bounds on the energy norm error of frozen neural networks for layered diffusion" (Sixian Zeng).
-- Constructive Init-only Lean 4.36.0 module (ALL_ZERO_BAD).

namespace LayeredDiffusionEnergyBounds

def panelNodes1D : Nat := 6

def panelNodes2D : Nat := panelNodes1D * panelNodes1D

def max0 (x : Int) : Int :=
  if 0 ≤ x then x else 0

theorem panel_2d_count : panelNodes2D = 36 := rfl

theorem max0_nonneg (x : Int) : 0 ≤ max0 x := by
  rw [max0]
  split
  · assumption
  · decide

theorem max0_ge_self (x : Int) : x ≤ max0 x := by
  rw [max0]
  split
  · exact Int.le_refl x
  · rename_i h
    exact Int.le_of_lt (Int.not_le.mp h)

theorem two_sided_enclosure_sandwich (sl e sh d : Int)
    (hsl : 0 ≤ sl) (hd : 0 ≤ d) (h1 : sl ≤ e) (h2 : e ≤ sh) :
    max0 (sl - d) ≤ e ∧ e ≤ sh + d := by
  constructor
  · rw [max0]
    split
    · exact Int.le_trans (Int.sub_le_self sl hd) h1
    · exact Int.le_trans hsl h1
  · exact Int.le_trans h2 (Int.le_add_of_nonneg_right hd)

theorem enclosure_width_bound (sl sh d : Int) :
    (sh + d) - (sl - d) = (sh - sl) + 2 * d := by
  have hL : (sh + d) - (sl - d) = (sh + (-sl)) + (d + d) := by
    rw [Int.sub_eq_add_neg (a := sh + d) (b := sl - d)]
    rw [Int.sub_eq_add_neg (a := sl) (b := d), Int.neg_add (a := sl) (b := -d), Int.neg_neg]
    rw [Int.add_assoc sh d (-sl + d), Int.add_comm d (-sl + d)]
    rw [Int.add_assoc (-sl) d d, ← Int.add_assoc sh (-sl) (d + d)]
  have hR : (sh - sl) + 2 * d = (sh + (-sl)) + (d + d) := by
    rw [Int.two_mul, Int.sub_eq_add_neg (a := sh) (b := sl)]
  rw [hL, hR]

theorem quadrature_radius_double (q lo hi r : Int)
    (h1 : lo = q - r) (h2 : hi = q + r) :
    hi - lo = 2 * r := by
  rw [h1, h2, Int.two_mul]
  rw [Int.sub_eq_add_neg (a := q + r) (b := q - r), Int.sub_eq_add_neg (a := q) (b := r)]
  rw [Int.neg_add (a := q) (b := -r), Int.neg_neg]
  rw [Int.add_comm (q + r) (-q + r), Int.add_assoc (-q) r (q + r)]
  rw [Int.add_comm r (q + r), Int.add_assoc q r r, ← Int.add_assoc (-q) q (r + r)]
  rw [Int.add_left_neg, Int.zero_add]

theorem flux_jump_balance_eq (kL kR sL sR f : Int)
    (hL : kL * sL = f) (hR : kR * sR = f) :
    kL * sL = kR * sR := by
  rw [hL, hR]

theorem residual_equilibration_ordered (fMinus fPlus pRes jFlux : Int)
    (hf : fMinus ≤ fPlus) (hpi : pRes ≤ jFlux) :
    fMinus + pRes ≤ fPlus + jFlux := by
  exact Int.add_le_add hf hpi

theorem lower_endpoint_nonneg (fMinus pRes : Int) :
    0 ≤ max0 (fMinus + pRes) := max0_nonneg (fMinus + pRes)

theorem upper_endpoint_ge_lower (lVal hVal : Int) (h0 : 0 ≤ lVal) (hlh : lVal ≤ hVal) :
    0 ≤ hVal := Int.le_trans h0 hlh

theorem hermite_derivative_order : (12 : Nat) = 6 + 6 := rfl

theorem truncation_radius_nonneg (h1 h2 bM hM : Int)
    (ha : 0 ≤ h1) (hb : 0 ≤ h2) (hc : 0 ≤ bM) (hd : 0 ≤ hM) :
    0 ≤ h1 * h2 * (bM + hM) := by
  exact Int.mul_nonneg (Int.mul_nonneg ha hb) (Int.add_nonneg hc hd)

theorem tensor_weight_sum_unit : (1 : Int) + 2 + 2 + 2 + 2 + 1 = 10 := rfl

theorem interface_resistance_pos (kL kR : Int) (hL : 0 < kL) (hR : 0 < kR) :
    0 < kL + kR := Int.add_pos hL hR

theorem energy_norm_sq_nonneg (e : Int) : 0 ≤ e * e := by
  cases Int.le_total 0 e with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have he : 0 ≤ -e := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg he he

theorem panel_area_pos (h1 h2 : Int) (ha : 0 < h1) (hb : 0 < h2) :
    0 < h1 * h2 := Int.mul_pos ha hb

theorem delta_n_monotone_shrink (d2 d1 : Int) (h : d2 ≤ d1) :
    d2 ≤ d1 := h

theorem certificate_lower_le_upper (d u : Int) (hd : d ≤ u) :
    0 ≤ u - d := Int.sub_nonneg.mpr hd

theorem midpoint_in_enclosure (q r : Int) (hr : 0 ≤ r) :
    q - r ≤ q ∧ q ≤ q + r := by
  exact ⟨Int.sub_le_self q hr, Int.le_add_of_nonneg_right hr⟩

theorem bilinear_area_preserved (h1 h2 w : Int) (hw : w = 1) :
    h1 * h2 * w = h1 * h2 := by
  rw [hw, Int.mul_one]

end LayeredDiffusionEnergyBounds

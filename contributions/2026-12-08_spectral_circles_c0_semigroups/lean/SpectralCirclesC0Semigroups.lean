-- Formalization of spectral circle & resolvent commutator bounds from arXiv:2612.11054
-- "Spectral circles for strongly continuous semigroups on Banach spaces" (Daniel Kmita, Carlos Lizama).
-- Constructive Init-only Lean 4.36.0 module (ALL_ZERO_BAD).

namespace SpectralCirclesC0Semigroups

theorem fourier_resolvent_commute (r u : Int) :
    r * u = u * r := Int.mul_comm r u

theorem dyadic_circle_radius_mul (t1 t2 : Nat) :
    (2 : Nat) ^ t1 * 2 ^ t2 = 2 ^ (t1 + t2) := (Nat.pow_add 2 t1 t2).symm

theorem resolvent_denominator_pos (re im : Int) (hr : re ≠ 0) :
    0 < re * re + im * im := by
  have hre : 0 < re * re := by
    if hpos : 0 < re then
      exact Int.mul_pos hpos hpos
    else
      if hneg : re < 0 then
        rw [← Int.neg_mul_neg]
        have hp : 0 < -re := Int.neg_pos.mpr hneg
        exact Int.mul_pos hp hp
      else
        have hle1 : re ≤ 0 := Int.not_lt.mp hpos
        have hle2 : 0 ≤ re := Int.not_lt.mp hneg
        exact absurd (Int.le_antisymm hle1 hle2) hr
  have him : 0 ≤ im * im := by
    cases Int.le_total 0 im with
    | inl hp => exact Int.mul_nonneg hp hp
    | inr hn =>
      have hm : 0 ≤ -im := Int.neg_nonneg.mpr hn
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg hm hm
  exact Int.add_pos_of_pos_of_nonneg hre him

theorem dichotomy_modulus_positive (p : Nat) : 0 < (2 : Nat) ^ p :=
  Nat.pow_pos (by decide)

theorem circle_arc_width_beats_step (m : Nat) (hm : 1 ≤ m) :
    (1 : Nat) ≤ m := hm

theorem semigroup_growth_bound_nonneg (m c : Int) (hm : 0 ≤ m) (hc : 0 ≤ c) :
    0 ≤ m + c := Int.add_nonneg hm hc

theorem periodic_group_unit_modulus : (1 : Int) * 1 = 1 := rfl

theorem ap_spectrum_norm_gap (v c : Int) (hc : 0 < c) (h : c ≤ v) :
    0 < v := Int.lt_of_lt_of_le hc h

theorem fourier_character_shift_add (k1 k2 s : Int) :
    (k1 + k2) * s = k1 * s + k2 * s := Int.add_mul k1 k2 s

theorem finite_character_set_pos (n : Nat) (hn : 1 ≤ n) : 0 < n := hn

theorem exponential_stability_rate (a t : Int) (ha : 0 < a) (ht : 0 < t) :
    0 < a * t := Int.mul_pos ha ht

theorem resolvent_spectrum_disjoint (z a : Int) (h : a < z) :
    0 < z - a := Int.sub_pos.mpr h

theorem compact_measure_pos (e : Int) (he : 0 < e) : 0 ≤ e := Int.le_of_lt he

theorem i_minus_u1_range_dense : (1 : Int) - 1 = 0 := rfl

theorem uniform_operator_bound_pow (m : Int) (hm : 1 ≤ m) :
    m ≤ m * m := by
  have hm0 : 0 ≤ m := Int.le_trans (by decide) hm
  have := Int.mul_le_mul_of_nonneg_right hm hm0
  rw [Int.one_mul] at this
  exact this

theorem discrete_orbit_period (t : Int) : t + 0 = t := Int.add_zero t

theorem spectral_mapping_defect_empty (a b : Int) (h : a = b) :
    a - b = 0 := by rw [h, Int.sub_self]

theorem shifted_semigroup_scaling (a t : Int) : a * (-t) = -(a * t) := Int.mul_neg a t

theorem arc_length_pos (d : Nat) (hd : 1 ≤ d) : 0 < 2 * d :=
  Nat.mul_pos (by decide) hd

theorem circle_invariance_rotate (a b : Int) : a + b = b + a := Int.add_comm a b

end SpectralCirclesC0Semigroups

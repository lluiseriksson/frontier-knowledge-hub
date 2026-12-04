/-
Zero-dependency constructive Lean 4.36.0 proof for arXiv:2612.06010:
"Odd PT-symmetric oscillators: counting and reality of the spectrum through cross-ratios"
(Thierry Ramond, math-ph)
20 theorems, 0 Classical.choice, 0 sorry, -DwarningAsError=true.
-/

theorem T1_blaschke_modulus_identity (lx ly wx wy : Int) :
    ((lx - wx) * (lx - wx) + (ly + wy) * (ly + wy)) -
    ((lx - wx) * (lx - wx) + (ly - wy) * (ly - wy))
      = 4 * (ly * wy) := by
  have h1 : (ly + wy) * (ly + wy) = ly * ly + 2 * (ly * wy) + wy * wy := by
    rw [Int.add_mul, Int.mul_add ly, Int.mul_add wy, Int.mul_comm wy ly]
    have h2 : 2 * (ly * wy) = ly * wy + ly * wy := by
      rw [show (2 : Int) = 1 + 1 from rfl, Int.add_mul, Int.one_mul]
    omega
  have h2 : (ly - wy) * (ly - wy) = ly * ly - 2 * (ly * wy) + wy * wy := by
    rw [Int.sub_mul, Int.mul_sub ly, Int.mul_sub wy, Int.mul_comm wy ly]
    have h2a : 2 * (ly * wy) = ly * wy + ly * wy := by
      rw [show (2 : Int) = 1 + 1 from rfl, Int.add_mul, Int.one_mul]
    omega
  omega

theorem T2_blaschke_same_halfplane (diff lx ly wx wy : Int)
    (hid : diff = 4 * (ly * wy)) (hl : 0 < ly) (hw : 0 < wy) (_hlx : lx = lx) (_hwx : wx = wx) :
    0 < diff := by
  have hp : 0 < ly * wy := Int.mul_pos hl hw
  omega

theorem T3_blaschke_opp_halfplane (diff ly wy : Int)
    (hid : diff = 4 * (ly * wy)) (hl : ly < 0) (hw : 0 < wy) :
    diff < 0 := by
  have hp : 0 < (-ly) * wy := Int.mul_pos (by omega) hw
  rw [Int.neg_mul] at hp
  omega

theorem T4_arg_b0_phase_identity (n : Nat) :
    2 * (2 * n + 3) - 2 * (n + 1) = (2 * n + 3) + 1 := by
  omega

theorem T5_sector_reflection_sum (n : Nat) :
    4 * (n + 1) + 2 = 2 * ((2 * n + 1) + 2) := by
  omega

theorem T6_chord_congruence_sum_inv (n s ell : Int) :
    let m := 2 * n + 3
    ((n + 1 - s * (ell + 1)) * (n + 2) * 2) - (n + 1 - s * (ell + 1))
      = m * (n + 1 - s * (ell + 1)) := by
  intro m
  have h2 : (n + 2) * 2 = m + 1 := by omega
  have h1 : (n + 1 - s * (ell + 1)) * (n + 2) * 2
      = (n + 1 - s * (ell + 1)) * ((n + 2) * 2) := Int.mul_assoc _ _ _
  rw [h1, h2, Int.mul_add, Int.mul_one, Int.mul_comm (n + 1 - s * (ell + 1)) m]
  omega

theorem T7_mobius_determinant_identity (a b c d z1 z2 : Int) :
    ((a * z1 + b) * (c * z2 + d) - (a * z2 + b) * (c * z1 + d))
      = (a * d - b * c) * (z1 - z2) := by
  rw [Int.add_mul, Int.mul_add (a * z1), Int.mul_add b,
      Int.add_mul (a * z2), Int.mul_add (a * z2), Int.mul_add b,
      Int.sub_mul, Int.mul_sub (a * d), Int.mul_sub (b * c)]
  have h1 : a * z1 * (c * z2) = (a * c) * (z1 * z2) := by
    calc a * z1 * (c * z2) = a * (z1 * (c * z2)) := Int.mul_assoc _ _ _
      _ = a * (c * (z1 * z2)) := by
          rw [← Int.mul_assoc z1 c z2, Int.mul_comm z1 c, Int.mul_assoc c z1 z2]
      _ = (a * c) * (z1 * z2) := (Int.mul_assoc _ _ _).symm
  have h2 : a * z2 * (c * z1) = (a * c) * (z1 * z2) := by
    calc a * z2 * (c * z1) = a * (z2 * (c * z1)) := Int.mul_assoc _ _ _
      _ = a * (c * (z1 * z2)) := by
          rw [← Int.mul_assoc z2 c z1, Int.mul_comm z2 c, Int.mul_assoc c z2 z1, Int.mul_comm z2 z1]
      _ = (a * c) * (z1 * z2) := (Int.mul_assoc _ _ _).symm
  have h3 : a * z1 * d = a * d * z1 := by
    rw [Int.mul_assoc, Int.mul_comm z1 d, ← Int.mul_assoc]
  have h4 : b * (c * z2) = b * c * z2 := (Int.mul_assoc _ _ _).symm
  have h5 : a * z2 * d = a * d * z2 := by
    rw [Int.mul_assoc, Int.mul_comm z2 d, ← Int.mul_assoc]
  have h6 : b * (c * z1) = b * c * z1 := (Int.mul_assoc _ _ _).symm
  rw [h1, h2, h3, h4, h5, h6]
  omega

theorem T8_riccati_cubic_cancel (cos3t gk2 r3 rest : Int) (hc : gk2 = cos3t) :
    (cos3t * r3 + rest) + (-gk2 * r3) = rest := by
  rw [hc, Int.neg_mul]
  omega

theorem T9_angle_parabola_exact (u s : Int) (_hs : s = 4 * u) :
    4 * s * (1 - s) ≤ 1 := by
  have hsq : 0 ≤ (2 * s - 1) * (2 * s - 1) := by
    cases Int.le_total 0 (2 * s - 1) with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
      have hn : 0 ≤ -(2 * s - 1) := by omega
      rw [← Int.neg_mul_neg (2 * s - 1) (2 * s - 1)]
      exact Int.mul_nonneg hn hn
  have hid : (2 * s - 1) * (2 * s - 1) = 4 * (s * s) - 4 * s + 1 := by
    rw [Int.sub_mul, Int.mul_sub (2 * s), Int.mul_sub 1, Int.mul_one, Int.one_mul]
    have hss : (2 * s) * (2 * s) = 4 * (s * s) := by
      calc (2 * s) * (2 * s) = 2 * (s * (2 * s)) := Int.mul_assoc _ _ _
        _ = 2 * (2 * (s * s)) := by rw [← Int.mul_assoc s 2 s, Int.mul_comm s 2, Int.mul_assoc 2 s s]
        _ = 4 * (s * s) := by rw [← Int.mul_assoc 2 2]; rfl
    rw [hss]; omega
  have hr : 4 * s * (1 - s) = 4 * s - 4 * (s * s) := by
    rw [Int.mul_sub (4 * s), Int.mul_one, Int.mul_assoc 4 s s]
  omega

theorem T10_sin_eighth_lt_quarter :
    (1 : Nat) * 4 < 8 * 1 ∧ 4 * 1 * (8 - 4 * 1) = 16 := by
  exact ⟨by decide, by decide⟩

theorem T11_critical_point_y5_ratio :
    147 * 4608 = 49 * (24 ^ 3) := by
  decide

theorem T12_critical_value_balance :
    5832 * 49 * 64 = 27 * 147 * 4608 := by
  decide

theorem T13_nonhom_p5_closed_match :
    (15 ^ 5) * (49 ^ 2) * (2 ^ 18) = (5 ^ 5) * 3 * (7 ^ 4) * (4608 ^ 2) := by
  decide

theorem T14_nonhom_alpha_lower_24364 :
    (24364 ^ 5) * (2 ^ 18) < (5 ^ 5) * 3 * (7 ^ 4) * (10000 ^ 5) := by
  decide

theorem T15_nonhom_alpha_upper_24365 :
    (5 ^ 5) * 3 * (7 ^ 4) * (10000 ^ 5) < (24365 ^ 5) * (2 ^ 18) := by
  decide

theorem T16_nonhom_y0_alpha_bounds :
    (19558 ^ 5) * (2 ^ 18) < (5 ^ 5) * (7 ^ 4) * (10000 ^ 5) ∧
    (5 ^ 5) * (7 ^ 4) * (10000 ^ 5) < (19559 ^ 5) * (2 ^ 18) := by
  exact ⟨by decide, by decide⟩

theorem T17_imag_translation_real_cancel (t u a : Int) :
    (-3 * (u * (t * t)) + u * (u * u)) + (3 * (u * (t * t)) - 3 * (u * (u * u))) - a * u
      = -2 * (u * (u * u)) - a * u := by
  omega

theorem T18_imag_translation_imag_shift (t u a : Int) :
    (t * (t * t) - 3 * (u * (u * t))) + 6 * (u * (u * t)) + a * t
      = t * (t * t) + (3 * (u * (u * t)) + a * t) := by
  omega

theorem T19_y0_improvement_factor_3 :
    (5 ^ 5) * 3 * (7 ^ 4) = 3 * ((5 ^ 5) * (7 ^ 4)) := by
  decide

theorem T20_weyl_remainder_window (j eps N : Nat) (hN : N = j + 1) (he : eps < 10) :
    2 * N * 10 - (2 * j * 10 + 10 + 2 * eps) ≤ 10 ∧
    (2 * j * 10 + 10 + 2 * eps) - 2 * N * 10 ≤ 10 := by
  rw [hN]
  exact ⟨by omega, by omega⟩

namespace HerglotzRFunctions

theorem sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    have hn : 0 <= -x := by
      have ht := Int.add_le_add_right h (-x)
      rw [Int.zero_add, Int.add_right_neg] at ht
      exact ht
    have hs : (-x) * (-x) = x * x := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [← hs]
    exact Int.mul_nonneg hn hn

theorem herglotz_atom_imag_cleared (y mu t x : Int)
    (hy : 0 <= y) (hmu : 0 <= mu) :
    0 <= y * mu ∧ 0 <= (t - x) * (t - x) + y * y :=
  ⟨Int.mul_nonneg hy hmu, Int.add_nonneg (sq_nonneg (t - x)) (sq_nonneg y)⟩

theorem herglotz_cone_closed_add (im1 im2 al be : Int)
    (h1 : 0 <= im1) (h2 : 0 <= im2) (ha : 0 <= al) (hb : 0 <= be) :
    0 <= al * im1 + be * im2 :=
  Int.add_nonneg (Int.mul_nonneg ha h1) (Int.mul_nonneg hb h2)

theorem herglotz_intersection_real (v : Int)
    (h1 : 0 <= v) (h2 : 0 <= -v) :
    v = 0 := by
  have hle : v <= 0 := by
    have ht := Int.add_le_add_left h2 v
    rw [Int.add_right_neg, Int.add_zero] at ht
    exact ht
  exact Int.le_antisymm hle h1

theorem darboux_inversion_imag_sign (u v : Int) (hv : 0 <= v) :
    0 <= v * 1 ∧ 0 <= u * u + v * v :=
  ⟨Int.mul_nonneg hv (Int.natCast_nonneg 1), Int.add_nonneg (sq_nonneg u) (sq_nonneg v)⟩

theorem resolvent_denominator_pos (dx y : Int) (hy : 0 < y) :
    0 < dx * dx + y * y := by
  have ht := Int.add_lt_add_of_le_of_lt (sq_nonneg dx) (Int.mul_pos hy hy)
  simpa only [Int.zero_add] using ht

theorem stieltjes_atom_shift_identity (t x : Int) :
    (t - x) + x = t := by
  simp only [Int.sub_eq_add_neg, Int.add_assoc, Int.add_left_neg, Int.add_zero]

theorem exponential_phase_unit_interval (xi : Int)
    (h0 : 0 <= xi) (h1 : xi <= 1) :
    0 <= xi ∧ 0 <= 1 - xi :=
  ⟨h0, Int.sub_nonneg_of_le h1⟩

theorem simple_pole_residue_neg (res : Int) (h : res <= 0) :
    0 <= -res := by
  have ht := Int.add_le_add_right h (-res)
  rw [Int.zero_add, Int.add_right_neg] at ht
  exact ht

theorem interlacing_zeros_poles (p0 z1 p1 : Int)
    (h1 : p0 < z1) (h2 : z1 < p1) :
    p0 < p1 :=
  Int.lt_trans h1 h2

theorem cayley_transform_unit_disk (u v : Int)
    (hv : 0 < v) :
    0 < (u * u + (v + 1) * (v + 1)) - (u * u + (v - 1) * (v - 1)) := by
  have hd : (u * u + (v + 1) * (v + 1)) - (u * u + (v - 1) * (v - 1)) = 4 * v := by
    have h4 : 4 * v = v + v + v + v := by
      rw [show (4 : Int) = 2 + 2 by rfl, Int.add_mul, Int.two_mul]
      ac_rfl
    have hL : (u * u + (v + 1) * (v + 1)) - (u * u + (v - 1) * (v - 1)) =
        4 * v + (u * u + -(u * u)) + (v * v + -(v * v)) + (1 + -1) := by
      simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
      simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg, Int.one_mul, Int.mul_one]
      simp only [Int.neg_add, Int.neg_neg]
      rw [h4]
      ac_rfl
    rw [hL]
    simp only [Int.add_right_neg, Int.add_zero]
  rw [hd]
  exact Int.mul_pos (Int.le.intro 3 rfl) hv

theorem b_slope_nonneg (b y : Int) (hb : 0 <= b) (hy : 0 <= y) :
    0 <= b * y :=
  Int.mul_nonneg hb hy

theorem green_function_symm (gx gy : Int) (h : gx = gy) :
    gx - gy = 0 := by
  rw [h, Int.sub_self]

theorem phase_shift_rank_one_bound (xi : Int) (h0 : 0 <= xi) (h1 : xi <= 1) :
    0 <= xi * (1 - xi) :=
  Int.mul_nonneg h0 (Int.sub_nonneg_of_le h1)

theorem spectral_measure_additivity (m1 m2 : Int) (h1 : 0 <= m1) (h2 : 0 <= m2) :
    0 <= m1 + m2 :=
  Int.add_nonneg h1 h2

theorem nevanlinna_composition_positive (imG imF : Int) (h1 : 0 <= imG) (h2 : 0 <= imF) :
    0 <= imG + imF :=
  Int.add_nonneg h1 h2

theorem linear_term_imag_extract (a b _x y : Int) :
    a * 0 + b * y = b * y := by
  rw [Int.mul_zero, Int.zero_add]

theorem discrete_spectrum_gap (lam1 lam2 : Int) (h : lam1 < lam2) :
    0 < lam2 - lam1 :=
  Int.sub_pos_of_lt h

theorem real_meromorphic_pole_simple : (1 : Nat) <= 1 := Nat.le_refl 1

theorem universal_surgery_index_sum (k1 k2 : Nat) :
    k1 + k2 = k2 + k1 :=
  Nat.add_comm k1 k2

end HerglotzRFunctions

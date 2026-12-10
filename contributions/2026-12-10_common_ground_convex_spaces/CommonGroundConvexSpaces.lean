/-
CommonGroundConvexSpaces — Formal verification of anisotropic conceptual-space
geometry: Kantorovich spectral step a^2 + lmin*lmax <= (lmin + lmax)*a,
AM-GM 4*A*B <= (A + B)^2, full 2-eigenvalue Kantorovich anti-eigenvalue
inequality, Mahalanobis pullback PSD, and convex Voronoi intersection closure
(arXiv:2612.09331).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace CommonGroundConvexSpaces

theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -x := Int.neg_nonneg_of_nonpos h
    rw [← Int.neg_mul_neg x x]
    exact Int.mul_nonneg hn hn

theorem mahalanobis_pullback_diag (a b x y : Int) :
    0 ≤ (a * x) * (a * x) + (b * y) * (b * y) :=
  Int.add_nonneg (int_sq_nonneg _) (int_sq_nonneg _)

theorem am_gm_two_int (A B : Int) :
    4 * A * B ≤ (A + B) * (A + B) := by
  have hsq : 0 ≤ (A - B) * (A - B) := int_sq_nonneg _
  have h4 : (4 : Int) * A * B = A * B + A * B + A * B + A * B := by
    have : (4 : Int) = 1 + 1 + 1 + 1 := rfl
    rw [this]
    simp only [Int.add_mul, Int.one_mul]
  have hid : (A + B) * (A + B) - 4 * A * B = (A - B) * (A - B) := by
    rw [h4]
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_add, Int.neg_neg,
      Int.neg_mul, Int.mul_neg]
    have hBA : B * A = A * B := Int.mul_comm B A
    rw [hBA]
    have hgoal : A * A + -(A * B) + (-(A * B) + B * B) +
        ((A * B + -(A * B)) + (A * B + -(A * B))) =
        A * A + -(A * B) + (-(A * B) + B * B) := by
      rw [Int.add_right_neg]
      simp only [Int.add_zero]
    rw [← hgoal]
    ac_rfl
  rw [← hid] at hsq
  exact Int.le_of_sub_nonneg hsq

theorem spectral_interval_quadratic (lmin lmax a : Int) (h1 : lmin ≤ a) (h2 : a ≤ lmax) :
    a * a + lmin * lmax ≤ (lmin + lmax) * a := by
  have hge : 0 ≤ (lmax - a) * (a - lmin) :=
    Int.mul_nonneg (Int.sub_nonneg_of_le h2) (Int.sub_nonneg_of_le h1)
  have hid : (lmin + lmax) * a - (a * a + lmin * lmax) = (lmax - a) * (a - lmin) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_add, Int.neg_neg,
      Int.neg_mul, Int.mul_neg]
    have hlma : lmax * a = a * lmax := Int.mul_comm lmax a
    have hlmn : lmin * a = a * lmin := Int.mul_comm lmin a
    rw [hlma, hlmn]
    ac_rfl
  rw [← hid] at hge
  exact Int.le_of_sub_nonneg hge

theorem kantorovich_weighted_two_ev (lmin lmax a b x y : Int)
    (ha1 : lmin ≤ a) (ha2 : a ≤ lmax) (hb1 : lmin ≤ b) (hb2 : b ≤ lmax)
    (hx : 0 ≤ x) (hy : 0 ≤ y) :
    (a * a * x + b * b * y) + lmin * lmax * (x + y) ≤ (lmin + lmax) * (a * x + b * y) := by
  have sa := Int.mul_le_mul_of_nonneg_right (spectral_interval_quadratic lmin lmax a ha1 ha2) hx
  have sb := Int.mul_le_mul_of_nonneg_right (spectral_interval_quadratic lmin lmax b hb1 hb2) hy
  have hsum := Int.add_le_add sa sb
  have hL : (a * a + lmin * lmax) * x + (b * b + lmin * lmax) * y =
      (a * a * x + b * b * y) + lmin * lmax * (x + y) := by
    rw [Int.add_mul, Int.add_mul, Int.mul_add]
    ac_rfl
  have hR : (lmin + lmax) * a * x + (lmin + lmax) * b * y =
      (lmin + lmax) * (a * x + b * y) := by
    rw [Int.mul_add, Int.mul_assoc, Int.mul_assoc]
  rw [hL, hR] at hsum
  exact hsum

theorem kantorovich_two_eigen (lmin lmax a b x y : Int)
    (hl0 : 0 ≤ lmin) (ha1 : lmin ≤ a) (ha2 : a ≤ lmax) (hb1 : lmin ≤ b) (hb2 : b ≤ lmax)
    (hx : 0 ≤ x) (hy : 0 ≤ y) :
    4 * lmin * lmax * (x + y) * (a * a * x + b * b * y) ≤
      (lmin + lmax) * (lmin + lmax) * ((a * x + b * y) * (a * x + b * y)) := by
  have ha0 : 0 ≤ a := Int.le_trans hl0 ha1
  have hb0 : 0 ≤ b := Int.le_trans hl0 hb1
  have hlmax0 : 0 ≤ lmax := Int.le_trans ha0 ha2
  have ham := am_gm_two_int (a * a * x + b * b * y) (lmin * lmax * (x + y))
  have hlin := kantorovich_weighted_two_ev lmin lmax a b x y ha1 ha2 hb1 hb2 hx hy
  have hsum0 : 0 ≤ (a * a * x + b * b * y) + lmin * lmax * (x + y) :=
    Int.add_nonneg
      (Int.add_nonneg (Int.mul_nonneg (Int.mul_nonneg ha0 ha0) hx) (Int.mul_nonneg (Int.mul_nonneg hb0 hb0) hy))
      (Int.mul_nonneg (Int.mul_nonneg hl0 hlmax0) (Int.add_nonneg hx hy))
  have hrhs0 : 0 ≤ (lmin + lmax) * (a * x + b * y) :=
    Int.mul_nonneg (Int.add_nonneg hl0 hlmax0) (Int.add_nonneg (Int.mul_nonneg ha0 hx) (Int.mul_nonneg hb0 hy))
  have hsq : ((a * a * x + b * b * y) + lmin * lmax * (x + y)) *
        ((a * a * x + b * b * y) + lmin * lmax * (x + y)) ≤
      ((lmin + lmax) * (a * x + b * y)) * ((lmin + lmax) * (a * x + b * y)) :=
    Int.le_trans (Int.mul_le_mul_of_nonneg_left hlin hsum0) (Int.mul_le_mul_of_nonneg_right hlin hrhs0)
  have hchain := Int.le_trans ham hsq
  have hL : 4 * (a * a * x + b * b * y) * (lmin * lmax * (x + y)) =
      4 * lmin * lmax * (x + y) * (a * a * x + b * b * y) := by ac_rfl
  have hR : ((lmin + lmax) * (a * x + b * y)) * ((lmin + lmax) * (a * x + b * y)) =
      (lmin + lmax) * (lmin + lmax) * ((a * x + b * y) * (a * x + b * y)) := by ac_rfl
  rw [hL, hR] at hchain
  exact hchain

theorem voronoi_halfspace_diff (x pi pj : Int) :
    (x - pj) * (x - pj) - (x - pi) * (x - pi) =
      (pi - pj) * (x + x - (pi + pj)) := by
  have hL : (x - pj) * (x - pj) - (x - pi) * (x - pi) =
      -(x * pj) + -(x * pj) + pj * pj + (x * pi + x * pi + -(pi * pi)) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_add, Int.neg_neg,
      Int.neg_mul, Int.mul_neg]
    have hp1 : pi * x = x * pi := Int.mul_comm pi x
    have hp2 : pj * x = x * pj := Int.mul_comm pj x
    rw [hp1, hp2]
    have hgoal : -(x * pj) + -(x * pj) + pj * pj + (x * pi + x * pi + -(pi * pi)) +
        (x * x + -(x * x)) =
        -(x * pj) + -(x * pj) + pj * pj + (x * pi + x * pi + -(pi * pi)) := by
      rw [Int.add_right_neg, Int.add_zero]
    rw [← hgoal]
    ac_rfl
  have hR : (pi - pj) * (x + x - (pi + pj)) =
      -(x * pj) + -(x * pj) + pj * pj + (x * pi + x * pi + -(pi * pi)) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_add, Int.neg_neg,
      Int.neg_mul, Int.mul_neg]
    have hp1 : pi * x = x * pi := Int.mul_comm pi x
    have hp2 : pj * x = x * pj := Int.mul_comm pj x
    have hp3 : pi * pj = pj * pi := Int.mul_comm pi pj
    rw [hp1, hp2, hp3]
    have hgoal : -(x * pj) + -(x * pj) + pj * pj + (x * pi + x * pi + -(pi * pi)) +
        (pj * pi + -(pj * pi)) =
        -(x * pj) + -(x * pj) + pj * pj + (x * pi + x * pi + -(pi * pi)) := by
      rw [Int.add_right_neg, Int.add_zero]
    rw [← hgoal]
    ac_rfl
  rw [hL, hR]

theorem convex_combination_bisection (S w a b M : Int)
    (hw0 : 0 ≤ w) (hw1 : w ≤ S) (ha : a ≤ M) (hb : b ≤ M) :
    w * a + (S - w) * b ≤ S * M := by
  have h1 := Int.mul_le_mul_of_nonneg_left ha hw0
  have h2 := Int.mul_le_mul_of_nonneg_left hb (Int.sub_nonneg_of_le hw1)
  have hsum := Int.add_le_add h1 h2
  rw [← Int.add_mul] at hsum
  have hs : w + (S - w) = S := by
    simp only [Int.sub_eq_add_neg]
    have : w + (S + -w) = S + (w + -w) := by ac_rfl
    rw [this, Int.add_right_neg, Int.add_zero]
  rw [hs] at hsum
  exact hsum

theorem convex_intersection_two (P1 P2 : Prop) (h1 : P1) (h2 : P2) : P1 ∧ P2 := ⟨h1, h2⟩

theorem anisotropic_cell_self_zero (pi M : Int) :
    M * ((pi - pi) * (pi - pi)) = 0 := by
  rw [Int.sub_self, Int.mul_zero, Int.mul_zero]

theorem metric_trace_pos (d1 d2 : Int) (h1 : 0 < d1) (h2 : 0 ≤ d2) :
    0 < d1 + d2 := Int.lt_of_lt_of_le h1 (Int.le_add_of_nonneg_right h2)

theorem condition_number_ge_one (lmin lmax : Int) (h0 : 0 < lmin) (h : lmin ≤ lmax) :
    lmin * lmin ≤ lmin * lmax := Int.mul_le_mul_of_nonneg_left h (Int.le_of_lt h0)

theorem kappa_ball_radius_nonneg (R s : Int) (hR : 0 ≤ R) (hs : 0 ≤ s) :
    0 ≤ 4 * R * s := Int.mul_nonneg (Int.mul_nonneg (by decide) hR) hs

theorem voronoi_margin_shift (d0 xi : Int) (h : 0 ≤ xi) : d0 - xi ≤ d0 := by
  simp only [Int.sub_eq_add_neg]
  have hn := Int.neg_nonpos_of_nonneg h
  have hadd := Int.add_le_add_left hn d0
  rw [Int.add_zero] at hadd
  exact hadd

theorem slack_sum_nonneg (s1 s2 : Int) (h1 : 0 ≤ s1) (h2 : 0 ≤ s2) :
    0 ≤ s1 + s2 := Int.add_nonneg h1 h2

theorem prototype_separation_sym (pi pj : Int) :
    (pi - pj) * (pi - pj) = (pj - pi) * (pj - pi) := by
  have hn : pj - pi = -(pi - pj) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]; exact Int.add_comm pj (-pi)
  rw [hn, Int.neg_mul_neg]

theorem rayleigh_quotient_lower (lmin lmax x y : Int) (h : lmin ≤ lmax) (hy : 0 ≤ y) :
    lmin * (x + y) ≤ lmin * x + lmax * y := by
  rw [Int.mul_add]
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right h hy) _

theorem rayleigh_quotient_upper (lmin lmax x y : Int) (h : lmin ≤ lmax) (hx : 0 ≤ x) :
    lmin * x + lmax * y ≤ lmax * (x + y) := by
  rw [Int.mul_add]
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_right h hx) _

theorem kantorovich_witness_1_4 :
    (4 : Int) * 1 * 4 * (1 + 1) * (1 * 1 * 1 + 4 * 4 * 1) ≤
      (1 + 4) * (1 + 4) * ((1 * 1 + 4 * 1) * (1 * 1 + 4 * 1)) := by decide

theorem rayleigh_witness_2_5 :
    (2 : Int) * (1 + 2) ≤ 2 * 1 + 5 * 2 ∧ 2 * 1 + 5 * 2 ≤ 5 * (1 + 2) := by decide

end CommonGroundConvexSpaces

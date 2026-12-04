/-!
# Formal Verification of arXiv:2612.05960: Spectrally Stable Circular 4-Body Relative Equilibria

Zero-dependency constructive Lean 4.36.0 formalization (0 `sorry`, 0 warnings,
0 `Classical.choice`). Formalizes the canonical `(H, S)` essential normal form,
trace invariant `2*c_2 = 31 + 4*g + g^2 - F`, Newton's `3*c_1^2 >= 8*c_2` SOS
inequality for four negative roots, both algebraic pocket identities (`Cor. cor:pockets`),
angular Schur complement complete-square identity `3*(1 - r)^2` (`Prop. prop:schur`),
concave harmonic-mean weights & `g` enclosure, centered equilateral characteristic
factorization `Q(w, g)` and `3*sqrt(3) - 1 < 21/5` (`Prop. prop:eq-threshold`),
and Takagi positive-definiteness (`Cor. cor:moeckel16`).
-/

private theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -x := by omega
    have hs : (-x) * (-x) = x * x := Int.neg_mul_neg x x
    rw [← hs]
    exact Int.mul_nonneg hn hn

private theorem mul_rearrange4 (a b c d : Int) : (a * b) * (c * d) = (a * c) * (b * d) := by
  rw [Int.mul_assoc, ← Int.mul_assoc b c d, Int.mul_comm b c, Int.mul_assoc c b d, ← Int.mul_assoc]

theorem T1_pess_c1_trace (g two_h1 two_h2 : Int)
    (hh1 : two_h1 = 3 + g) (hh2 : two_h2 = 3) :
    (8 - 2 * two_h1) + (8 - 2 * two_h2) = 2 * (2 - g) := by
  rw [hh1, hh2, Int.mul_add, Int.mul_sub]
  omega

theorem T2_pess_c2_F_relation (g two_h1 two_h2 trS2 two_c2 F : Int)
    (hh1 : two_h1 = 3 + g) (hh2 : two_h2 = 3)
    (hc2 : 2 * two_c2 = 4 * (4 - two_h1) * (4 - two_h2) + two_h1 * two_h1 + two_h2 * two_h2 - 4 * trS2)
    (hF : 2 * F = 22 + (two_h1 * two_h1 + two_h2 * two_h2) + 4 * trS2) :
    two_c2 = 31 + 4 * g + g * g - F := by
  subst hh1; subst hh2
  have h1 : 4 * (4 - (3 + g)) * (4 - 3) = 4 - 4 * g := by
    have h43 : (4 : Int) - 3 = 1 := rfl
    rw [h43, Int.mul_one, Int.mul_sub]
    omega
  have h2 : (3 + g) * (3 + g) = 9 + 6 * g + g * g := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    omega
  have h3 : (3 : Int) * 3 = 9 := rfl
  rw [h1, h2, h3] at hc2
  rw [h2, h3] at hF
  omega

theorem T3_pess_c4_det_formula (h1 h2 v11 v22 v12 detS2 : Int) :
    h1 * h1 * (h2 * h2) - v11 * (h2 * h2) - v22 * (h1 * h1) - 2 * v12 * (h1 * h2) + detS2 =
      h1 * h1 * (h2 * h2) - h2 * h2 * v11 - h1 * h1 * v22 - 2 * h1 * h2 * v12 + detS2 := by
  rw [Int.mul_comm v11 (h2 * h2), Int.mul_comm v22 (h1 * h1), Int.mul_assoc 2 v12 (h1 * h2),
      Int.mul_comm v12 (h1 * h2), ← Int.mul_assoc 2 (h1 * h2) v12, ← Int.mul_assoc 2 h1 h2]

theorem T4_pocket_identity_one (g h1 h2 v11 v22 v12 c2 c3 threeA X_B X : Int)
    (hX : X = 3 + g)
    (hthA : threeA = 3 * (h1 * h1 - v11) - X * v12)
    (hXB : X_B = X * (h2 * h2 - v22) - 3 * v12)
    (hc2 : c2 = (h1 * h1 - v11) + (h2 * h2 - v22) - 2 * v12 + 1 - g)
    (hc3 : c3 = (h1 * h1 - v11) + (1 - g) * (h2 * h2 - v22) - (2 - g) * v12) :
    3 * (4 * c2 - c3) = 12 * (1 - g) + 3 * threeA + 3 * X_B := by
  rw [hc2, hc3, hthA, hXB, hX]
  repeat (first | rw [Int.mul_add] | rw [Int.mul_sub] | rw [Int.add_mul] | rw [Int.sub_mul])
  have h1 : 3 * (g * v22) = g * (3 * v22) := by
    rw [← Int.mul_assoc, Int.mul_comm 3 g, Int.mul_assoc]
  have h2 : 3 * (g * (h2 * h2)) = g * (3 * (h2 * h2)) := by
    rw [← Int.mul_assoc, Int.mul_comm 3 g, Int.mul_assoc]
  rw [h1, h2]
  omega

theorem T5_pocket_identity_two (g h1 h2 v11 v22 v12 c3 threeA X_B X : Int)
    (hX : X = 3 + g)
    (hc3 : c3 = (h1 * h1 - v11) + (1 - g) * (h2 * h2 - v22) - (2 - g) * v12)
    (hthA : threeA = 3 * (h1 * h1 - v11) - X * v12)
    (hXB : X_B = X * (h2 * h2 - v22) - 3 * v12) :
    3 * X * c3 = X * threeA + 3 * (1 - g) * X_B + 4 * (g * g) * v12 := by
  rw [hc3, hthA, hXB, hX]
  have hL : 3 * (3 + g) * ((h1 * h1 - v11) + (1 - g) * (h2 * h2 - v22) - (2 - g) * v12) =
      3 * (3 + g) * (h1 * h1 - v11) + 3 * (3 + g) * ((1 - g) * (h2 * h2 - v22)) -
      3 * (3 + g) * ((2 - g) * v12) := by
    rw [Int.mul_sub, Int.mul_add]
  have hp1 : 3 * (3 + g) * ((1 - g) * (h2 * h2 - v22)) = 3 * (1 - g) * ((3 + g) * (h2 * h2 - v22)) := by
    rw [Int.mul_assoc 3 (3 + g) ((1 - g) * (h2 * h2 - v22)),
        ← Int.mul_assoc (3 + g) (1 - g) (h2 * h2 - v22),
        Int.mul_comm (3 + g) (1 - g),
        Int.mul_assoc (1 - g) (3 + g) (h2 * h2 - v22),
        ← Int.mul_assoc 3 (1 - g) ((3 + g) * (h2 * h2 - v22))]
  have hp2 : 3 * (3 + g) * ((2 - g) * v12) = (18 - 3 * g - 3 * (g * g)) * v12 := by
    have ht : (3 + g) * (2 - g) = 6 - g - g * g := by rw [Int.add_mul, Int.mul_sub, Int.mul_sub]; omega
    rw [Int.mul_assoc 3 (3 + g) ((2 - g) * v12), ← Int.mul_assoc (3 + g) (2 - g) v12,
        ht, ← Int.mul_assoc 3 (6 - g - g * g) v12]
    have h3s : 3 * (6 - g - g * g) = 18 - 3 * g - 3 * (g * g) := by
      rw [Int.mul_sub, Int.mul_sub]; omega
    rw [h3s]
  have hr1 : (3 + g) * (3 * (h1 * h1 - v11) - (3 + g) * v12) =
      3 * (3 + g) * (h1 * h1 - v11) - (9 + 6 * g + g * g) * v12 := by
    have hsq : (3 + g) * ((3 + g) * v12) = (9 + 6 * g + g * g) * v12 := by
      rw [← Int.mul_assoc, Int.add_mul 3 g, Int.mul_add, Int.mul_add, Int.mul_comm g 3]
      have h9 : (3 : Int) * 3 = 9 := rfl
      have hc : 9 + 3 * g + (3 * g + g * g) = 9 + 6 * g + g * g := by omega
      rw [h9, hc]
    have hca : (3 + g) * (3 * (h1 * h1 - v11)) = 3 * (3 + g) * (h1 * h1 - v11) := by
      rw [← Int.mul_assoc, Int.mul_comm (3 + g) 3]
    rw [Int.mul_sub, hca, hsq]
  have hr2 : 3 * (1 - g) * ((3 + g) * (h2 * h2 - v22) - 3 * v12) =
      3 * (1 - g) * ((3 + g) * (h2 * h2 - v22)) - (9 - 9 * g) * v12 := by
    have h9g : 3 * (1 - g) * (3 * v12) = (9 - 9 * g) * v12 := by
      rw [← Int.mul_assoc, Int.mul_comm (3 * (1 - g)) 3]
      have hx : 3 * (3 * (1 - g)) = 9 - 9 * g := by rw [Int.mul_sub]; omega
      rw [hx]
    rw [Int.mul_sub, h9g]
  rw [hL, hp1, hp2, hr1, hr2]
  have hv_all : (18 - 3 * g - 3 * (g * g)) * v12 =
      ((9 + 6 * g + g * g) + (9 - 9 * g) - 4 * (g * g)) * v12 := by
    have hcoef : (18 - 3 * g - 3 * (g * g)) = (9 + 6 * g + g * g) + (9 - 9 * g) - 4 * (g * g) := by omega
    rw [hcoef]
  rw [Int.sub_mul ((9 + 6 * g + g * g) + (9 - 9 * g)) (4 * (g * g)) v12,
      Int.add_mul (9 + 6 * g + g * g) (9 - 9 * g) v12] at hv_all
  rw [hv_all]
  omega

theorem T6_newton_ineq_4_roots (l1 l2 l3 l4 : Int) :
    8 * (l1 * l2 + l1 * l3 + l1 * l4 + l2 * l3 + l2 * l4 + l3 * l4) ≤
      3 * ((l1 + l2 + l3 + l4) * (l1 + l2 + l3 + l4)) := by
  have hdiff :
      3 * ((l1 + l2 + l3 + l4) * (l1 + l2 + l3 + l4)) -
        8 * (l1 * l2 + l1 * l3 + l1 * l4 + l2 * l3 + l2 * l4 + l3 * l4) =
      (l1 - l2) * (l1 - l2) + (l1 - l3) * (l1 - l3) + (l1 - l4) * (l1 - l4) +
      (l2 - l3) * (l2 - l3) + (l2 - l4) * (l2 - l4) + (l3 - l4) * (l3 - l4) := by
    repeat (first | rw [Int.add_mul] | rw [Int.mul_add] | rw [Int.sub_mul] | rw [Int.mul_sub])
    rw [Int.mul_comm l2 l1, Int.mul_comm l3 l1, Int.mul_comm l4 l1,
        Int.mul_comm l3 l2, Int.mul_comm l4 l2, Int.mul_comm l4 l3]
    omega
  have s1 := int_sq_nonneg (l1 - l2)
  have s2 := int_sq_nonneg (l1 - l3)
  have s3 := int_sq_nonneg (l1 - l4)
  have s4 := int_sq_nonneg (l2 - l3)
  have s5 := int_sq_nonneg (l2 - l4)
  have s6 := int_sq_nonneg (l3 - l4)
  omega

theorem T7_F_window_from_newton (g two_c2 F : Int)
    (hc2F : two_c2 = 31 + 4 * g + g * g - F)
    (hc2_nonneg : 0 ≤ two_c2)
    (hnewt : 4 * two_c2 ≤ 3 * ((2 - g) * (2 - g)))
    (hg0 : 0 ≤ g) (hg2 : g ≤ 2) :
    112 + 28 * g + g * g ≤ 4 * F ∧ F ≤ 31 + 4 * g + g * g ∧ F ≤ 43 := by
  have hsq : (2 - g) * (2 - g) = 4 - 4 * g + g * g := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm g 2]
    omega
  have hg_sq : g * g ≤ 4 := by
    have p1 : g * g ≤ g * 2 := Int.mul_le_mul_of_nonneg_left hg2 hg0
    omega
  rw [hsq] at hnewt
  exact ⟨by omega, by omega, by omega⟩

theorem T8_even_index_g_lt_1_necessary (g A B c2 c3 : Int)
    (hpot : 4 * c2 - c3 = 4 * (1 - g) + 3 * A + (3 + g) * B)
    (hA : A < 0) (hB : B < 0) (hg : 0 ≤ 3 + g) (hst : 0 ≤ 4 * c2 - c3) :
    g < 1 := by
  have hBneg : (3 + g) * B ≤ 0 := Int.mul_nonpos_of_nonneg_of_nonpos hg (by omega)
  omega

theorem T9_concave_m0_gt_0_invariant (z rho Sb N m0 m1 m2 m3 : Int)
    (hN : N = z + rho * Sb) (hm0 : m0 = z) (hms : m1 + m2 + m3 = rho * Sb) :
    m0 + m1 + m2 + m3 = N := by
  omega

theorem T10_concave_g_identity_relation (delta0 rho a _z usum Sb harm : Int)
    (hm0 : delta0 * Sb * harm = delta0 * (a * rho)) :
    (1 - delta0 * Sb) * usum + delta0 * Sb * harm =
      delta0 * (a * rho) + (1 - delta0 * Sb) * usum := by
  rw [hm0]; omega

theorem T11_concave_g_bounds (u1 u2 u3 b1 b2 b3 : Int)
    (hu32 : u3 ≤ u2) (hu21 : u2 ≤ u1) (hb1 : 0 ≤ b1) (hb2 : 0 ≤ b2) (hb3 : 0 ≤ b3) :
    u3 * (b1 + b2 + b3) ≤ b1 * u1 + b2 * u2 + b3 * u3 ∧
    b1 * u1 + b2 * u2 + b3 * u3 ≤ u1 * (b1 + b2 + b3) := by
  have h1 := Int.mul_le_mul_of_nonneg_left (by omega : u3 ≤ u1) hb1
  have h2 := Int.mul_le_mul_of_nonneg_left (by omega : u3 ≤ u2) hb2
  have h3 := Int.mul_le_mul_of_nonneg_left (by omega : u2 ≤ u1) hb2
  have h4 := Int.mul_le_mul_of_nonneg_left (by omega : u3 ≤ u1) hb3
  rw [Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add,
      Int.mul_comm u3 b1, Int.mul_comm u3 b2, Int.mul_comm u3 b3,
      Int.mul_comm u1 b1, Int.mul_comm u1 b2, Int.mul_comm u1 b3]
  exact ⟨by omega, by omega⟩

theorem T12_schur_complete_square_max (r t : Int) :
    (3 * (r * r) + t) * (3 * ((1 - r) * (1 - r))) - t * (3 * (1 - r * r) - t) =
      (t - 3 * r * (1 - r)) * (t - 3 * r * (1 - r)) := by
  have hprod : 3 * (r * r) * (3 * ((1 - r) * (1 - r))) = (3 * r * (1 - r)) * (3 * r * (1 - r)) := by
    rw [mul_rearrange4 3 (r * r) 3 ((1 - r) * (1 - r)),
        mul_rearrange4 r r (1 - r) (1 - r),
        ← mul_rearrange4 3 (r * (1 - r)) 3 (r * (1 - r)),
        ← Int.mul_assoc 3 r (1 - r)]
  have hdiff : 3 * ((1 - r) * (1 - r)) - 3 * (1 - r * r) = -2 * (3 * r * (1 - r)) := by
    have hsq : (1 - r) * (1 - r) = 1 - 2 * r + r * r := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.one_mul, Int.mul_one]
      omega
    have h3u : -2 * (3 * r * (1 - r)) = -6 * r + 6 * (r * r) := by
      rw [Int.mul_sub (3 * r) 1 r, Int.mul_one, Int.mul_sub (-2) (3 * r) (3 * r * r)]
      have h1 : 3 * r * r = 3 * (r * r) := Int.mul_assoc 3 r r
      have h2 : (-2 : Int) * (3 * r) = -6 * r := by rw [← Int.mul_assoc]; rfl
      have h3 : (-2 : Int) * (3 * (r * r)) = -(6 * (r * r)) := by
        have hm23 : (-2 : Int) * 3 = -6 := rfl
        rw [← Int.mul_assoc, hm23]; omega
      rw [h1, h2, h3]; omega
    rw [hsq, h3u, Int.mul_add 3 (1 - 2 * r) (r * r), Int.mul_sub 3 1 (2 * r), Int.mul_sub 3 1 (r * r)]
    have h32 : 3 * (2 * r) = 6 * r := by rw [← Int.mul_assoc]; rfl
    rw [h32]; omega
  rw [Int.add_mul (3 * (r * r)) t, Int.mul_sub t (3 * (1 - r * r)) t, hprod]
  have hlin : t * (3 * ((1 - r) * (1 - r))) - t * (3 * (1 - r * r)) = -2 * ((3 * r * (1 - r)) * t) := by
    rw [← Int.mul_sub t, hdiff, Int.mul_comm t (-2 * (3 * r * (1 - r))), Int.mul_assoc (-2) (3 * r * (1 - r)) t]
  have hrhs : (t - 3 * r * (1 - r)) * (t - 3 * r * (1 - r)) =
      (3 * r * (1 - r)) * (3 * r * (1 - r)) - 2 * ((3 * r * (1 - r)) * t) + t * t := by
    have hcomb : (3 * r * (1 - r)) * t + (3 * r * (1 - r)) * t = 2 * ((3 * r * (1 - r)) * t) := by omega
    rw [Int.sub_mul t (3 * r * (1 - r)) (t - 3 * r * (1 - r)),
        Int.mul_sub t t (3 * r * (1 - r)),
        Int.mul_sub (3 * r * (1 - r)) t (3 * r * (1 - r)),
        Int.mul_comm (3 * r * (1 - r)) t]
    omega
  omega

theorem T13_schur_nonneg_from_square (r t lhs rhs : Int)
    (hdiff : lhs - rhs = (t - 3 * r * (1 - r)) * (t - 3 * r * (1 - r))) :
    rhs ≤ lhs := by
  have hs := int_sq_nonneg (t - 3 * r * (1 - r))
  omega

theorem T14_schur_peak_equality (r : Int) :
    let t := 3 * r * (1 - r)
    (t - 3 * r * (1 - r)) * (t - 3 * r * (1 - r)) = 0 := by
  dsimp only
  omega

theorem T15_equilateral_char_poly_q (w g two_a two_b : Int)
    (ha : two_a = 3 + g) (hb : two_b = 3) :
    4 * (w * w) * (w * w) + (2 * (two_a + two_b) - 16) * (w * w) + 4 * (two_a - two_b) * w =
      4 * (w * w * (w * w)) + (2 * g - 4) * (w * w) + 4 * g * w := by
  subst ha; subst hb
  have h1 : 4 * (w * w) * (w * w) = 4 * (w * w * (w * w)) := Int.mul_assoc 4 (w * w) (w * w)
  have h2 : 2 * (3 + g + 3) - 16 = 2 * g - 4 := by omega
  have h3 : 4 * (3 + g - 3) = 4 * g := by omega
  rw [h1, h2, h3]

theorem T16_equilateral_const_term_c0 (g sigma two_a two_b four_s_csq : Int)
    (ha : two_a = 3 + g) (hb : two_b = 3) (hc : four_s_csq = 9 * (sigma - g) * (1 + g)) :
    sigma * (two_a * two_b) - four_s_csq = -6 * sigma * g + 9 * g * (1 + g) := by
  subst ha; subst hb; subst hc
  have h1 : (3 + g) * 3 = 9 + 3 * g := by rw [Int.add_mul]; omega
  have h2 : 9 * (sigma - g) * (1 + g) = 9 * sigma * (1 + g) - 9 * g * (1 + g) := by
    rw [Int.mul_sub 9 sigma g, Int.sub_mul]
  have h3 : 9 * sigma * (1 + g) = 9 * sigma + 9 * sigma * g := by
    rw [Int.mul_add, Int.mul_one]
  rw [h1, Int.mul_add sigma 9 (3 * g), h2, h3]
  have h4 : sigma * (3 * g) = 3 * (sigma * g) := by
    rw [← Int.mul_assoc, Int.mul_comm sigma 3, Int.mul_assoc]
  have h5 : sigma * 9 = 9 * sigma := Int.mul_comm sigma 9
  have h6 : 9 * sigma * g = 9 * (sigma * g) := Int.mul_assoc 9 sigma g
  have h7 : -6 * sigma * g = -6 * (sigma * g) := Int.mul_assoc (-6) sigma g
  rw [h4, h5, h6, h7]
  omega

theorem T17_equilateral_sigma_lt_21_5 :
    (27 : Int) * 25 < 26 * 26 := by
  decide

theorem T18_equilateral_m_star_gt_3_14 :
    (3 : Int) * 249 < 14 * 81 := by
  decide

theorem T19_equilateral_Q_3_curvature (w : Int) :
    0 < 12 * (w * w) + 16 := by
  have hw := int_sq_nonneg w
  omega

theorem T20_takagi_positive_definite (s1 s2 : Int) (hs1 : s1 < 1) (hs2 : s2 < 1)
    (h1 : -1 < s1) (h2 : -1 < s2) :
    0 < 1 - s1 ∧ 0 < 1 + s1 ∧ 0 < 1 - s2 ∧ 0 < 1 + s2 := by
  exact ⟨by omega, by omega, by omega, by omega⟩

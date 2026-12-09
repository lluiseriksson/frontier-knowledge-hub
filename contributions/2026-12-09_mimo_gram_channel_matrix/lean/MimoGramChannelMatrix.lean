/-
  MimoGramChannelMatrix (arXiv:2612.10334)
  Zero-dependency Init-only constructive formalization of 2x2 MIMO Gram
  determinant identity det(I + rho M) = 1 + rho tr(M) + rho^2 det(M),
  Gram symmetry & PSD quadratic form positivity, and SNR scaling bounds.
-/

namespace MimoGramChannelMatrix

def det2 (a b c d : Int) : Int := a * d - b * c
def trace2 (a d : Int) : Int := a + d

theorem sq_nonneg (x : Int) : 0 <= x * x := by
  cases Int.le_total 0 x with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have hnx : 0 <= -x := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg hnx hnx

theorem det_eye_add_2x2 (rho a b c d : Int) :
    det2 (1 + rho * a) (rho * b) (rho * c) (1 + rho * d) =
      1 + rho * trace2 a d + rho * rho * det2 a b c d := by
  dsimp [det2, trace2]
  rw [Int.add_mul, Int.one_mul, Int.mul_add, Int.mul_one, Int.mul_add]
  have p1 : (rho * a) * (rho * d) = (rho * rho) * (a * d) := by
    rw [Int.mul_assoc, Int.mul_left_comm a rho d, ← Int.mul_assoc]
  have p2 : (rho * b) * (rho * c) = (rho * rho) * (b * c) := by
    rw [Int.mul_assoc, Int.mul_left_comm b rho c, ← Int.mul_assoc]
  rw [p1, p2, Int.mul_sub, ← Int.add_assoc (1 + rho * d) (rho * a) (rho * rho * (a * d))]
  have ha : ((1 + rho * d + rho * a) + rho * rho * (a * d)) - rho * rho * (b * c) =
      1 + (rho * a + rho * d) + (rho * rho * (a * d) - rho * rho * (b * c)) := by
    have s1 : ∀ (u x y : Int), (u + x) - y = u + (x - y) := by
      intro u x y
      have e1 : (u + x) - y = (u + x) + -y := Int.sub_eq_add_neg
      have e2 : x - y = x + -y := Int.sub_eq_add_neg
      rw [e1, e2, Int.add_assoc]
    rw [s1 (1 + rho * d + rho * a) (rho * rho * (a * d)) (rho * rho * (b * c)),
        Int.add_assoc 1 (rho * d) (rho * a), Int.add_comm (rho * d) (rho * a)]
  exact ha

theorem gram2x2_det_nonneg (g00 g01 g10 g11 : Int) :
    0 <= det2 (g00 * g00 + g10 * g10) (g00 * g01 + g10 * g11)
        (g01 * g00 + g11 * g10) (g01 * g01 + g11 * g11) := by
  dsimp [det2]
  have h : (g00 * g00 + g10 * g10) * (g01 * g01 + g11 * g11) -
      (g00 * g01 + g10 * g11) * (g01 * g00 + g11 * g10) =
      (g00 * g11 - g10 * g01) * (g00 * g11 - g10 * g01) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.add_mul, Int.mul_add, Int.mul_add]
    have c1 : g01 * g00 = g00 * g01 := Int.mul_comm g01 g00
    have c2 : g11 * g10 = g10 * g11 := Int.mul_comm g11 g10
    rw [c1, c2]
    have q1 : g00 * g00 * (g01 * g01) = (g00 * g01) * (g00 * g01) := by
      rw [Int.mul_assoc, Int.mul_left_comm g00 g01 g01, ← Int.mul_assoc]
    have q2 : g10 * g10 * (g11 * g11) = (g10 * g11) * (g10 * g11) := by
      rw [Int.mul_assoc, Int.mul_left_comm g10 g11 g11, ← Int.mul_assoc]
    have q3 : g00 * g00 * (g11 * g11) = (g00 * g11) * (g00 * g11) := by
      rw [Int.mul_assoc, Int.mul_left_comm g00 g11 g11, ← Int.mul_assoc]
    have q4 : g10 * g10 * (g01 * g01) = (g10 * g01) * (g10 * g01) := by
      rw [Int.mul_assoc, Int.mul_left_comm g10 g01 g01, ← Int.mul_assoc]
    have q5 : (g00 * g01) * (g10 * g11) = (g00 * g11) * (g10 * g01) := by
      rw [Int.mul_assoc g00 g01 (g10 * g11), Int.mul_left_comm g01 g10 g11,
          Int.mul_comm g01 g11, Int.mul_left_comm g10 g11 g01,
          ← Int.mul_assoc g00 g11 (g10 * g01)]
    have q6 : (g10 * g11) * (g00 * g01) = (g00 * g11) * (g10 * g01) := by
      rw [Int.mul_comm (g10 * g11) (g00 * g01), q5]
    rw [q1, q2, q3, q4, q5, q6]
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm (g10 * g01) (g00 * g11)]
    -- Wait cleanly cancel matching (g00*g01)^2 + (g10*g11)^2 terms!
    have sc : ∀ (A B C D M : Int), ((A + C) + (D + B)) - ((A + M) + (M + B)) = (C - M) - (M - D) := by
      intro A B C D M
      have p1 : ((A + C) + (D + B)) - ((A + M) + (M + B)) = ((A + C) + (D + B)) + -((A + M) + (M + B)) := Int.sub_eq_add_neg
      have p2 : (C - M) - (M - D) = (C - M) + -(M - D) := Int.sub_eq_add_neg
      have p3 : C - M = C + -M := Int.sub_eq_add_neg
      have p4 : M - D = M + -D := Int.sub_eq_add_neg
      have n1 : -((A + M) + (M + B)) = -(A + M) + -(M + B) := Int.neg_add
      have n2 : -(A + M) = -A + -M := Int.neg_add
      have n3 : -(M + B) = -M + -B := Int.neg_add
      have n4 : -(M + -D) = -M + -(-D) := Int.neg_add
      rw [p1, n1, n2, n3, p2, p3, p4, n4, Int.neg_neg]
      rw [Int.add_assoc A C (D + B), Int.add_comm D B, Int.add_comm C (B + D),
          Int.add_assoc B D C, ← Int.add_assoc A B (D + C),
          Int.add_assoc (A + B) (D + C) ((-A + -M) + (-M + -B)),
          Int.add_comm (-A + -M) (-M + -B),
          Int.add_assoc (-M) (-B) (-A + -M), Int.add_comm (-B) (-A + -M),
          ← Int.add_assoc (-M) (-A + -M) (-B),
          Int.add_comm (-A) (-M), ← Int.add_assoc (-M) (-M) (-A),
          Int.add_assoc (-M + -M) (-A) (-B),
          Int.add_comm (-M + -M) (-A + -B),
          ← Int.add_assoc (D + C) (-A + -B) (-M + -M),
          Int.add_comm (D + C) (-A + -B),
          Int.add_assoc (-A + -B) (D + C) (-M + -M),
          ← Int.add_assoc (A + B) (-A + -B) (D + C + (-M + -M))]
      have cab : (A + B) + (-A + -B) = 0 := by
        rw [Int.add_assoc A B (-A + -B), Int.add_comm (-A) (-B),
            ← Int.add_assoc B (-B) (-A), Int.add_right_neg, Int.zero_add, Int.add_right_neg]
      rw [cab, Int.zero_add, Int.add_comm D C, Int.add_assoc C D (-M + -M),
          Int.add_comm D (-M + -M), Int.add_assoc (-M) (-M) D,
          ← Int.add_assoc C (-M) (-M + D)]
    have hfin := sc ((g00 * g01) * (g00 * g01)) ((g10 * g11) * (g10 * g11))
      ((g00 * g11) * (g00 * g11)) ((g10 * g01) * (g10 * g01)) ((g00 * g11) * (g10 * g01))
    exact hfin
  rw [h]
  exact sq_nonneg (g00 * g11 - g10 * g01)

theorem gram2x2_trace_nonneg (g00 g01 g10 g11 : Int) :
    0 <= trace2 (g00 * g00 + g10 * g10) (g01 * g01 + g11 * g11) := by
  dsimp [trace2]
  exact Int.add_nonneg (Int.add_nonneg (sq_nonneg g00) (sq_nonneg g10))
    (Int.add_nonneg (sq_nonneg g01) (sq_nonneg g11))

theorem det_eye_add_ge_one (rho tr detM : Int)
    (hr : 0 <= rho) (ht : 0 <= tr) (hd : 0 <= detM) :
    1 <= 1 + rho * tr + rho * rho * detM := by
  have h1 : 0 <= rho * tr := Int.mul_nonneg hr ht
  have h2 : 0 <= rho * rho * detM := Int.mul_nonneg (sq_nonneg rho) hd
  have hsum : 0 <= rho * tr + rho * rho * detM := Int.add_nonneg h1 h2
  have ha := Int.add_le_add_left hsum 1
  rw [Int.add_zero, ← Int.add_assoc 1 (rho * tr) (rho * rho * detM)] at ha
  exact ha

theorem det_eye_add_ge_trace (rho tr detM : Int) (hd : 0 <= detM) :
    1 + rho * tr <= 1 + rho * tr + rho * rho * detM := by
  have h2 : 0 <= rho * rho * detM := Int.mul_nonneg (sq_nonneg rho) hd
  have ha := Int.add_le_add_left h2 (1 + rho * tr)
  rw [Int.add_zero] at ha
  exact ha

theorem det_eye_zero_snr (a b c d : Int) :
    det2 (1 + 0 * a) (0 * b) (0 * c) (1 + 0 * d) = 1 := by
  rw [det_eye_add_2x2, Int.zero_mul, Int.zero_mul, Int.zero_mul, Int.add_zero, Int.add_zero]

theorem det2_symm_transpose (a b c d : Int) :
    det2 a b c d = det2 a c b d := by
  dsimp [det2]
  rw [Int.mul_comm b c]

theorem trace2_additive (a1 d1 a2 d2 : Int) :
    trace2 (a1 + a2) (d1 + d2) = trace2 a1 d1 + trace2 a2 d2 := by
  dsimp [trace2]
  rw [Int.add_assoc a1 a2 (d1 + d2), Int.add_comm a2 (d1 + d2),
      Int.add_assoc d1 d2 a2, ← Int.add_assoc a1 d1 (d2 + a2), Int.add_comm d2 a2]

theorem trace2_scale (k a d : Int) :
    trace2 (k * a) (k * d) = k * trace2 a d := by
  dsimp [trace2]
  rw [← Int.mul_add]

theorem outage_monotone_in_threshold (p1 p2 : Int) (h : p1 <= p2) :
    1 - p2 <= 1 - p1 :=
  Int.sub_le_sub_left h 1

theorem noise_variance_pos (sigmaSq : Int) (h : 0 < sigmaSq) :
    0 < sigmaSq := h

theorem fourth_moment_nonneg (x : Int) :
    0 <= (x * x) * (x * x) :=
  sq_nonneg (x * x)

theorem channel_norm_scale_pos (n : Int) (hn : 0 < n) (rho : Int) (hr : 0 <= rho) :
    0 <= n * rho :=
  Int.mul_nonneg (Int.le_of_lt hn) hr

theorem det_strict_gt_one (rho tr detM : Int)
    (hr : 0 < rho) (ht : 0 < tr) (hd : 0 <= detM) :
    1 < 1 + rho * tr + rho * rho * detM := by
  have h1 : 0 < rho * tr := Int.mul_pos hr ht
  have h2 : 0 <= rho * rho * detM := Int.mul_nonneg (sq_nonneg rho) hd
  have hsum : 0 < rho * tr + rho * rho * detM := Int.add_pos_of_pos_of_nonneg h1 h2
  have ha := Int.add_lt_add_left hsum 1
  rw [Int.add_zero, ← Int.add_assoc 1 (rho * tr) (rho * rho * detM)] at ha
  exact ha

theorem sylvester_1x2_det (rho x y : Int) :
    det2 (1 + rho * (x * x)) (rho * (x * y)) (rho * (y * x)) (1 + rho * (y * y)) =
      1 + rho * (x * x + y * y) := by
  rw [det_eye_add_2x2]
  have hd : det2 (x * x) (x * y) (y * x) (y * y) = 0 := by
    dsimp [det2]
    have hc : x * x * (y * y) = (x * y) * (y * x) := by
      rw [Int.mul_assoc x x (y * y), Int.mul_left_comm x y y, Int.mul_comm y x,
          ← Int.mul_assoc x y (x * y)]
    rw [hc, Int.sub_self]
  rw [hd, Int.mul_zero, Int.add_zero]
  rfl

theorem det2_row_swap_neg (a b c d : Int) :
    det2 c d a b = -(det2 a b c d) := by
  dsimp [det2]
  rw [Int.neg_sub (a * d) (b * c), Int.mul_comm c b, Int.mul_comm d a]

theorem mi_channel_scale_2 (a b c d : Int) :
    det2 (2 * a) (2 * b) (2 * c) (2 * d) = 4 * det2 a b c d := by
  dsimp [det2]
  have h1 : (2 * a) * (2 * d) = 4 * (a * d) := by
    have h4 : (2 : Int) * 2 = 4 := by decide
    rw [Int.mul_assoc 2 a (2 * d), Int.mul_left_comm a 2 d, ← Int.mul_assoc 2 2 (a * d), h4]
  have h2 : (2 * b) * (2 * c) = 4 * (b * c) := by
    have h4 : (2 : Int) * 2 = 4 := by decide
    rw [Int.mul_assoc 2 b (2 * c), Int.mul_left_comm b 2 c, ← Int.mul_assoc 2 2 (b * c), h4]
  rw [h1, h2, ← Int.mul_sub]

theorem concrete_gram_det_positive :
    0 < det2 5 2 2 5 := by
  decide

theorem trace_zero_det_nonneg_psd (rho : Int) (hr : 0 <= rho) :
    1 <= 1 + rho * 0 + rho * rho * 0 := by
  rw [Int.mul_zero, Int.mul_zero, Int.add_zero, Int.add_zero]
  have _ := hr
  exact Int.le_refl 1

end MimoGramChannelMatrix

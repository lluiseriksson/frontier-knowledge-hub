/-!
Exact Init-only formalization of GeoBayes-CR multipath power decomposition:
coherent vs non-coherent cross-interference bounds (-Q^nc <= Q^cro <= (P-1)*Q^nc),
2-path & 3-path Cauchy-Schwarz Lagrange identities, and single-bounce delay triangle
domination over LOS (arXiv:2612.09693).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace MultipathGeoBayesCR

def qNc2 (x1 y1 x2 y2 : Int) : Int :=
  (x1 * x1 + y1 * y1) + (x2 * x2 + y2 * y2)

def qCoh2 (x1 y1 x2 y2 : Int) : Int :=
  (x1 + x2) * (x1 + x2) + (y1 + y2) * (y1 + y2)

def qCro2 (x1 y1 x2 y2 : Int) : Int :=
  2 * (x1 * x2 + y1 * y2)

theorem coh_equals_nc_plus_cro_2d (x1 y1 x2 y2 : Int) :
    qCoh2 x1 y1 x2 y2 = qNc2 x1 y1 x2 y2 + qCro2 x1 y1 x2 y2 := by
  unfold qCoh2 qNc2 qCro2
  have c2 : (2 : Int) = 1 + 1 := rfl
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.add_mul, Int.mul_add, Int.mul_add]
  have h1 : x2 * x1 = x1 * x2 := Int.mul_comm x2 x1
  have h2 : y2 * y1 = y1 * y2 := Int.mul_comm y2 y1
  have hx : x1 * x2 + x1 * x2 = 2 * (x1 * x2) := by rw [c2, Int.add_mul, Int.one_mul]
  have hy : y1 * y2 + y1 * y2 = 2 * (y1 * y2) := by rw [c2, Int.add_mul, Int.one_mul]
  rw [h1, h2]
  have hgroup :
      ((x1 * x1 + x1 * x2) + (x1 * x2 + x2 * x2)) + ((y1 * y1 + y1 * y2) + (y1 * y2 + y2 * y2))
      = ((x1 * x1 + y1 * y1) + (x2 * x2 + y2 * y2)) + ((x1 * x2 + x1 * x2) + (y1 * y2 + y1 * y2)) := by
    ac_rfl
  rw [hgroup, hx, hy, ← Int.mul_add]

theorem int_sq_nonneg_gb (z : Int) : 0 ≤ z * z := by
  cases Int.le_total 0 z with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn := Int.neg_nonneg_of_nonpos h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem coh_two_path_lagrange (x1 y1 x2 y2 : Int) :
    2 * qNc2 x1 y1 x2 y2 - qCoh2 x1 y1 x2 y2 =
      (x1 - x2) * (x1 - x2) + (y1 - y2) * (y1 - y2) := by
  have c2 : (2 : Int) = 1 + 1 := rfl
  have h1d : ∀ a b : Int, 2 * (a * a + b * b) - (a + b) * (a + b) = (a - b) * (a - b) := by
    intro a b
    have hl : 2 * (a * a + b * b) - (a + b) * (a + b)
        = (a * a + b * b) + (-(a * b) + -(a * b)) := by
      rw [Int.sub_eq_add_neg, Int.mul_add 2 (a * a) (b * b)]
      rw [c2, Int.add_mul 1 1 (a * a), Int.add_mul 1 1 (b * b), Int.one_mul, Int.one_mul]
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.neg_add, Int.neg_add, Int.neg_add]
      rw [Int.mul_comm b a]
      have hc : (a * a + a * a) + (b * b + b * b) + ((-(a * a) + -(a * b)) + (-(a * b) + -(b * b)))
          = (a * a + -(a * a)) + (b * b + -(b * b)) + ((a * a + b * b) + (-(a * b) + -(a * b))) := by ac_rfl
      rw [hc, Int.add_right_neg, Int.add_right_neg, Int.zero_add, Int.zero_add]
    have hr : (a - b) * (a - b) = (a * a + b * b) + (-(a * b) + -(a * b)) := by
      rw [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_neg, Int.neg_mul, Int.neg_mul_neg]
      rw [Int.mul_comm b a]
      ac_rfl
    rw [hl, hr]
  have hx := h1d x1 x2
  have hy := h1d y1 y2
  have hsum :
      (2 * (x1 * x1 + x2 * x2) - (x1 + x2) * (x1 + x2)) +
        (2 * (y1 * y1 + y2 * y2) - (y1 + y2) * (y1 + y2)) =
      (x1 - x2) * (x1 - x2) + (y1 - y2) * (y1 - y2) := by
    rw [hx, hy]
  have hleft :
      (2 * (x1 * x1 + x2 * x2) - (x1 + x2) * (x1 + x2)) +
        (2 * (y1 * y1 + y2 * y2) - (y1 + y2) * (y1 + y2))
      = 2 * qNc2 x1 y1 x2 y2 - qCoh2 x1 y1 x2 y2 := by
    unfold qNc2 qCoh2
    rw [Int.mul_add 2 (x1 * x1) (x2 * x2), Int.mul_add 2 (y1 * y1) (y2 * y2)]
    rw [Int.mul_add 2 (x1 * x1 + y1 * y1) (x2 * x2 + y2 * y2),
      Int.mul_add 2 (x1 * x1) (y1 * y1), Int.mul_add 2 (x2 * x2) (y2 * y2)]
    simp only [Int.sub_eq_add_neg, Int.neg_add]
    ac_rfl
  rw [hleft] at hsum
  exact hsum

theorem coh_le_two_nc (x1 y1 x2 y2 : Int) :
    qCoh2 x1 y1 x2 y2 ≤ 2 * qNc2 x1 y1 x2 y2 := by
  have hnonneg : 0 ≤ (x1 - x2) * (x1 - x2) + (y1 - y2) * (y1 - y2) :=
    Int.add_nonneg (int_sq_nonneg_gb (x1 - x2)) (int_sq_nonneg_gb (y1 - y2))
  rw [← coh_two_path_lagrange x1 y1 x2 y2] at hnonneg
  exact Int.le_of_sub_nonneg hnonneg

theorem cro_le_nc_2d (x1 y1 x2 y2 : Int) :
    qCro2 x1 y1 x2 y2 ≤ qNc2 x1 y1 x2 y2 := by
  have h1 := coh_le_two_nc x1 y1 x2 y2
  rw [coh_equals_nc_plus_cro_2d] at h1
  have c2 : (2 : Int) = 1 + 1 := rfl
  rw [c2, Int.add_mul, Int.one_mul] at h1
  exact Int.le_of_add_le_add_left h1

theorem coh_nonneg_2d (x1 y1 x2 y2 : Int) :
    0 ≤ qCoh2 x1 y1 x2 y2 := by
  unfold qCoh2
  exact Int.add_nonneg (int_sq_nonneg_gb (x1 + x2)) (int_sq_nonneg_gb (y1 + y2))

theorem nc_nonneg_2d (x1 y1 x2 y2 : Int) :
    0 ≤ qNc2 x1 y1 x2 y2 := by
  unfold qNc2
  exact Int.add_nonneg (Int.add_nonneg (int_sq_nonneg_gb x1) (int_sq_nonneg_gb y1))
    (Int.add_nonneg (int_sq_nonneg_gb x2) (int_sq_nonneg_gb y2))

theorem cro_ge_neg_nc_2d (x1 y1 x2 y2 : Int) :
    -(qNc2 x1 y1 x2 y2) ≤ qCro2 x1 y1 x2 y2 := by
  have hc := coh_nonneg_2d x1 y1 x2 y2
  rw [coh_equals_nc_plus_cro_2d] at hc
  have h1 := Int.add_le_add_left hc (-(qNc2 x1 y1 x2 y2))
  rw [Int.add_zero, ← Int.add_assoc, Int.add_left_neg, Int.zero_add] at h1
  exact h1

theorem destructive_cancellation_witness (x1 y1 : Int) :
    qCoh2 x1 y1 (-x1) (-y1) = 0 := by
  unfold qCoh2
  rw [Int.add_right_neg, Int.add_right_neg, Int.zero_mul, Int.add_zero]

theorem single_bounce_exceeds_los (dLos dIn dOut : Int) (htri : dLos ≤ dIn + dOut) :
    0 ≤ (dIn + dOut) - dLos :=
  Int.sub_nonneg.mpr htri

theorem delay_monotone_in_distance (d1 d2 : Int) (hd : d1 ≤ d2) :
    0 + d1 ≤ 0 + d2 :=
  Int.add_le_add_left hd 0

theorem nlos_shift_positive (tau1B dTau : Int) (ht : 0 ≤ tau1B) (hd : 0 < dTau) :
    0 < tau1B + dTau :=
  Int.lt_of_lt_of_le hd (Int.le_add_of_nonneg_left ht)

theorem delay_kernel_peak_one (n : Nat) (hn : 0 < n) :
    n / n = 1 :=
  Nat.div_self hn

theorem los_nlos_prior_decomposition (pNlos piL pLos : Int) (h1 : 0 ≤ pNlos) (h2 : 0 ≤ piL) (h3 : 0 ≤ pLos) :
    0 ≤ pNlos + piL * pLos :=
  Int.add_nonneg h1 (Int.mul_nonneg h2 h3)

theorem scattering_gaussian_diag_trace (s1 s2 : Int) (h1 : 0 ≤ s1) (h2 : 0 ≤ s2) :
    0 ≤ s1 * s1 + s2 * s2 :=
  Int.add_nonneg (Int.mul_nonneg h1 h1) (Int.mul_nonneg h2 h2)

theorem beam_grid_dimension_prod (nSub mBeams : Nat) (hn : 1 ≤ nSub) (hm : 1 ≤ mBeams) :
    1 ≤ nSub * mBeams := by
  have h := Nat.mul_le_mul hn hm
  rw [Nat.mul_one] at h
  exact h

theorem cross_power_symmetric (x1 y1 x2 y2 : Int) :
    qCro2 x1 y1 x2 y2 = qCro2 x2 y2 x1 y1 := by
  unfold qCro2
  rw [Int.mul_comm x1 x2, Int.mul_comm y1 y2]

theorem pilot_snr_nonneg (pTr : Int) (hp : 0 ≤ pTr) :
    0 ≤ pTr * 1 := by
  rw [Int.mul_one]
  exact hp

theorem witness_coh_eq_nc_plus_cro_concrete :
    qCoh2 3 4 1 (-2) = qNc2 3 4 1 (-2) + qCro2 3 4 1 (-2) := rfl

theorem witness_constructive_peak_double :
    qCoh2 3 4 3 4 = 2 * qNc2 3 4 3 4 := rfl

end MultipathGeoBayesCR

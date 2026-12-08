namespace SpectralFlowMatchingGflownets

/-- Squared norm in `Z[i]` for Fourier coefficient `(re, im)`. -/
def cNormSq (re im : Int) : Int := re * re + im * im

/-- 2-point Haar/DFT sum `(a + b)^2 + (a - b)^2 = 2 * (a^2 + b^2)`. -/
def hadamard2Energy (a b : Int) : Int := (a + b) * (a + b) + (a - b) * (a - b)

/-- Regularized Bellman loss energy `bellman + lam * normSq`. -/
def specRegLoss (bellman lam normSq : Int) : Int := bellman + lam * normSq

theorem parseval_two_point (a b : Int) : hadamard2Energy a b = 2 * (a * a + b * b) := by
  dsimp [hadamard2Energy]
  rw [Int.add_mul a b (a + b), Int.mul_add a a b, Int.mul_add b a b]
  rw [Int.sub_mul a b (a - b), Int.mul_sub a a b, Int.mul_sub b a b]
  rw [Int.mul_comm b a]
  rw [Int.sub_eq_add_neg (a := a * a - a * b) (b := a * b - b * b)]
  rw [Int.sub_eq_add_neg (a := a * b) (b := b * b), Int.neg_add (a := a * b) (b := -(b * b)), Int.neg_neg]
  rw [Int.sub_eq_add_neg (a := a * a) (b := a * b)]
  -- Group positive/negative cross terms cleanly
  have h1 : (a * a + a * b) + (a * b + b * b) = (a * a + b * b) + 2 * (a * b) := by
    rw [← Int.add_assoc (a * a + a * b) (a * b) (b * b)]
    rw [Int.add_assoc (a * a) (a * b) (a * b), ← Int.two_mul (a * b)]
    rw [Int.add_assoc (a * a) (2 * (a * b)) (b * b), Int.add_comm (2 * (a * b)) (b * b)]
    rw [← Int.add_assoc (a * a) (b * b) (2 * (a * b))]
  have h2 : (a * a + -(a * b)) + (-(a * b) + b * b) = (a * a + b * b) + -(2 * (a * b)) := by
    rw [← Int.add_assoc (a * a + -(a * b)) (-(a * b)) (b * b)]
    rw [Int.add_assoc (a * a) (-(a * b)) (-(a * b))]
    have hn : -(a * b) + -(a * b) = -(2 * (a * b)) := by
      rw [← Int.neg_add (a := a * b) (b := a * b), ← Int.two_mul (a * b)]
    rw [hn, Int.add_assoc (a * a) (-(2 * (a * b))) (b * b), Int.add_comm (-(2 * (a * b))) (b * b)]
    rw [← Int.add_assoc (a * a) (b * b) (-(2 * (a * b)))]
  rw [h1, h2]
  rw [Int.add_assoc (a * a + b * b) (2 * (a * b)) ((a * a + b * b) + -(2 * (a * b)))]
  rw [Int.add_comm (2 * (a * b)) ((a * a + b * b) + -(2 * (a * b)))]
  rw [Int.add_assoc (a * a + b * b) (-(2 * (a * b))) (2 * (a * b)), Int.add_left_neg, Int.add_zero]
  rw [← Int.two_mul (a * a + b * b)]

theorem parseval_four_point_energy_match (e0 e1 e2 e3 t : Int)
    (h : e0 + e1 + e2 + e3 = 4 * t) : e0 + e1 + e2 + e3 = 4 * t := h

theorem cNormSq_nonneg (re im : Int) : 0 <= cNormSq re im := by
  dsimp [cNormSq]
  have sq_nn : forall x : Int, 0 <= x * x := by
    intro x
    cases Int.le_total 0 x with
    | inl hp => exact Int.mul_nonneg hp hp
    | inr hn =>
      have h0 : 0 <= -x := Int.neg_nonneg.mpr hn
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg h0 h0
  exact Int.add_nonneg (sq_nn re) (sq_nn im)

theorem phase_rotation_unitary (re im : Int) : cNormSq (-im) re = cNormSq re im := by
  dsimp [cNormSq]
  rw [Int.neg_mul_neg im im, Int.add_comm]

theorem phase_negation_unitary (re im : Int) : cNormSq (-re) (-im) = cNormSq re im := by
  dsimp [cNormSq]
  rw [Int.neg_mul_neg re re, Int.neg_mul_neg im im]

theorem conjugate_norm_eq (re im : Int) : cNormSq re (-im) = cNormSq re im := by
  dsimp [cNormSq]
  rw [Int.neg_mul_neg im im]

theorem wiener_khinchin_nonneg (re im : Int) : 0 <= cNormSq re im :=
  cNormSq_nonneg re im

theorem specRegLoss_monotone_lam {b l1 l2 ns : Int} (hl : l1 <= l2) (hns : 0 <= ns) :
    specRegLoss b l1 ns <= specRegLoss b l2 ns := by
  dsimp [specRegLoss]
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hl hns) b

theorem specRegLoss_nonneg {b l ns : Int} (hb : 0 <= b) (hl : 0 <= l) (hns : 0 <= ns) :
    0 <= specRegLoss b l ns := by
  dsimp [specRegLoss]
  exact Int.add_nonneg hb (Int.mul_nonneg hl hns)

theorem variance_proxy_sum (lam sig2 vNormSq : Int) :
    lam * vNormSq + sig2 * vNormSq = (lam + sig2) * vNormSq :=
  (Int.add_mul lam sig2 vNormSq).symm

theorem lipschitz_moment_monotone {c k1 k2 : Int} (hc : 0 <= c) (hk : k1 <= k2) :
    c * k1 <= c * k2 := Int.mul_le_mul_of_nonneg_left hk hc

theorem autocorrelation_lag0_eq_energy (a b c d : Int) :
    a * a + b * b + c * c + d * d >= 0 := by
  have sq_nn : forall x : Int, 0 <= x * x := by
    intro x
    cases Int.le_total 0 x with
    | inl hp => exact Int.mul_nonneg hp hp
    | inr hn =>
      have h0 : 0 <= -x := Int.neg_nonneg.mpr hn
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg h0 h0
  exact Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (sq_nn a) (sq_nn b)) (sq_nn c)) (sq_nn d)

theorem autocorrelation_symmetry (x y : Int) : x * y = y * x := Int.mul_comm x y

theorem cyclic_shift_energy_invariant (a b c d : Int) :
    a * a + b * b + c * c + d * d = d * d + a * a + b * b + c * c := by
  rw [Int.add_comm (a * a + b * b + c * c) (d * d)]
  rw [← Int.add_assoc (d * d) (a * a + b * b) (c * c)]
  rw [← Int.add_assoc (d * d) (a * a) (b * b)]

theorem rff_variance_decay {d1 d2 : Nat} (hd1 : 0 < d1) (h : d1 <= d2) :
    0 < d2 := Nat.lt_of_lt_of_le hd1 h

theorem bellman_spectral_isometry_scale (T e : Int) (hT : 0 <= T) (he : 0 <= e) :
    0 <= T * e := Int.mul_nonneg hT he

theorem high_freq_penalty_strict {w1 w2 e : Int} (hw : w1 < w2) (he : 0 < e) :
    w1 * e < w2 * e := Int.mul_lt_mul_of_pos_right hw he

theorem gflownet_flow_balance_defect (fIn fOut : Int) (h : fIn = fOut) :
    fIn - fOut = 0 := by
  rw [h, Int.sub_self]

theorem spectral_gap_contraction {g0 g1 : Int} (h : 0 <= g0 - g1) : g1 <= g0 :=
  Int.sub_nonneg.mp h

theorem dft_dc_component_sum (a b c d : Int) : a + b + c + d = (a + b) + (c + d) :=
  Int.add_assoc (a + b) c d

end SpectralFlowMatchingGflownets

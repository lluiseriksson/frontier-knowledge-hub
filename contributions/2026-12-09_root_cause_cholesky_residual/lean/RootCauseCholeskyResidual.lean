/-
  arXiv:2612.10815 — Causal Triangular Cholesky Equi-Residual Screening Invariance
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace RootCauseCholeskyResidual

def childMean (b10 mu0 delta1 : Int) : Int := b10 * mu0 + delta1

def screenRes (mu1 b10 mu0 : Int) : Int := mu1 - b10 * mu0

def resEnergy2 (x0 x1 : Int) : Int := x0 * x0 + x1 * x1

def grandMean2 (b20 mu0 b21 mu1 delta2 : Int) : Int := b20 * mu0 + b21 * mu1 + delta2

theorem rc_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl hx => exact Int.mul_nonneg hx hx
  | Or.inr hx =>
    have hnx : 0 <= -x := Int.neg_nonneg_of_nonpos hx
    have hmul := Int.mul_nonneg hnx hnx
    rw [Int.neg_mul_neg] at hmul
    exact hmul

theorem screenRes_exact_peel (b10 mu0 delta1 : Int) :
    screenRes (childMean b10 mu0 delta1) b10 mu0 = delta1 := by
  unfold screenRes childMean
  rw [Int.add_comm (b10 * mu0) delta1, @Int.sub_eq_add_neg (delta1 + b10 * mu0) (b10 * mu0)]
  rw [Int.add_assoc delta1 (b10 * mu0) (-(b10 * mu0)), Int.add_right_neg, Int.add_zero]

theorem screenRes_zero_nonroot (b10 mu0 : Int) :
    screenRes (childMean b10 mu0 0) b10 mu0 = 0 := screenRes_exact_peel b10 mu0 0

theorem screenRes_zero_edge (mu1 mu0 : Int) : screenRes mu1 0 mu0 = mu1 := by
  unfold screenRes
  rw [Int.zero_mul, Int.sub_zero]

theorem screenRes_zero_parent (mu1 b10 : Int) : screenRes mu1 b10 0 = mu1 := by
  unfold screenRes
  rw [Int.mul_zero, Int.sub_zero]

theorem screenRes_mono_mu1 {a1 a2 b10 mu0 : Int} (h : a1 <= a2) :
    screenRes a1 b10 mu0 <= screenRes a2 b10 mu0 := Int.sub_le_sub_right h (b10 * mu0)

theorem screenRes_scale (k mu1 b10 mu0 : Int) :
    screenRes (k * mu1) b10 (k * mu0) = k * screenRes mu1 b10 mu0 := by
  unfold screenRes
  rw [<- Int.mul_assoc b10 k mu0, Int.mul_comm b10 k, Int.mul_assoc k b10 mu0]
  rw [<- Int.mul_sub k mu1 (b10 * mu0)]

theorem childMean_mono_delta {b10 mu0 d1 d2 : Int} (h : d1 <= d2) :
    childMean b10 mu0 d1 <= childMean b10 mu0 d2 := Int.add_le_add_left h (b10 * mu0)

theorem childMean_mono_parent {b10 u1 u2 d1 : Int} (hb : 0 <= b10) (hu : u1 <= u2) :
    childMean b10 u1 d1 <= childMean b10 u2 d1 :=
  Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hu hb) d1

theorem childMean_zero_delta_nonneg {b10 mu0 : Int} (hb : 0 <= b10) (hm : 0 <= mu0) :
    0 <= childMean b10 mu0 0 := by
  unfold childMean
  rw [Int.add_zero]
  exact Int.mul_nonneg hb hm

theorem grandMean2_peel (b20 mu0 b21 mu1 delta2 : Int) :
    grandMean2 b20 mu0 b21 mu1 delta2 - (b20 * mu0 + b21 * mu1) = delta2 := by
  unfold grandMean2
  rw [Int.add_comm (b20 * mu0 + b21 * mu1) delta2]
  rw [@Int.sub_eq_add_neg (delta2 + (b20 * mu0 + b21 * mu1)) (b20 * mu0 + b21 * mu1)]
  rw [Int.add_assoc delta2 (b20 * mu0 + b21 * mu1) (-(b20 * mu0 + b21 * mu1))]
  rw [Int.add_right_neg, Int.add_zero]

theorem grandMean2_nonroot_peel (b20 mu0 b21 mu1 : Int) :
    grandMean2 b20 mu0 b21 mu1 0 - (b20 * mu0 + b21 * mu1) = 0 :=
  grandMean2_peel b20 mu0 b21 mu1 0

theorem resEnergy2_nonneg (x0 x1 : Int) : 0 <= resEnergy2 x0 x1 :=
  Int.add_nonneg (rc_sq_nonneg x0) (rc_sq_nonneg x1)

theorem resEnergy2_zero : resEnergy2 0 0 = 0 := rfl

theorem resEnergy2_comm (x0 x1 : Int) : resEnergy2 x0 x1 = resEnergy2 x1 x0 :=
  Int.add_comm (x0 * x0) (x1 * x1)

theorem resEnergy2_even (x0 x1 : Int) : resEnergy2 (-x0) (-x1) = resEnergy2 x0 x1 := by
  unfold resEnergy2
  rw [Int.neg_mul_neg, Int.neg_mul_neg]

theorem resEnergy2_ge_root0 (x0 x1 : Int) : x0 * x0 <= resEnergy2 x0 x1 := by
  unfold resEnergy2
  have h := Int.add_le_add_left (rc_sq_nonneg x1) (x0 * x0)
  rw [Int.add_zero] at h
  exact h

theorem resEnergy2_ge_root1 (x0 x1 : Int) : x1 * x1 <= resEnergy2 x0 x1 := by
  unfold resEnergy2
  have h := Int.add_le_add_right (rc_sq_nonneg x0) (x1 * x1)
  rw [Int.zero_add] at h
  exact h

theorem resEnergy2_scale (k x0 x1 : Int) :
    resEnergy2 (k * x0) (k * x1) = k * k * resEnergy2 x0 x1 := by
  unfold resEnergy2
  have hf : forall u : Int, (k * u) * (k * u) = k * k * (u * u) := by
    intro u
    rw [Int.mul_assoc k u (k * u), Int.mul_comm u (k * u), Int.mul_assoc k u u, <- Int.mul_assoc k k (u * u)]
  rw [hf x0, hf x1, <- Int.mul_add (k * k) (x0 * x0) (x1 * x1)]

theorem resEnergy2_peeled_zero_child (b10 mu0 delta1 : Int) :
    resEnergy2 mu0 (screenRes (childMean b10 mu0 delta1) b10 mu0) = resEnergy2 mu0 delta1 := by
  rw [screenRes_exact_peel]

end RootCauseCholeskyResidual

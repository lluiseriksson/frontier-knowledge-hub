/-
  arXiv:2612.10835 — VORTEX DPD Linear-Gain Residual Pythagoras & Norm Contraction
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace VortexDpdProjection

def normSq2 (u1 u2 : Int) : Int := u1 * u1 + u2 * u2

def dpdErr2 (y1 y2 x1 x2 g : Int) : Int := (y1 - g * x1) * (y1 - g * x1) + (y2 - g * x2) * (y2 - g * x2)

def dot2 (a1 a2 b1 b2 : Int) : Int := a1 * b1 + a2 * b2

def gainDiffSq (g gHat xx : Int) : Int := (g - gHat) * (g - gHat) * xx

theorem vdpd_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl hx => exact Int.mul_nonneg hx hx
  | Or.inr hx =>
    have hnx : 0 <= -x := Int.neg_nonneg_of_nonpos hx
    have hmul := Int.mul_nonneg hnx hnx
    rw [Int.neg_mul_neg] at hmul
    exact hmul

theorem normSq2_nonneg (u1 u2 : Int) : 0 <= normSq2 u1 u2 :=
  Int.add_nonneg (vdpd_sq_nonneg u1) (vdpd_sq_nonneg u2)

theorem normSq2_zero : normSq2 0 0 = 0 := rfl

theorem normSq2_symm (u1 u2 : Int) : normSq2 u1 u2 = normSq2 u2 u1 :=
  Int.add_comm (u1 * u1) (u2 * u2)

theorem normSq2_even (u1 u2 : Int) : normSq2 (-u1) (-u2) = normSq2 u1 u2 := by
  unfold normSq2
  rw [Int.neg_mul_neg, Int.neg_mul_neg]

theorem normSq2_scale (k u1 u2 : Int) : normSq2 (k * u1) (k * u2) = k * k * normSq2 u1 u2 := by
  unfold normSq2
  have hf : forall x : Int, (k * x) * (k * x) = k * k * (x * x) := by
    intro x
    rw [Int.mul_assoc k x (k * x), Int.mul_comm x (k * x), Int.mul_assoc k x x, <- Int.mul_assoc k k (x * x)]
  rw [hf u1, hf u2, <- Int.mul_add (k * k) (u1 * u1) (u2 * u2)]

theorem dpdErr2_nonneg (y1 y2 x1 x2 g : Int) : 0 <= dpdErr2 y1 y2 x1 x2 g :=
  normSq2_nonneg (y1 - g * x1) (y2 - g * x2)

theorem dpdErr2_exact_gain (x1 x2 g : Int) : dpdErr2 (g * x1) (g * x2) x1 x2 g = 0 := by
  unfold dpdErr2
  rw [Int.sub_self, Int.sub_self, Int.mul_zero, Int.add_zero]

theorem dpdErr2_zero_gain (y1 y2 x1 x2 : Int) :
    dpdErr2 y1 y2 x1 x2 0 = normSq2 y1 y2 := by
  unfold dpdErr2 normSq2
  rw [Int.zero_mul, Int.zero_mul, Int.sub_zero, Int.sub_zero]

theorem dpdErr2_zero_input (y1 y2 g : Int) : dpdErr2 y1 y2 0 0 g = normSq2 y1 y2 := by
  unfold dpdErr2 normSq2
  rw [Int.mul_zero, Int.sub_zero, Int.sub_zero]

theorem dpdErr2_scale_vec (k y1 y2 x1 x2 g : Int) :
    dpdErr2 (k * y1) (k * y2) x1 x2 (k * g) = k * k * dpdErr2 y1 y2 x1 x2 g := by
  unfold dpdErr2
  have hs : forall y x : Int, k * y - (k * g) * x = k * (y - g * x) := by
    intro y x
    rw [Int.mul_assoc k g x, <- Int.mul_sub k y (g * x)]
  rw [hs y1 x1, hs y2 x2]
  exact normSq2_scale k (y1 - g * x1) (y2 - g * x2)

theorem dpdErr2_scale_x (k y1 y2 x1 x2 g : Int) :
    dpdErr2 y1 y2 (k * x1) (k * x2) g = dpdErr2 y1 y2 x1 x2 (g * k) := by
  unfold dpdErr2
  rw [Int.mul_assoc g k x1, Int.mul_assoc g k x2]

theorem dot2_comm (a1 a2 b1 b2 : Int) : dot2 a1 a2 b1 b2 = dot2 b1 b2 a1 a2 := by
  unfold dot2
  rw [Int.mul_comm a1 b1, Int.mul_comm a2 b2]

theorem dot2_self_eq_normSq (u1 u2 : Int) : dot2 u1 u2 u1 u2 = normSq2 u1 u2 := rfl

theorem dot2_zero_left (b1 b2 : Int) : dot2 0 0 b1 b2 = 0 := by
  unfold dot2
  rw [Int.zero_mul, Int.zero_mul, Int.add_zero]

theorem dot2_neg_left (a1 a2 b1 b2 : Int) : dot2 (-a1) (-a2) b1 b2 = -dot2 a1 a2 b1 b2 := by
  unfold dot2
  rw [Int.neg_mul, Int.neg_mul, <- @Int.neg_add (a1 * b1) (a2 * b2)]

theorem gainDiffSq_nonneg {g gHat xx : Int} (hxx : 0 <= xx) : 0 <= gainDiffSq g gHat xx :=
  Int.mul_nonneg (vdpd_sq_nonneg (g - gHat)) hxx

theorem gainDiffSq_zero_opt (gHat xx : Int) : gainDiffSq gHat gHat xx = 0 := by
  unfold gainDiffSq
  rw [Int.sub_self, Int.mul_zero, Int.zero_mul]

theorem gainDiffSq_symm (g gHat xx : Int) : gainDiffSq g gHat xx = gainDiffSq gHat g xx := by
  unfold gainDiffSq
  have hn : g - gHat = -(gHat - g) := by
    rw [@Int.sub_eq_add_neg g gHat, @Int.sub_eq_add_neg gHat g, @Int.neg_add gHat (-g), Int.neg_neg, Int.add_comm (-gHat) g]
  rw [hn, Int.neg_mul_neg]

theorem gainDiffSq_mono_xx {g gHat x1 x2 : Int} (hx : x1 <= x2) :
    gainDiffSq g gHat x1 <= gainDiffSq g gHat x2 :=
  Int.mul_le_mul_of_nonneg_left hx (vdpd_sq_nonneg (g - gHat))

end VortexDpdProjection

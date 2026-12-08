/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11411
  Marks, Gavassino, Soloviev, Sperhake & Staelens — Finite-Temperature Boson Stars
  (20 theorems, Init-only).
-/

namespace FiniteTempBosonStarEulerLagrange

def quarticV2 (m2 lam rho : Int) : Int := 2 * m2 * rho + lam * (rho * rho)

def bosonT00 (kin v : Int) : Int := kin + v

def bosonT11 (kin v : Int) : Int := kin - v

theorem bs_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem quarticV2_zero (m2 lam : Int) : quarticV2 m2 lam 0 = 0 := by
  unfold quarticV2
  rw [Int.mul_zero, Int.mul_zero, Int.mul_zero, Int.add_zero]

theorem quarticV2_nonneg {m2 lam rho : Int} (hm : 0 <= m2) (hl : 0 <= lam) (hr : 0 <= rho) :
    0 <= quarticV2 m2 lam rho :=
  Int.add_nonneg (Int.mul_nonneg (Int.mul_nonneg (by decide) hm) hr)
    (Int.mul_nonneg hl (bs_sq_nonneg rho))

theorem quarticV2_mono_rho {m2 lam r1 r2 : Int}
    (hm : 0 <= m2) (hl : 0 <= lam) (h1 : 0 <= r1) (hr : r1 <= r2) :
    quarticV2 m2 lam r1 <= quarticV2 m2 lam r2 := by
  unfold quarticV2
  have ha := Int.mul_le_mul_of_nonneg_left hr (Int.mul_nonneg (by decide : (0 : Int) <= 2) hm)
  have hs : r1 * r1 <= r2 * r2 :=
    Int.le_trans (Int.mul_le_mul_of_nonneg_left hr h1) (Int.mul_le_mul_of_nonneg_right hr (Int.le_trans h1 hr))
  exact Int.add_le_add ha (Int.mul_le_mul_of_nonneg_left hs hl)

theorem quarticV2_mono_lam {m2 l1 l2 rho : Int} (h : l1 <= l2) :
    quarticV2 m2 l1 rho <= quarticV2 m2 l2 rho :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right h (bs_sq_nonneg rho)) _

theorem quarticV2_mono_m2 {a b lam rho : Int} (h : a <= b) (hr : 0 <= rho) :
    quarticV2 a lam rho <= quarticV2 b lam rho :=
  Int.add_le_add_right (Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul_of_nonneg_left h (by decide : (0 : Int) <= 2)) hr) _

theorem bosonT00_nonneg {kin v : Int} (hk : 0 <= kin) (hv : 0 <= v) :
    0 <= bosonT00 kin v := Int.add_nonneg hk hv

theorem bosonT00_ge_kin {kin v : Int} (hv : 0 <= v) : kin <= bosonT00 kin v := by
  unfold bosonT00
  have ha := Int.add_le_add_left hv kin
  rw [Int.add_zero] at ha
  exact ha

theorem bosonT11_le_T00 {kin v : Int} (hv : 0 <= v) :
    bosonT11 kin v <= bosonT00 kin v := by
  unfold bosonT11 bosonT00
  rw [@Int.sub_eq_add_neg kin v]
  exact Int.add_le_add_left (Int.le_trans (Int.neg_nonpos_of_nonneg hv) hv) kin

theorem energy_minus_press_eq_2v (kin v : Int) :
    bosonT00 kin v - bosonT11 kin v = 2 * v := by
  unfold bosonT00 bosonT11
  rw [@Int.sub_eq_add_neg kin v, @Int.sub_eq_add_neg (kin + v) (kin + -v), @Int.neg_add kin (-v), Int.neg_neg]
  rw [Int.add_assoc kin v (-kin + v), Int.add_comm v (-kin + v), Int.add_assoc (-kin) v v]
  rw [<- Int.add_assoc kin (-kin) (v + v), Int.add_right_neg, Int.zero_add, <- Int.two_mul v]

theorem energy_plus_press_eq_2kin (kin v : Int) :
    bosonT00 kin v + bosonT11 kin v = 2 * kin := by
  unfold bosonT00 bosonT11
  rw [@Int.sub_eq_add_neg kin v, Int.add_assoc kin v (kin + -v), Int.add_comm v (kin + -v)]
  rw [Int.add_assoc kin (-v) v, Int.add_left_neg, Int.add_zero, <- Int.two_mul kin]

theorem euler_free_limit (m2 rho : Int) : quarticV2 m2 0 rho = 2 * m2 * rho := by
  unfold quarticV2
  rw [Int.zero_mul, Int.add_zero]

theorem symmetric_stress_comm (t01 t10 : Int) (h : t01 = t10) : t10 = t01 := h.symm

theorem linear_coercive_v2 {sig lam : Int} (hl : 0 <= lam) : 0 <= lam * (sig * sig) :=
  Int.mul_nonneg hl (bs_sq_nonneg sig)

theorem bosonT00_mono_kin {k1 k2 v : Int} (h : k1 <= k2) :
    bosonT00 k1 v <= bosonT00 k2 v := Int.add_le_add_right h v

theorem bosonT00_mono_v {kin v1 v2 : Int} (h : v1 <= v2) :
    bosonT00 kin v1 <= bosonT00 kin v2 := Int.add_le_add_left h kin

theorem bosonT11_anti_v {kin v1 v2 : Int} (h : v1 <= v2) :
    bosonT11 kin v2 <= bosonT11 kin v1 := Int.sub_le_sub_left h kin

theorem quarticV2_sample : quarticV2 3 2 2 = 20 := rfl

theorem bosonT00_sample : bosonT00 5 7 = 12 := rfl

theorem bosonT11_sample : bosonT11 10 3 = 7 := rfl

end FiniteTempBosonStarEulerLagrange

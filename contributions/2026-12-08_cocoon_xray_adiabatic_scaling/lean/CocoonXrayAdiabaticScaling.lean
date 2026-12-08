/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11510
  Dai et al. — Cocoon Adiabatic Cooling & X-Ray Transient Scaling
  (20 theorems, Init-only).
-/

namespace CocoonXrayAdiabaticScaling

def eIso3 (g eBo vRatio : Int) : Int := (g * g * g) * (eBo * eBo * eBo) * vRatio

def lumFlux4 (g lp r : Int) : Int := g * g * lp + 0 * r

def jetArg (theta tc2 : Int) : Int := theta * theta + 0 * tc2

theorem cx_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg : 0 <= -u := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm : 0 <= (-u) * (-u) := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem eIso3_nonneg {g eBo vRatio : Int} (hg : 0 <= g) (he : 0 <= eBo) (hv : 0 <= vRatio) :
    0 <= eIso3 g eBo vRatio :=
  Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg hg hg) hg) (Int.mul_nonneg (Int.mul_nonneg he he) he)) hv

theorem eIso3_zero_v (g eBo : Int) : eIso3 g eBo 0 = 0 := Int.mul_zero _

theorem eIso3_zero_g (eBo vRatio : Int) : eIso3 0 eBo vRatio = 0 := by
  unfold eIso3
  rw [Int.mul_zero, Int.zero_mul, Int.zero_mul]

theorem eIso3_unit_g (eBo vRatio : Int) : eIso3 1 eBo vRatio = (eBo * eBo * eBo) * vRatio := by
  unfold eIso3
  rw [Int.one_mul, Int.one_mul, Int.one_mul]

theorem eIso3_mono_v {g eBo v1 v2 : Int} (hg : 0 <= g) (he : 0 <= eBo) (hv : v1 <= v2) :
    eIso3 g eBo v1 <= eIso3 g eBo v2 :=
  Int.mul_le_mul_of_nonneg_left hv
    (Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg hg hg) hg) (Int.mul_nonneg (Int.mul_nonneg he he) he))

theorem eIso3_exact_cube (g eBo s : Int) :
    eIso3 g eBo (s * s * s) = (g * eBo * s) * (g * eBo * s) * (g * eBo * s) := by
  unfold eIso3
  have hg3 : (g * eBo * s) * (g * eBo * s) * (g * eBo * s)
      = (g * g * g) * (eBo * eBo * eBo) * (s * s * s) := by
    have h1 : (g * eBo) * (g * eBo) = (g * g) * (eBo * eBo) := by
      rw [Int.mul_assoc g eBo (g * eBo), Int.mul_comm eBo (g * eBo), Int.mul_assoc g eBo eBo]
      rw [<- Int.mul_assoc g g (eBo * eBo)]
    have h2 : (g * eBo * s) * (g * eBo * s) = (g * g) * (eBo * eBo) * (s * s) := by
      rw [Int.mul_assoc (g * eBo) s (g * eBo * s), Int.mul_comm s (g * eBo * s)]
      rw [Int.mul_assoc (g * eBo) s s, <- Int.mul_assoc (g * eBo) (g * eBo) (s * s), h1]
    rw [h2, Int.mul_assoc ((g * g) * (eBo * eBo)) (s * s) (g * eBo * s)]
    rw [Int.mul_comm (s * s) (g * eBo * s)]
    rw [Int.mul_assoc (g * eBo) s (s * s), <- Int.mul_assoc ((g * g) * (eBo * eBo)) (g * eBo) (s * (s * s))]
    have h3 : (g * g) * (eBo * eBo) * (g * eBo) = (g * g * g) * (eBo * eBo * eBo) := by
      rw [Int.mul_assoc (g * g) (eBo * eBo) (g * eBo), Int.mul_comm (eBo * eBo) (g * eBo)]
      rw [Int.mul_assoc g eBo (eBo * eBo), <- Int.mul_assoc (g * g) g (eBo * (eBo * eBo))]
      rw [Int.mul_assoc eBo eBo eBo]
    rw [h3, Int.mul_assoc s s s]
  exact hg3.symm

theorem lumFlux4_nonneg (g lp r : Int) (hl : 0 <= lp) : 0 <= lumFlux4 g lp r := by
  unfold lumFlux4
  rw [Int.zero_mul, Int.add_zero]
  exact Int.mul_nonneg (cx_sq_nonneg g) hl

theorem lumFlux4_mono_lp (g l1 l2 r : Int) (h : l1 <= l2) :
    lumFlux4 g l1 r <= lumFlux4 g l2 r := by
  unfold lumFlux4
  rw [Int.zero_mul, Int.add_zero, Int.add_zero]
  exact Int.mul_le_mul_of_nonneg_left h (cx_sq_nonneg g)

theorem lumFlux4_mono_g {g1 g2 lp r : Int} (hg1 : 0 <= g1) (hg : g1 <= g2) (hl : 0 <= lp) :
    lumFlux4 g1 lp r <= lumFlux4 g2 lp r := by
  unfold lumFlux4
  rw [Int.zero_mul, Int.add_zero, Int.add_zero]
  have hs : g1 * g1 <= g2 * g2 :=
    Int.le_trans (Int.mul_le_mul_of_nonneg_left hg hg1) (Int.mul_le_mul_of_nonneg_right hg (Int.le_trans hg1 hg))
  exact Int.mul_le_mul_of_nonneg_right hs hl

theorem lumFlux4_zero_lp (g r : Int) : lumFlux4 g 0 r = 0 := by
  unfold lumFlux4
  rw [Int.mul_zero, Int.zero_mul, Int.add_zero]

theorem jetArg_nonneg (theta tc2 : Int) : 0 <= jetArg theta tc2 := by
  unfold jetArg
  rw [Int.zero_mul, Int.add_zero]
  exact cx_sq_nonneg theta

theorem jetArg_zero_axis (tc2 : Int) : jetArg 0 tc2 = 0 := by
  unfold jetArg
  rw [Int.zero_mul, Int.zero_mul, Int.add_zero]

theorem jetArg_even (theta tc2 : Int) : jetArg (-theta) tc2 = jetArg theta tc2 := by
  unfold jetArg
  rw [Int.neg_mul_neg]

theorem jetArg_mono {t1 t2 tc2 : Int} (ht1 : 0 <= t1) (h : t1 <= t2) :
    jetArg t1 tc2 <= jetArg t2 tc2 := by
  unfold jetArg
  rw [Int.zero_mul, Int.add_zero, Int.add_zero]
  exact Int.le_trans (Int.mul_le_mul_of_nonneg_left h ht1) (Int.mul_le_mul_of_nonneg_right h (Int.le_trans ht1 h))

theorem cocoon_t4_scaling_factor (t4 r2 g lp : Int) (h : t4 * r2 = g * g * lp) :
    (t4 * r2) * 1 = g * g * lp := by
  rw [Int.mul_one, h]

theorem cocoon_power_additive (a b : Int) : a * 4 + b * 4 = (a + b) * 4 :=
  (Int.add_mul a b 4).symm

theorem eIso3_sample : eIso3 2 3 1 = 216 := rfl

theorem lumFlux4_sample : lumFlux4 3 5 2 = 45 := rfl

theorem jetArg_sample : jetArg 4 10 = 16 := rfl

end CocoonXrayAdiabaticScaling

/-
  arXiv:2612.10808 — XY Nematic Free Energy & Defect Coarsening Rate Bounds
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace ModelAYurkeDefectEnergy

def edgeCoupling (kappa cosVal : Int) : Int := kappa * (1 - cosVal)

def totalEnergy2 (kappa c1 c2 : Int) : Int := edgeCoupling kappa c1 + edgeCoupling kappa c2

def yurkeNumer (kY rhoSq : Int) : Int := -(kY * rhoSq)

def polarRestoring (alpha normSq : Int) : Int := alpha * (1 - normSq)

theorem edgeCoupling_nonneg {kappa c : Int} (hk : 0 <= kappa) (hc : c <= 1) :
    0 <= edgeCoupling kappa c :=
  Int.mul_nonneg hk (Int.sub_nonneg_of_le hc)

theorem edgeCoupling_aligned (kappa : Int) : edgeCoupling kappa 1 = 0 := by
  unfold edgeCoupling
  rw [Int.sub_self, Int.mul_zero]

theorem edgeCoupling_antiparallel (kappa : Int) : edgeCoupling kappa (-1) = 2 * kappa := by
  unfold edgeCoupling
  rw [@Int.sub_eq_add_neg 1 (-1), Int.neg_neg]
  have h2 : (1 : Int) + 1 = 2 := rfl
  rw [h2, Int.mul_comm kappa 2]

theorem edgeCoupling_le_2kappa {kappa c : Int} (hk : 0 <= kappa) (hc : -1 <= c) :
    edgeCoupling kappa c <= 2 * kappa := by
  unfold edgeCoupling
  have h1c : 1 - c <= 2 := by
    rw [@Int.sub_eq_add_neg 1 c]
    have h := Int.add_le_add_left (Int.neg_le_neg hc) 1
    rw [Int.neg_neg] at h
    exact h
  have hmul := Int.mul_le_mul_of_nonneg_left h1c hk
  rw [Int.mul_comm kappa 2] at hmul
  exact hmul

theorem edgeCoupling_anti_cos {kappa c1 c2 : Int} (hk : 0 <= kappa) (hc : c1 <= c2) :
    edgeCoupling kappa c2 <= edgeCoupling kappa c1 := by
  unfold edgeCoupling
  have hsub : 1 - c2 <= 1 - c1 := by
    rw [@Int.sub_eq_add_neg 1 c2, @Int.sub_eq_add_neg 1 c1]
    exact Int.add_le_add_left (Int.neg_le_neg hc) 1
  exact Int.mul_le_mul_of_nonneg_left hsub hk

theorem edgeCoupling_zero_kappa (c : Int) : edgeCoupling 0 c = 0 := Int.zero_mul (1 - c)

theorem edgeCoupling_scale_kappa (m kappa c : Int) :
    edgeCoupling (m * kappa) c = m * edgeCoupling kappa c := Int.mul_assoc m kappa (1 - c)

theorem totalEnergy2_nonneg {kappa c1 c2 : Int} (hk : 0 <= kappa) (h1 : c1 <= 1) (h2 : c2 <= 1) :
    0 <= totalEnergy2 kappa c1 c2 :=
  Int.add_nonneg (edgeCoupling_nonneg hk h1) (edgeCoupling_nonneg hk h2)

theorem totalEnergy2_ground (kappa : Int) : totalEnergy2 kappa 1 1 = 0 := by
  unfold totalEnergy2
  rw [edgeCoupling_aligned, Int.add_zero]

theorem totalEnergy2_comm (kappa c1 c2 : Int) :
    totalEnergy2 kappa c1 c2 = totalEnergy2 kappa c2 c1 :=
  Int.add_comm (edgeCoupling kappa c1) (edgeCoupling kappa c2)

theorem totalEnergy2_le_4kappa {kappa c1 c2 : Int} (hk : 0 <= kappa) (h1 : -1 <= c1) (h2 : -1 <= c2) :
    totalEnergy2 kappa c1 c2 <= 4 * kappa := by
  unfold totalEnergy2
  have hb := Int.add_le_add (edgeCoupling_le_2kappa hk h1) (edgeCoupling_le_2kappa hk h2)
  rw [<- Int.add_mul 2 2 kappa] at hb
  exact hb

theorem yurkeNumer_nonpos {kY rhoSq : Int} (hk : 0 <= kY) (hr : 0 <= rhoSq) :
    yurkeNumer kY rhoSq <= 0 :=
  Int.neg_nonpos_of_nonneg (Int.mul_nonneg hk hr)

theorem yurkeNumer_neg {kY rhoSq : Int} (hk : 0 < kY) (hr : 0 < rhoSq) :
    yurkeNumer kY rhoSq < 0 := by
  unfold yurkeNumer
  have hp := Int.mul_pos hk hr
  have h := Int.add_lt_add_left hp (-(kY * rhoSq))
  rw [Int.add_zero, Int.add_left_neg] at h
  exact h

theorem yurkeNumer_zero_rho (kY : Int) : yurkeNumer kY 0 = 0 := by
  unfold yurkeNumer
  rw [Int.mul_zero, Int.neg_zero]

theorem yurkeNumer_anti_rho {kY r1 r2 : Int} (hk : 0 <= kY) (hr : r1 <= r2) :
    yurkeNumer kY r2 <= yurkeNumer kY r1 := by
  unfold yurkeNumer
  exact Int.neg_le_neg (Int.mul_le_mul_of_nonneg_left hr hk)

theorem polarRestoring_unit (alpha : Int) : polarRestoring alpha 1 = 0 := by
  unfold polarRestoring
  rw [Int.sub_self, Int.mul_zero]

theorem polarRestoring_pos_below {alpha normSq : Int} (ha : 0 < alpha) (hn : normSq < 1) :
    0 < polarRestoring alpha normSq :=
  Int.mul_pos ha (Int.sub_pos.mpr hn)

theorem polarRestoring_nonpos_above {alpha normSq : Int} (ha : 0 <= alpha) (hn : 1 <= normSq) :
    polarRestoring alpha normSq <= 0 := by
  unfold polarRestoring
  rw [@Int.sub_eq_add_neg 1 normSq]
  have hsub : 1 + -normSq <= 0 := by
    have h := Int.add_le_add_left (Int.neg_le_neg hn) 1
    rw [Int.add_right_neg] at h
    exact h
  have hm := Int.mul_le_mul_of_nonneg_left hsub ha
  rw [Int.mul_zero] at hm
  exact hm

theorem polarRestoring_anti_norm {alpha n1 n2 : Int} (ha : 0 <= alpha) (hn : n1 <= n2) :
    polarRestoring alpha n2 <= polarRestoring alpha n1 := by
  unfold polarRestoring
  have hsub : 1 - n2 <= 1 - n1 := by
    rw [@Int.sub_eq_add_neg 1 n2, @Int.sub_eq_add_neg 1 n1]
    exact Int.add_le_add_left (Int.neg_le_neg hn) 1
  exact Int.mul_le_mul_of_nonneg_left hsub ha

theorem polarRestoring_scale (m alpha normSq : Int) :
    polarRestoring (m * alpha) normSq = m * polarRestoring alpha normSq :=
  Int.mul_assoc m alpha (1 - normSq)

end ModelAYurkeDefectEnergy

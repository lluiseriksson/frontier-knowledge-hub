/-
  arXiv:2612.10850 — Dissipative p-Biharmonic Wave Nehari Depth & Blowup Thresholds
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace PbiharmonicNehariDepth

def coerciveDepth (q p uNormp uNormq : Int) : Int := q * (q - p) * uNormp + p * uNormq

def nehariScaled (p q iVal uNormp uNormq : Int) : Int := p * q * iVal + coerciveDepth q p uNormp uNormq

def blowupInitGap (cBar uNormSq crossTerm e0 : Int) : Int := cBar * (uNormSq + 2 * crossTerm) - e0

def energySum (kin pot : Int) : Int := kin + pot

theorem coerciveDepth_nonneg {p q uNormp uNormq : Int}
    (hp : 0 <= p) (hq : 0 <= q) (hpq : p <= q) (hu1 : 0 <= uNormp) (hu2 : 0 <= uNormq) :
    0 <= coerciveDepth q p uNormp uNormq :=
  Int.add_nonneg (Int.mul_nonneg (Int.mul_nonneg hq (Int.sub_nonneg_of_le hpq)) hu1) (Int.mul_nonneg hp hu2)

theorem coerciveDepth_equal_exp (p uNormp uNormq : Int) :
    coerciveDepth p p uNormp uNormq = p * uNormq := by
  unfold coerciveDepth
  rw [Int.sub_self, Int.mul_zero, Int.zero_mul, Int.zero_add]

theorem coerciveDepth_zero_norms (q p : Int) : coerciveDepth q p 0 0 = 0 := by
  unfold coerciveDepth
  rw [Int.mul_zero, Int.mul_zero, Int.add_zero]

theorem coerciveDepth_mono_uNormp {q p u1 u2 uNormq : Int}
    (hq : 0 <= q) (hpq : p <= q) (hu : u1 <= u2) :
    coerciveDepth q p u1 uNormq <= coerciveDepth q p u2 uNormq :=
  Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hu (Int.mul_nonneg hq (Int.sub_nonneg_of_le hpq))) (p * uNormq)

theorem coerciveDepth_mono_uNormq {q p uNormp v1 v2 : Int} (hp : 0 <= p) (hv : v1 <= v2) :
    coerciveDepth q p uNormp v1 <= coerciveDepth q p uNormp v2 :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hv hp) (q * (q - p) * uNormp)

theorem nehariScaled_eq_add (p q iVal uNormp uNormq : Int) :
    nehariScaled p q iVal uNormp uNormq = p * q * iVal + coerciveDepth q p uNormp uNormq := rfl

theorem nehariScaled_on_manifold (p q uNormp uNormq : Int) :
    nehariScaled p q 0 uNormp uNormq = coerciveDepth q p uNormp uNormq := by
  unfold nehariScaled
  rw [Int.mul_zero, Int.zero_add]

theorem nehariScaled_ge_coercive {p q iVal uNormp uNormq : Int}
    (hp : 0 <= p) (hq : 0 <= q) (hi : 0 <= iVal) :
    coerciveDepth q p uNormp uNormq <= nehariScaled p q iVal uNormp uNormq := by
  unfold nehariScaled
  have h := Int.add_le_add_right (Int.mul_nonneg (Int.mul_nonneg hp hq) hi) (coerciveDepth q p uNormp uNormq)
  rw [Int.zero_add] at h
  exact h

theorem nehariScaled_nonneg {p q iVal uNormp uNormq : Int}
    (hp : 0 <= p) (hq : 0 <= q) (hpq : p <= q) (hi : 0 <= iVal) (hu1 : 0 <= uNormp) (hu2 : 0 <= uNormq) :
    0 <= nehariScaled p q iVal uNormp uNormq :=
  Int.le_trans (coerciveDepth_nonneg hp hq hpq hu1 hu2) (nehariScaled_ge_coercive hp hq hi)

theorem nehariScaled_mono_iVal {p q i1 i2 uNormp uNormq : Int}
    (hp : 0 <= p) (hq : 0 <= q) (hi : i1 <= i2) :
    nehariScaled p q i1 uNormp uNormq <= nehariScaled p q i2 uNormp uNormq :=
  Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hi (Int.mul_nonneg hp hq)) (coerciveDepth q p uNormp uNormq)

theorem blowupInitGap_pos_of_lt {cBar uNormSq crossTerm e0 : Int}
    (h : e0 < cBar * (uNormSq + 2 * crossTerm)) :
    0 < blowupInitGap cBar uNormSq crossTerm e0 :=
  Int.sub_pos.mpr h

theorem blowupInitGap_nonneg_of_le {cBar uNormSq crossTerm e0 : Int}
    (h : e0 <= cBar * (uNormSq + 2 * crossTerm)) :
    0 <= blowupInitGap cBar uNormSq crossTerm e0 :=
  Int.sub_nonneg_of_le h

theorem blowupInitGap_anti_e0 {cBar uNormSq crossTerm e1 e2 : Int} (he : e1 <= e2) :
    blowupInitGap cBar uNormSq crossTerm e2 <= blowupInitGap cBar uNormSq crossTerm e1 := by
  unfold blowupInitGap
  rw [@Int.sub_eq_add_neg (cBar * (uNormSq + 2 * crossTerm)) e2, @Int.sub_eq_add_neg (cBar * (uNormSq + 2 * crossTerm)) e1]
  exact Int.add_le_add_left (Int.neg_le_neg he) (cBar * (uNormSq + 2 * crossTerm))

theorem blowupInitGap_mono_uNormSq {cBar u1 u2 crossTerm e0 : Int}
    (hc : 0 <= cBar) (hu : u1 <= u2) :
    blowupInitGap cBar u1 crossTerm e0 <= blowupInitGap cBar u2 crossTerm e0 :=
  Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left (Int.add_le_add_right hu (2 * crossTerm)) hc) e0

theorem blowupInitGap_mono_cross {cBar uNormSq cr1 cr2 e0 : Int}
    (hc : 0 <= cBar) (hcr : cr1 <= cr2) :
    blowupInitGap cBar uNormSq cr1 e0 <= blowupInitGap cBar uNormSq cr2 e0 := by
  unfold blowupInitGap
  have h2 := Int.mul_le_mul_of_nonneg_left hcr (by decide : (0 : Int) <= 2)
  exact Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left (Int.add_le_add_left h2 uNormSq) hc) e0

theorem blowupInitGap_zero_e0_nonneg {cBar uNormSq crossTerm : Int}
    (hc : 0 <= cBar) (hu : 0 <= uNormSq + 2 * crossTerm) :
    0 <= blowupInitGap cBar uNormSq crossTerm 0 := by
  unfold blowupInitGap
  rw [Int.sub_zero]
  exact Int.mul_nonneg hc hu

theorem energySum_comm (kin pot : Int) : energySum kin pot = energySum pot kin :=
  Int.add_comm kin pot

theorem energySum_ge_pot {kin pot : Int} (hk : 0 <= kin) : pot <= energySum kin pot := by
  unfold energySum
  have h := Int.add_le_add_right hk pot
  rw [Int.zero_add] at h
  exact h

theorem energySum_nonneg {kin pot : Int} (hk : 0 <= kin) (hp : 0 <= pot) : 0 <= energySum kin pot :=
  Int.add_nonneg hk hp

theorem energySum_mono {k1 k2 p1 p2 : Int} (hk : k1 <= k2) (hp : p1 <= p2) :
    energySum k1 p1 <= energySum k2 p2 :=
  Int.add_le_add hk hp

end PbiharmonicNehariDepth

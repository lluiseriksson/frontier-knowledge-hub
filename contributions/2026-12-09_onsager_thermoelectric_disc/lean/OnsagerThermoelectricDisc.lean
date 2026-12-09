/-
  arXiv:2612.10802 — Thermoelectric Onsager Dissipation Quadratic Form & Restructuring Drop
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace OnsagerThermoelectricDisc

def onsagerQuad (sigma gamma chi eVal gVal : Int) : Int :=
  sigma * (eVal * eVal) + 2 * gamma * (eVal * gVal) + chi * (gVal * gVal)

def onsagerDet (sigma gamma chi : Int) : Int := sigma * chi - gamma * gamma

def restrucDropNum (s0 sBeta : Int) : Int := s0 - sBeta

def symmFlux (sigma gamma chi eVal gVal : Int) : Int :=
  eVal * (sigma * eVal + gamma * gVal) + gVal * (gamma * eVal + chi * gVal)

theorem te_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl hx => exact Int.mul_nonneg hx hx
  | Or.inr hx =>
    have hnx : 0 <= -x := Int.neg_nonneg_of_nonpos hx
    have hmul := Int.mul_nonneg hnx hnx
    rw [Int.neg_mul_neg] at hmul
    exact hmul

theorem onsagerDet_nonneg_of_psd {s g c : Int} (h : g * g <= s * c) : 0 <= onsagerDet s g c :=
  Int.sub_nonneg_of_le h

theorem onsagerDet_zero_cross (s c : Int) : onsagerDet s 0 c = s * c := by
  unfold onsagerDet
  rw [Int.mul_zero, Int.sub_zero]

theorem onsagerDet_even_gamma (s g c : Int) : onsagerDet s (-g) c = onsagerDet s g c := by
  unfold onsagerDet
  rw [Int.neg_mul_neg]

theorem onsagerDet_symm (s g c : Int) : onsagerDet s g c = onsagerDet c g s := by
  unfold onsagerDet
  rw [Int.mul_comm s c]

theorem onsagerDet_mono_s {s1 s2 g c : Int} (hc : 0 <= c) (hs : s1 <= s2) :
    onsagerDet s1 g c <= onsagerDet s2 g c :=
  Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_right hs hc) (g * g)

theorem onsagerDet_mono_c {s g c1 c2 : Int} (hs : 0 <= s) (hc : c1 <= c2) :
    onsagerDet s g c1 <= onsagerDet s g c2 :=
  Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left hc hs) (g * g)

theorem onsagerQuad_zero_field (s g c : Int) : onsagerQuad s g c 0 0 = 0 := by
  unfold onsagerQuad
  rw [Int.mul_zero, Int.mul_zero, Int.mul_zero, Int.mul_zero, Int.add_zero, Int.add_zero]

theorem onsagerQuad_uncoupled (s c eVal gVal : Int) :
    onsagerQuad s 0 c eVal gVal = s * (eVal * eVal) + c * (gVal * gVal) := by
  unfold onsagerQuad
  rw [Int.mul_zero, Int.zero_mul, Int.add_zero]

theorem onsagerQuad_uncoupled_nonneg {s c : Int} (hs : 0 <= s) (hc : 0 <= c) (eVal gVal : Int) :
    0 <= onsagerQuad s 0 c eVal gVal := by
  rw [onsagerQuad_uncoupled]
  exact Int.add_nonneg (Int.mul_nonneg hs (te_sq_nonneg eVal)) (Int.mul_nonneg hc (te_sq_nonneg gVal))

theorem onsagerQuad_even (s g c eVal gVal : Int) :
    onsagerQuad s g c (-eVal) (-gVal) = onsagerQuad s g c eVal gVal := by
  unfold onsagerQuad
  rw [Int.neg_mul_neg, Int.neg_mul_neg, Int.neg_mul_neg]

theorem onsagerQuad_scale_fields (k s g c eVal gVal : Int) :
    onsagerQuad s g c (k * eVal) (k * gVal) = k * k * onsagerQuad s g c eVal gVal := by
  unfold onsagerQuad
  have hs : forall a x : Int, a * ((k * x) * (k * x)) = k * k * (a * (x * x)) := by
    intro a x
    rw [Int.mul_assoc k x (k * x), Int.mul_comm x (k * x), Int.mul_assoc k x x, <- Int.mul_assoc k k (x * x)]
    rw [<- Int.mul_assoc a (k * k) (x * x), Int.mul_comm a (k * k), Int.mul_assoc (k * k) a (x * x)]
  have hc : 2 * g * ((k * eVal) * (k * gVal)) = k * k * (2 * g * (eVal * gVal)) := by
    rw [Int.mul_assoc k eVal (k * gVal), Int.mul_comm eVal (k * gVal), Int.mul_assoc k gVal eVal, Int.mul_comm gVal eVal]
    rw [<- Int.mul_assoc k k (eVal * gVal), <- Int.mul_assoc (2 * g) (k * k) (eVal * gVal)]
    rw [Int.mul_comm (2 * g) (k * k), Int.mul_assoc (k * k) (2 * g) (eVal * gVal)]
  rw [hs s eVal, hc, hs c gVal, <- Int.mul_add (k * k), <- Int.mul_add (k * k)]

theorem symmFlux_eq_onsagerQuad (s g c eVal gVal : Int) :
    symmFlux s g c eVal gVal = onsagerQuad s g c eVal gVal := by
  unfold symmFlux onsagerQuad
  rw [Int.mul_add eVal (s * eVal) (g * gVal), Int.mul_add gVal (g * eVal) (c * gVal)]
  have h1 : eVal * (s * eVal) = s * (eVal * eVal) := by
    rw [<- Int.mul_assoc eVal s eVal, Int.mul_comm eVal s, Int.mul_assoc s eVal eVal]
  have h2 : gVal * (c * gVal) = c * (gVal * gVal) := by
    rw [<- Int.mul_assoc gVal c gVal, Int.mul_comm gVal c, Int.mul_assoc c gVal gVal]
  have h12 : eVal * (g * gVal) = g * (eVal * gVal) := by
    rw [<- Int.mul_assoc eVal g gVal, Int.mul_comm eVal g, Int.mul_assoc g eVal gVal]
  have h21 : gVal * (g * eVal) = g * (eVal * gVal) := by
    rw [<- Int.mul_assoc gVal g eVal, Int.mul_comm gVal g, Int.mul_assoc g gVal eVal, Int.mul_comm gVal eVal]
  rw [h1, h2, h12, h21]
  rw [Int.add_assoc (s * (eVal * eVal)) (g * (eVal * gVal)) (g * (eVal * gVal) + c * (gVal * gVal))]
  rw [<- Int.add_assoc (g * (eVal * gVal)) (g * (eVal * gVal)) (c * (gVal * gVal))]
  rw [<- Int.two_mul (g * (eVal * gVal)), <- Int.mul_assoc 2 g (eVal * gVal)]
  rw [<- Int.add_assoc (s * (eVal * eVal)) (2 * g * (eVal * gVal)) (c * (gVal * gVal))]

theorem restrucDropNum_nonneg {s0 sB : Int} (h : sB <= s0) : 0 <= restrucDropNum s0 sB :=
  Int.sub_nonneg_of_le h

theorem restrucDropNum_le_s0 {s0 sB : Int} (hb : 0 <= sB) : restrucDropNum s0 sB <= s0 := by
  unfold restrucDropNum
  rw [@Int.sub_eq_add_neg s0 sB]
  have h := Int.add_le_add_left (Int.neg_nonpos_of_nonneg hb) s0
  rw [Int.add_zero] at h
  exact h

theorem restrucDropNum_zero_gap (s0 : Int) : restrucDropNum s0 s0 = 0 := Int.sub_self s0

theorem restrucDropNum_full_drop (s0 : Int) : restrucDropNum s0 0 = s0 := Int.sub_zero s0

theorem restrucDropNum_anti_sBeta {s0 b1 b2 : Int} (hb : b1 <= b2) :
    restrucDropNum s0 b2 <= restrucDropNum s0 b1 := by
  unfold restrucDropNum
  rw [@Int.sub_eq_add_neg s0 b2, @Int.sub_eq_add_neg s0 b1]
  exact Int.add_le_add_left (Int.neg_le_neg hb) s0

theorem restrucDropNum_mono_s0 {a1 a2 sB : Int} (ha : a1 <= a2) :
    restrucDropNum a1 sB <= restrucDropNum a2 sB := Int.sub_le_sub_right ha sB

theorem restrucDropNum_scale (k s0 sB : Int) :
    restrucDropNum (k * s0) (k * sB) = k * restrucDropNum s0 sB := (Int.mul_sub k s0 sB).symm

end OnsagerThermoelectricDisc

/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11213
  Acabbi, Alati & Del Prato — Empirical-Bayes Shrinkage & Markdown Schur Variance
  (20 theorems, Init-only).
-/

namespace MarkdownEmpiricalBayesShrinkage

def ebNum (t vp : Int) : Int := t * vp

def ebDen (t vp ve : Int) : Int := t * vp + ve

def vAdj (v a c vt : Int) : Int := v + 2 * (a * c) + a * a * vt

def schurDet (v c vt : Int) : Int := vt * v - c * c

theorem md_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem ebNum_le_ebDen {t vp ve : Int} (hve : 0 <= ve) :
    ebNum t vp <= ebDen t vp ve :=
  Int.le_add_of_nonneg_right hve

theorem ebDen_pos {t vp ve : Int} (ht : 0 < t) (hvp : 0 < vp) (hve : 0 <= ve) :
    0 < ebDen t vp ve :=
  Int.lt_of_lt_of_le (Int.mul_pos ht hvp) (Int.le_add_of_nonneg_right hve)

theorem eb_mono_T {t1 t2 vp ve : Int} (hvp : 0 <= vp) (hve : 0 <= ve) (ht : t1 <= t2) :
    ebNum t1 vp * ebDen t2 vp ve <= ebNum t2 vp * ebDen t1 vp ve := by
  unfold ebNum ebDen
  rw [Int.mul_add (t1 * vp) (t2 * vp) ve, Int.mul_add (t2 * vp) (t1 * vp) ve]
  rw [Int.mul_comm (t1 * vp) (t2 * vp)]
  have hm : t1 * vp * ve <= t2 * vp * ve :=
    Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul_of_nonneg_right ht hvp) hve
  exact Int.add_le_add_left hm (t2 * vp * (t1 * vp))

theorem eb_zero_noise (t vp : Int) : ebDen t vp 0 = ebNum t vp :=
  Int.add_zero (t * vp)

theorem schur_vAdj_id (v a c vt : Int) :
    vt * vAdj v a c vt = (vt * a + c) * (vt * a + c) + schurDet v c vt := by
  unfold vAdj schurDet
  rw [Int.mul_add vt (v + 2 * (a * c)) (a * a * vt), Int.mul_add vt v (2 * (a * c))]
  rw [Int.add_mul (vt * a) c (vt * a + c), Int.mul_add (vt * a) (vt * a) c, Int.mul_add c (vt * a) c]
  have h1 : vt * (a * a * vt) = (vt * a) * (vt * a) := by
    rw [Int.mul_assoc a a vt, Int.mul_comm a (a * vt), <- Int.mul_assoc vt (a * vt) a]
    rw [<- Int.mul_assoc vt a vt, Int.mul_comm (vt * a) vt]
    rw [Int.mul_comm vt (vt * a), Int.mul_assoc (vt * a) vt a]
  have h2 : vt * (2 * (a * c)) = (vt * a) * c + c * (vt * a) := by
    rw [Int.mul_comm c (vt * a), <- Int.two_mul ((vt * a) * c)]
    rw [<- Int.mul_assoc vt 2 (a * c), Int.mul_comm vt 2, Int.mul_assoc 2 vt (a * c)]
    rw [<- Int.mul_assoc vt a c]
  rw [h1, h2]
  rw [Int.add_comm ((vt * a) * (vt * a) + (vt * a) * c) (c * (vt * a) + c * c)]
  rw [@Int.sub_eq_add_neg (vt * v) (c * c)]
  rw [Int.add_assoc (c * (vt * a) + c * c) ((vt * a) * (vt * a) + (vt * a) * c) (vt * v + -(c * c))]
  rw [Int.add_comm ((vt * a) * (vt * a) + (vt * a) * c) (vt * v + -(c * c))]
  rw [Int.add_assoc (c * (vt * a)) (c * c) ((vt * v + -(c * c)) + ((vt * a) * (vt * a) + (vt * a) * c))]
  rw [<- Int.add_assoc (c * c) (vt * v + -(c * c)) ((vt * a) * (vt * a) + (vt * a) * c)]
  rw [Int.add_comm (vt * v) (-(c * c)), <- Int.add_assoc (c * c) (-(c * c)) (vt * v)]
  rw [Int.add_right_neg, Int.zero_add]
  rw [Int.add_comm (vt * v) ((vt * a) * (vt * a) + (vt * a) * c)]
  rw [Int.add_comm (c * (vt * a)) ((vt * a) * (vt * a) + (vt * a) * c + vt * v)]
  rw [Int.add_assoc ((vt * a) * (vt * a) + (vt * a) * c) (vt * v) (c * (vt * a))]
  rw [Int.add_comm (vt * v) (c * (vt * a)), <- Int.add_assoc ((vt * a) * (vt * a) + (vt * a) * c) (c * (vt * a)) (vt * v)]
  rw [Int.add_assoc ((vt * a) * (vt * a)) ((vt * a) * c) (c * (vt * a)), Int.add_comm ((vt * a) * (vt * a) + ((vt * a) * c + c * (vt * a))) (vt * v)]
  rw [Int.add_assoc (vt * v) ((vt * a) * c + c * (vt * a)) ((vt * a) * (vt * a))]
  rw [Int.add_comm ((vt * a) * c + c * (vt * a)) ((vt * a) * (vt * a))]

theorem vAdj_scaled_nonneg {v c vt : Int} (hs : c * c <= vt * v) (a : Int) :
    0 <= vt * vAdj v a c vt := by
  rw [schur_vAdj_id]
  exact Int.add_nonneg (md_sq_nonneg (vt * a + c)) (Int.sub_nonneg_of_le hs)

theorem schurDet_nonneg {v c vt : Int} (h : c * c <= vt * v) : 0 <= schurDet v c vt :=
  Int.sub_nonneg_of_le h

theorem schurDet_uncorrelated (v vt : Int) : schurDet v 0 vt = vt * v := by
  unfold schurDet
  rw [Int.mul_zero, Int.sub_zero]

theorem vAdj_zero_pass_through (v c vt : Int) : vAdj v 0 c vt = v := by
  unfold vAdj
  rw [Int.zero_mul c, Int.mul_zero 2, Int.add_zero, Int.zero_mul 0, Int.zero_mul vt, Int.add_zero]

theorem vAdj_unit_uncorrelated (v vt : Int) : vAdj v 1 0 vt = v + vt := by
  unfold vAdj
  rw [Int.mul_zero 1, Int.mul_zero 2, Int.add_zero, Int.one_mul, Int.one_mul]

theorem vAdj_mono_v {v1 v2 a c vt : Int} (h : v1 <= v2) :
    vAdj v1 a c vt <= vAdj v2 a c vt := by
  unfold vAdj
  exact Int.add_le_add_right (Int.add_le_add_right h (2 * (a * c))) (a * a * vt)

theorem vAdj_mono_vt {v a c t1 t2 : Int} (h : t1 <= t2) :
    vAdj v a c t1 <= vAdj v a c t2 := by
  unfold vAdj
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left h (md_sq_nonneg a)) (v + 2 * (a * c))

theorem vAdj_neg_parity (v a c vt : Int) : vAdj v (-a) (-c) vt = vAdj v a c vt := by
  unfold vAdj
  rw [Int.neg_mul_neg a c, Int.neg_mul_neg a a]

theorem ebNum_nonneg {t vp : Int} (ht : 0 <= t) (hp : 0 <= vp) : 0 <= ebNum t vp :=
  Int.mul_nonneg ht hp

theorem schurDet_even_c (v c vt : Int) : schurDet v (-c) vt = schurDet v c vt := by
  unfold schurDet
  rw [Int.neg_mul_neg]

theorem ebNum_sample : ebNum 6 9 = 54 := rfl

theorem ebDen_sample : ebDen 6 9 6 = 60 := rfl

theorem vAdj_sample : vAdj 2 (-2) 2 2 = 2 := rfl

theorem schurDet_sample : schurDet 2 2 2 = 0 := rfl

end MarkdownEmpiricalBayesShrinkage

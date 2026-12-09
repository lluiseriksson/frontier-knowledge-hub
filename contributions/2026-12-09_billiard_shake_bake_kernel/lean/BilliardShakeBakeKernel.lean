/-
  arXiv:2612.10874 — Billiard Shake-and-Bake Reflection Path Length & Kernel Positivity
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace BilliardShakeBakeKernel

def absI (x : Int) : Int := if _ : 0 <= x then x else -x

def pathLen3 (l1 l2 l3 : Int) : Int := l1 + l2 + l3

def kernNum (c0 cr : Int) : Int := absI c0 * absI cr

def kernDen (kappa stepLen : Int) : Int := kappa * (stepLen * stepLen)

def tvGapNonneg (p q : Int) : Int := absI (p - q)

theorem bs_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl hx => exact Int.mul_nonneg hx hx
  | Or.inr hx =>
    have hnx : 0 <= -x := Int.neg_nonneg_of_nonpos hx
    have hmul := Int.mul_nonneg hnx hnx
    rw [Int.neg_mul_neg] at hmul
    exact hmul

theorem absI_nonneg (x : Int) : 0 <= absI x := by
  unfold absI
  match (inferInstance : Decidable (0 <= x)) with
  | isTrue h => rw [dite_eq_left h]; exact h
  | isFalse h =>
    rw [dite_eq_right h]
    match Int.le_total 0 x with
    | Or.inl hx => exact False.elim (h hx)
    | Or.inr hx => exact Int.neg_nonneg_of_nonpos hx

theorem absI_zero : absI 0 = 0 := by
  unfold absI
  match (inferInstance : Decidable ((0 : Int) <= 0)) with
  | isTrue h => rw [dite_eq_left h]
  | isFalse h => exact False.elim (h (Int.le_refl 0))

theorem absI_neg (x : Int) : absI (-x) = absI x := by
  unfold absI
  match (inferInstance : Decidable (0 <= -x)), (inferInstance : Decidable (0 <= x)) with
  | isTrue h1, isTrue h2 =>
    rw [dite_eq_left h1, dite_eq_left h2]
    have hx0 : x = 0 := Int.le_antisymm (Int.neg_le_neg h1 |> fun hh => by rw [Int.neg_zero, Int.neg_neg] at hh; exact hh) h2
    rw [hx0, Int.neg_zero]
  | isTrue h1, isFalse h2 => rw [dite_eq_left h1, dite_eq_right h2]
  | isFalse h1, isTrue h2 => rw [dite_eq_right h1, dite_eq_left h2, Int.neg_neg]
  | isFalse h1, isFalse h2 =>
    match Int.le_total 0 (-x) with
    | Or.inl hp => exact False.elim (h1 hp)
    | Or.inr hn =>
      have hpos := Int.neg_le_neg hn
      rw [Int.neg_zero, Int.neg_neg] at hpos
      exact False.elim (h2 hpos)

theorem pathLen3_pos {l1 l2 l3 : Int} (h1 : 0 < l1) (h2 : 0 <= l2) (h3 : 0 <= l3) :
    0 < pathLen3 l1 l2 l3 := by
  unfold pathLen3
  have ha := Int.add_le_add_left (Int.add_nonneg h2 h3) l1
  rw [Int.add_zero, <- Int.add_assoc l1 l2 l3] at ha
  exact Int.lt_of_lt_of_le h1 ha

theorem pathLen3_ge_first {l1 l2 l3 : Int} (h2 : 0 <= l2) (h3 : 0 <= l3) :
    l1 <= pathLen3 l1 l2 l3 := by
  unfold pathLen3
  have ha := Int.add_le_add_left (Int.add_nonneg h2 h3) l1
  rw [Int.add_zero, <- Int.add_assoc l1 l2 l3] at ha
  exact ha

theorem pathLen3_mono {a1 b1 a2 b2 a3 b3 : Int} (h1 : a1 <= b1) (h2 : a2 <= b2) (h3 : a3 <= b3) :
    pathLen3 a1 a2 a3 <= pathLen3 b1 b2 b3 := by
  unfold pathLen3
  exact Int.add_le_add (Int.add_le_add h1 h2) h3

theorem pathLen3_scale (k l1 l2 l3 : Int) :
    pathLen3 (k * l1) (k * l2) (k * l3) = k * pathLen3 l1 l2 l3 := by
  unfold pathLen3
  rw [<- Int.mul_add k l1 l2, <- Int.mul_add k (l1 + l2) l3]

theorem pathLen3_zero_tail (l1 : Int) : pathLen3 l1 0 0 = l1 := by
  unfold pathLen3
  rw [Int.add_zero, Int.add_zero]

theorem kernNum_nonneg (c0 cr : Int) : 0 <= kernNum c0 cr :=
  Int.mul_nonneg (absI_nonneg c0) (absI_nonneg cr)

theorem kernNum_comm (c0 cr : Int) : kernNum cr c0 = kernNum c0 cr :=
  Int.mul_comm (absI cr) (absI c0)

theorem kernNum_neg_left (c0 cr : Int) : kernNum (-c0) cr = kernNum c0 cr := by
  unfold kernNum
  rw [absI_neg]

theorem kernNum_neg_right (c0 cr : Int) : kernNum c0 (-cr) = kernNum c0 cr := by
  unfold kernNum
  rw [absI_neg]

theorem kernNum_zero_perp (cr : Int) : kernNum 0 cr = 0 := by
  unfold kernNum
  rw [absI_zero, Int.zero_mul]

theorem kernDen_nonneg {kappa stepLen : Int} (hk : 0 <= kappa) : 0 <= kernDen kappa stepLen :=
  Int.mul_nonneg hk (bs_sq_nonneg stepLen)

theorem kernDen_pos {kappa stepLen : Int} (hk : 0 < kappa) (hs : 0 < stepLen) :
    0 < kernDen kappa stepLen :=
  Int.mul_pos hk (Int.mul_pos hs hs)

theorem kernDen_mono_len {kappa l1 l2 : Int} (hk : 0 <= kappa) (h0 : 0 <= l1) (hl : l1 <= l2) :
    kernDen kappa l1 <= kernDen kappa l2 := by
  unfold kernDen
  exact Int.mul_le_mul_of_nonneg_left (Int.mul_le_mul hl hl h0 (Int.le_trans h0 hl)) hk

theorem tvGapNonneg_nonneg (p q : Int) : 0 <= tvGapNonneg p q := absI_nonneg (p - q)

theorem tvGapNonneg_zero (p : Int) : tvGapNonneg p p = 0 := by
  unfold tvGapNonneg
  rw [Int.sub_self, absI_zero]

theorem tvGapNonneg_symm (p q : Int) : tvGapNonneg q p = tvGapNonneg p q := by
  unfold tvGapNonneg
  have hs : q - p = -(p - q) := by
    rw [@Int.sub_eq_add_neg q p, @Int.sub_eq_add_neg p q, @Int.neg_add p (-q), Int.neg_neg, Int.add_comm (-p) q]
  rw [hs, absI_neg]

end BilliardShakeBakeKernel

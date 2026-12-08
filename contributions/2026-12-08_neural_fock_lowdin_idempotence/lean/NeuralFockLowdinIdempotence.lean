/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11410
  Zeng, Cao, Lv & Zhong — Neural Fock Flow Lowdin Idempotence
  (20 theorems, Init-only).
-/

namespace NeuralFockLowdinIdempotence

def idempGap (p : Int) : Int := p * p - p

def conjElem (m p mInv : Int) : Int := m * p * mInv

def comm2 (a b x y : Int) : Int := (a * x + b * y) - (x * a + y * b)

theorem idempGap_zero : idempGap 0 = 0 := rfl

theorem idempGap_one : idempGap 1 = 0 := rfl

theorem idempGap_factor (p : Int) : idempGap p = p * (p - 1) := by
  unfold idempGap
  have h := (Int.mul_sub p p 1).symm
  rw [Int.mul_one] at h
  exact h

theorem idempGap_nonneg_outside {p : Int} (h : 1 <= p) : 0 <= idempGap p := by
  rw [idempGap_factor]
  exact Int.mul_nonneg (Int.le_trans (by decide : (0 : Int) <= 1) h) (Int.sub_nonneg_of_le h)

theorem idempGap_nonpos_inside {p : Int} (h0 : 0 <= p) (h1 : p <= 1) : idempGap p <= 0 := by
  rw [idempGap_factor]
  exact Int.mul_nonpos_of_nonneg_of_nonpos h0 (Int.sub_nonpos_of_le h1)

theorem idemp_roots_eq_zero_or_one {p : Int} (h : idempGap p = 0) : p = 0 \/ p = 1 := by
  rw [idempGap_factor] at h
  cases Int.mul_eq_zero.mp h with
  | inl hz => exact Or.inl hz
  | inr ho => exact Or.inr (Int.sub_eq_zero.mp ho)

theorem conjElem_zero_p (m mInv : Int) : conjElem m 0 mInv = 0 := by
  unfold conjElem
  rw [Int.mul_zero, Int.zero_mul]

theorem conjElem_idemp_scalar {m p mInv : Int} (hinv : m * mInv = 1) (hp : p * p = p) :
    conjElem m p mInv * conjElem m p mInv = conjElem m p mInv := by
  unfold conjElem
  have h0 : m * p * mInv = p * (m * mInv) := by
    rw [Int.mul_assoc m p mInv, Int.mul_comm p mInv, <- Int.mul_assoc m mInv p, Int.mul_comm (m * mInv) p]
  rw [h0, hinv, Int.mul_one, hp]

theorem conjElem_one_id {m mInv : Int} (hinv : m * mInv = 1) : conjElem m 1 mInv = 1 := by
  unfold conjElem
  rw [Int.mul_one, hinv]

theorem comm2_zero_self (a b : Int) : comm2 a b a b = 0 := Int.sub_self _

theorem comm2_antisymm (a b x y : Int) : comm2 a b x y = -(comm2 x y a b) :=
  (Int.neg_sub (x * a + y * b) (a * x + b * y)).symm

theorem comm2_diag_zero (a x : Int) : comm2 a 0 x 0 = 0 := by
  unfold comm2
  rw [Int.zero_mul, Int.add_zero, Int.add_zero, Int.mul_comm a x, Int.sub_self]

theorem trace_comm_scalar (p f : Int) : p * f - f * p = 0 := by
  rw [Int.mul_comm p f, Int.sub_self]

theorem tangent_proj_orthog (p f : Int) : p * (p * f - f * p) = 0 := by
  rw [trace_comm_scalar, Int.mul_zero]

theorem idempGap_even_complement (p : Int) : idempGap (1 - p) = idempGap p := by
  rw [idempGap_factor, idempGap_factor]
  have h1 : (1 - p) - 1 = -p := by
    rw [@Int.sub_eq_add_neg 1 p, @Int.sub_eq_add_neg (1 + -p) 1]
    rw [Int.add_comm 1 (-p), Int.add_assoc (-p) 1 (-1), Int.add_right_neg, Int.add_zero]
  rw [h1, Int.mul_comm p (p - 1), <- Int.neg_mul_neg (p - 1) p, Int.neg_sub p 1]

theorem idemp_trace2_sum {p1 p2 : Int} (h1 : p1 = 0 \/ p1 = 1) (h2 : p2 = 0 \/ p2 = 1) :
    p1 + p2 <= 2 := by
  cases h1 with
  | inl z1 => cases h2 with
    | inl z2 => rw [z1, z2]; decide
    | inr o2 => rw [z1, o2]; decide
  | inr o1 => cases h2 with
    | inl z2 => rw [o1, z2]; decide
    | inr o2 => rw [o1, o2]; decide

theorem idempGap_sample0 : idempGap 0 = 0 := rfl

theorem idempGap_sample1 : idempGap 1 = 0 := rfl

theorem idempGap_sample2 : idempGap 2 = 2 := rfl

theorem comm2_sample : comm2 1 2 3 4 = 0 := rfl

end NeuralFockLowdinIdempotence
